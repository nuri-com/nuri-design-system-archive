#!/usr/bin/env python3
"""Render every archived page to a full-page PDF and PNG with headless Chromium.

The renders are taken from the archived HTML in this repository, so they carry no
branding or links of the old documentation service and they are not capped to a
viewport height. Very tall pages are captured in slices and stitched.
"""
import asyncio, base64, io, json, os, subprocess, time, urllib.request

import websockets
from PIL import Image

ROOT = '/home/hermes/workspace/nuri-design-system-archive'
CHROME = '/home/hermes/.hermes/tools/chromium-1254/chrome-linux64/chrome'
PORT = 9377
PROFILE = '/home/hermes/.hermes/cache/scratch/chrome-render-profile'
CHUNK = 6000
PART = 16000

READY = """(async () => {
  const imgs = Array.from(document.images);
  await Promise.all(imgs.map(i => i.complete ? Promise.resolve() : new Promise(r => {
    i.addEventListener('load', r); i.addEventListener('error', r);
  })));
  if (document.fonts && document.fonts.ready) { await document.fonts.ready; }
  await new Promise(r => setTimeout(r, 250));
  return {
    w: document.documentElement.scrollWidth,
    h: document.documentElement.scrollHeight,
    imgs: imgs.length,
    broken: imgs.filter(i => !i.complete || i.naturalWidth === 0).length
  };
})()"""


def page_map():
    pages = {}
    for base, dirs, names in os.walk(os.path.join(ROOT, 'pages')):
        for n in names:
            if n == 'index.html':
                pid = os.path.basename(base).split('-', 1)[0]
                pages[pid] = os.path.relpath(os.path.join(base, n), ROOT)
    return pages


async def capture_parts(send, width, height):
    """Full-page PNG slices, stitched per part.

    Chrome refuses very tall surfaces, so the page is captured in slices of
    CHUNK pixels and stitched into parts of at most PART pixels.
    """
    parts = []
    y = 0
    while y < height:
        part_h = min(PART, height - y)
        out = Image.new('RGB', (width, part_h), 'white')
        py = 0
        yy = y
        end = y + part_h
        while yy < end:
            h = min(CHUNK, end - yy)
            shot = await send('Page.captureScreenshot', {
                'format': 'png', 'fromSurface': True, 'captureBeyondViewport': True,
                'clip': {'x': 0, 'y': yy, 'width': width, 'height': h, 'scale': 1}})
            im = Image.open(io.BytesIO(base64.b64decode(shot['data'])))
            out.paste(im.convert('RGB'), (0, py))
            py += im.size[1]
            yy += h
        buf = io.BytesIO()
        out.save(buf, 'PNG')
        parts.append(buf.getvalue())
        y += part_h
    return parts


async def main():
    os.makedirs(PROFILE, exist_ok=True)
    chrome = subprocess.Popen(
        [CHROME, '--headless=new', f'--remote-debugging-port={PORT}', '--no-sandbox',
         '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
         '--allow-file-access-from-files', f'--user-data-dir={PROFILE}', 'about:blank'],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        target = None
        for _ in range(80):
            try:
                data = json.load(urllib.request.urlopen(f'http://127.0.0.1:{PORT}/json/list'))
                tabs = [t for t in data if t.get('type') == 'page']
                if tabs:
                    target = tabs[0]
                    break
            except Exception:
                pass
            time.sleep(0.5)
        if not target:
            raise RuntimeError('no chromium page target')

        rep_path = os.path.join(ROOT, 'render_report.json')
        report = json.load(open(rep_path))
        pages = page_map()
        print('pages to render:', len(report), flush=True)

        async with websockets.connect(target['webSocketDebuggerUrl'], max_size=None) as ws:
            mid = 0

            async def send(method, params=None):
                nonlocal mid
                mid += 1
                await ws.send(json.dumps({'id': mid, 'method': method, 'params': params or {}}))
                while True:
                    m = json.loads(await ws.recv())
                    if m.get('id') == mid:
                        if 'error' in m:
                            raise RuntimeError(f'{method}: {m["error"]}')
                        return m['result']

            await send('Page.enable')
            await send('Emulation.setDeviceMetricsOverride',
                       {'width': 1440, 'height': 1000, 'deviceScaleFactor': 1, 'mobile': False})

            done = 0
            failed = []
            for entry in report:
                pid = str(entry['id'])
                rel_html = pages.get(pid)
                if not rel_html:
                    print('missing html for', pid, flush=True)
                    continue
                if entry.get('png_parts') and not os.environ.get('FORCE'):
                    existing = [os.path.exists(os.path.join(ROOT, entry['dir'], n))
                                for n in entry['png_parts']]
                    if all(existing) and os.path.exists(os.path.join(ROOT, entry['dir'], 'page.pdf')):
                        done += 1
                        continue
                try:
                    await send('Page.navigate', {'url': 'file://' + os.path.join(ROOT, rel_html)})
                    for _ in range(120):
                        r = await send('Runtime.evaluate',
                                       {'expression': 'document.readyState', 'returnByValue': True})
                        if r['result'].get('value') == 'complete':
                            break
                        await asyncio.sleep(0.25)
                    info = (await send('Runtime.evaluate',
                                       {'expression': READY, 'awaitPromise': True,
                                        'returnByValue': True}))['result']['value']
                    metrics = await send('Page.getLayoutMetrics')
                    size = metrics.get('cssContentSize') or metrics.get('contentSize')
                    width = max(1440, int(size['width']))
                    height = int(size['height'])

                    out_dir = os.path.join(ROOT, entry['dir'])
                    os.makedirs(out_dir, exist_ok=True)
                    pdf = await send('Page.printToPDF', {
                        'printBackground': True,
                        'paperWidth': width / 96.0,
                        'paperHeight': 11.0,
                        'marginTop': 0, 'marginBottom': 0,
                        'marginLeft': 0, 'marginRight': 0,
                        'preferCSSPageSize': False,
                    })
                    pdf_path = os.path.join(out_dir, 'page.pdf')
                    with open(pdf_path, 'wb') as f:
                        f.write(base64.b64decode(pdf['data']))

                    png_parts = await capture_parts(send, width, height)
                    for stale in os.listdir(out_dir):
                        if stale.startswith('page-') and stale.endswith('.png'):
                            os.remove(os.path.join(out_dir, stale))
                    names = []
                    for i, data in enumerate(png_parts, 1):
                        name = 'page.png' if i == 1 else f'page-{i}.png'
                        with open(os.path.join(out_dir, name), 'wb') as f:
                            f.write(data)
                        names.append(name)

                    entry['pdf'] = os.path.getsize(pdf_path)
                    entry['png'] = os.path.getsize(os.path.join(out_dir, 'page.png'))
                    entry['png_parts'] = names
                    entry['ok'] = True
                    entry['height'] = height
                    entry['images'] = info['imgs']
                    entry['broken_images'] = info['broken']
                    entry['source'] = 'archive html'
                    entry['url'] = ''
                    done += 1
                except Exception as exc:
                    entry['ok'] = False
                    entry['error'] = str(exc)[:200]
                    failed.append((pid, str(exc)[:120]))
                if (done + len(failed)) % 10 == 0:
                    with open(rep_path, 'w', encoding='utf-8') as f:
                        json.dump(report, f, ensure_ascii=False, indent=1)
                    print(f'processed {done + len(failed)} / {len(report)} '
                          f'(ok {done}, failed {len(failed)})', flush=True)

        with open(rep_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=1)
        print('rendered ok:', done, 'of', len(report))
        print('failed:', len(failed))
        for pid, err in failed[:10]:
            print('  ', pid, err)
        broken = [e for e in report if e.get('broken_images')]
        print('pages with broken images:', len(broken))
        for e in broken[:5]:
            print('  ', e['id'], e['name'], e['broken_images'])
    finally:
        chrome.terminate()
        try:
            chrome.wait(timeout=10)
        except Exception:
            chrome.kill()


asyncio.run(main())
