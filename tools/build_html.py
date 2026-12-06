#!/usr/bin/env python3
"""Build the browsable HTML site for GitHub Pages from the markdown tree.

Writes:
  index.html                  landing page with stats and full table of contents
  files.html                  every file in the repo, grouped and filterable
  site.css                    shared styles
  pages/<nav>/<cat>/<id>/index.html   one HTML page per styleguide page
"""
import html, json, os, re, markdown

ROOT = '/home/hermes/workspace/nuri-design-system-archive'
RAW = os.path.join(ROOT, 'raw')

pages = json.load(open(os.path.join(RAW, 'pages.json')))['pages']
det = json.load(open(os.path.join(RAW, 'styleguide_details.json')))
inv = json.load(open(os.path.join(ROOT, 'inventory.json')))
man = json.load(open(os.path.join(ROOT, 'assets_manifest.json')))
rep = json.load(open(os.path.join(ROOT, 'render_report.json')))
inv_by_id = {p['id']: p for p in inv['pages']}
render_by_id = {r['id']: r for r in rep}

CSS = """
:root{color-scheme:light dark;--bg:#fbfaf8;--fg:#16150f;--muted:#6b675c;--line:#e4e0d6;
--card:#fff;--accent:#b8501f;--accent-soft:#f5e7df;--code:#f1eee7}
@media (prefers-color-scheme:dark){:root{--bg:#141310;--fg:#f0ede4;--muted:#a39e90;
--line:#2c2a24;--card:#1c1a16;--accent:#f08a5a;--accent-soft:#2a1d16;--code:#221f1a}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);
font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,"Helvetica Neue",Arial,sans-serif}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
header.site{border-bottom:1px solid var(--line);background:var(--card);position:sticky;top:0;z-index:10}
header.site .in{max-width:1180px;margin:0 auto;padding:14px 24px;display:flex;gap:20px;align-items:baseline;flex-wrap:wrap}
header.site b{font-size:15px;letter-spacing:.02em}
header.site nav{display:flex;gap:16px;flex-wrap:wrap;font-size:14px}
header.site nav a{color:var(--muted)}
header.site nav a:hover{color:var(--accent);text-decoration:none}
main{max-width:1180px;margin:0 auto;padding:32px 24px 96px}
h1{font-size:30px;line-height:1.25;margin:.2em 0 .5em}
h2{font-size:22px;margin:2em 0 .6em;border-bottom:1px solid var(--line);padding-bottom:6px}
h3{font-size:18px;margin:1.6em 0 .4em}
h4{font-size:16px;margin:1.4em 0 .3em}
p{margin:.7em 0}
hr{border:0;border-top:1px solid var(--line);margin:2em 0}
img{max-width:100%;height:auto;border-radius:6px;border:1px solid var(--line);background:#fff}
code{background:var(--code);padding:1px 5px;border-radius:4px;font-size:13.5px}
pre{background:var(--code);padding:14px 16px;border-radius:8px;overflow:auto;border:1px solid var(--line)}
pre code{background:none;padding:0}
table{border-collapse:collapse;width:100%;margin:1.2em 0;font-size:14px;display:block;overflow-x:auto}
th,td{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}
th{background:var(--accent-soft);font-weight:600;white-space:nowrap}
blockquote{margin:1em 0;padding:8px 14px;border-left:3px solid var(--accent);background:var(--accent-soft);border-radius:0 6px 6px 0}
.meta{color:var(--muted);font-size:13.5px;margin:0 0 20px}
.meta a{color:var(--muted);text-decoration:underline}
.crumb{font-size:13.5px;color:var(--muted);margin-bottom:10px}
.crumb a{color:var(--muted)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:24px 0 32px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px}
.card .n{font-size:26px;font-weight:650;line-height:1.1}
.card .l{color:var(--muted);font-size:13px;margin-top:4px}
.navgroup{margin:28px 0}
.navgroup h2{border:0;margin:0 0 4px;font-size:19px}
.navgroup .cat{color:var(--muted);font-size:13px;margin:14px 0 6px;text-transform:uppercase;letter-spacing:.06em}
ul.pages{list-style:none;margin:0;padding:0;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:var(--card)}
ul.pages li{display:flex;gap:12px;align-items:baseline;justify-content:space-between;
padding:9px 14px;border-top:1px solid var(--line);flex-wrap:wrap}
ul.pages li:first-child{border-top:0}
ul.pages li .t{font-weight:550}
ul.pages li .x{color:var(--muted);font-size:12.5px;white-space:nowrap;display:flex;gap:10px}
ul.pages li .x a{color:var(--muted);text-decoration:underline}
.filter{width:100%;max-width:420px;padding:9px 12px;border:1px solid var(--line);border-radius:8px;
background:var(--card);color:var(--fg);font:inherit;margin:6px 0 14px}
footer.site{border-top:1px solid var(--line);color:var(--muted);font-size:13px;padding:22px 24px;max-width:1180px;margin:0 auto}
.small{font-size:13px;color:var(--muted)}
"""

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{up}site.css">
</head>
<body>
<header class="site"><div class="in">
<b>Nuri Design System</b>
<nav>
<a href="{up}index.html">Home</a>
<a href="{up}files.html">All files</a>
<a href="{up}raw/pages.json">pages.json</a>
<a href="{up}raw/blocks.json">blocks.json</a>
<a href="{up}assets_manifest.json">asset manifest</a>
<a href="https://github.com/nuri-com/nuri-design-system-archive">GitHub</a>
</nav>
</div></header>
<main>
"""

FOOT = """</main>
<footer class="site">Offline archive of the Nuri Design System &middot; taken 6 December 2026 &middot;
<a href="https://github.com/nuri-com/nuri-design-system-archive">source repository</a></footer>
</body>
</html>
"""

with open(os.path.join(ROOT, 'site.css'), 'w') as f:
    f.write(CSS.strip() + '\n')


def human(n):
    for unit in ('B', 'KiB', 'MiB', 'GiB'):
        if n < 1024:
            return f"{n:.0f} {unit}" if unit == 'B' else f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} TiB"


CUSTOM_TAGS = re.compile(r'</?\s*(?:design|shortcut_tiles?|notes|callout|asset)\b[^>]*>', re.I)
DESIGN = re.compile(r'<design\s+figma-url="([^"]+)"[^>]*>', re.I)
TILE = re.compile(r'<shortcut_tile\s+url="([^"]+)"[^>]*>', re.I)
EMPTY_LINK = re.compile(r'\[([^\]]*)\]\(\s*\)')


def clean(md):
    md = DESIGN.sub(lambda m: f"\n\n[Figma source]({m.group(1)})\n\n", md)
    md = TILE.sub('', md)
    md = CUSTOM_TAGS.sub('', md)
    md = EMPTY_LINK.sub(r'\1', md)
    md = re.sub(r'^---\ntitle:.*?\nurl:.*?\n---\n', '', md, flags=re.S | re.M)
    md = re.sub(r'^# .*\n', '', md, count=1)
    return md


def to_html(md):
    return markdown.markdown(md, extensions=['tables', 'fenced_code', 'sane_lists'])


# ------------------------------------------------------------- page pages
groups = {}
written = 0
for p in pages:
    pid = p['id']
    info = inv_by_id.get(pid, {})
    src = None
    for base, dirs, files in os.walk(os.path.join(ROOT, 'pages')):
        if f"{pid}-" in base and 'index.md' in files:
            src = os.path.join(base, 'index.md')
            break
    if not src:
        continue
    d = os.path.dirname(src)
    up = '../' * len(os.path.relpath(d, ROOT).split(os.sep))
    md = clean(open(src).read())
    r = render_by_id.get(pid, {})
    rdir = r.get('dir')
    links = []
    if rdir:
        links.append(f'<a href="{up}{html.escape(rdir)}/page.pdf">PDF</a>')
        for part in (r.get('png_parts') or ['page.png']):
            links.append(f'<a href="{up}{html.escape(rdir)}/{html.escape(part)}">'
                         f'{html.escape(part.replace("page", "PNG").replace(".png", ""))}</a>')
    links.append(f'<a href="{up}{os.path.relpath(src, ROOT)}">markdown</a>')
    links.append(f'<a href="{up}pages-raw/{pid}-{os.path.basename(os.path.dirname(src)).split("-", 1)[1]}.md">raw delta</a>')

    meta = (f'<p class="meta">page id <code>{pid}</code> &middot; '
            f'last updated {html.escape(str(p.get("latest_version_updated_at") or ""))} &middot; '
            + ' &middot; '.join(links) + '</p>')
    crumb = (f'<p class="crumb"><a href="{up}index.html">Home</a> / '
             f'{html.escape(info.get("navigation") or "")} / '
             f'{html.escape((info.get("path") or "").split(" > ")[-1])}</p>')
    body = (HEAD.format(title=f"{p['name']} · Nuri Design System", up=up)
            + crumb + f"<h1>{html.escape(p['name'])}</h1>" + meta
            + to_html(md) + FOOT)
    with open(os.path.join(d, 'index.html'), 'w') as f:
        f.write(body)
    written += 1

    nav = info.get('navigation') or 'Other'
    cat = (info.get('path') or '').split(' > ')[-1] or 'General'
    groups.setdefault(nav, {}).setdefault(cat, []).append({
        'name': p['name'], 'id': pid,
        'html': os.path.relpath(os.path.join(d, 'index.html'), ROOT),
        'url': info.get('url') or '', 'render': rdir or '',
        'parts': r.get('png_parts') or ['page.png'],
    })

print('html pages written:', written)

# ------------------------------------------------------------- landing page
blocks = json.load(open(os.path.join(RAW, 'blocks.json')))['blocks']
versions = sum(len(b['versions']) for b in blocks.values())
total_bytes = sum(d['bytes'] for d in man['downloaded'])
mcp_imgs = len(json.load(open(os.path.join(ROOT, 'mcp', 'asset_map.json'))))
pdf_bytes = sum(r.get('pdf', 0) for r in rep)
png_bytes = sum(r.get('png', 0) for r in rep)

cards = [('69', 'pages with content'), ('107', 'tabs'), (str(len(blocks)), 'design blocks'),
         (str(versions), 'block versions'), (f"{len(man['downloaded'])}", 'API files'),
         (human(total_bytes), 'API download'), (str(mcp_imgs), 'page images'),
         (human(pdf_bytes + png_bytes), 'renders')]

body = HEAD.format(title='Nuri Design System · archive', up='')
body += """<h1>Nuri Design System</h1>
<p class="meta">Complete offline archive &middot; styleguide id <code>53191</code>
&middot; team <code>Nuri</code> &middot; taken 6 December 2026</p>
<p>Everything the styleguide contained is here: every page as text, every design block as image,
thumbnail and Figma inspector JSON, plus a full-page PDF and PNG render of each page. Nothing depends on an external account any more.</p>
<div class="cards">
"""
for n, l in cards:
    body += f'<div class="card"><div class="n">{n}</div><div class="l">{l}</div></div>\n'
body += '</div>\n'

body += '<h2>Contents</h2>\n'
for nav in sorted(groups):
    body += f'<div class="navgroup"><h2>{html.escape(nav)}</h2>\n'
    for cat in sorted(groups[nav]):
        body += f'<div class="cat">{html.escape(cat)}</div>\n<ul class="pages">\n'
        for it in sorted(groups[nav][cat], key=lambda x: x['name'].lower()):
            extra = []
            if it['render']:
                extra.append(f'<a href="{html.escape(it["render"])}/page.pdf">pdf</a>')
                for part in it['parts']:
                    label = part.replace('page', 'png').replace('.png', '')
                    extra.append(f'<a href="{html.escape(it["render"])}/{html.escape(part)}">'
                                 f'{html.escape(label)}</a>')
            body += (f'<li><span class="t"><a href="{it["html"]}">{html.escape(it["name"])}</a></span>'
                     f'<span class="x"><code>{it["id"]}</code>' + ''.join(extra) + '</span></li>\n')
        body += '</ul>\n'
    body += '</div>\n'

body += """<h2>Raw data</h2>
<ul class="pages">
<li><span class="t"><a href="raw/pages.json">raw/pages.json</a></span><span class="x">every page with its editor delta</span></li>
<li><span class="t"><a href="raw/blocks.json">raw/blocks.json</a></span><span class="x">every design block and version</span></li>
<li><span class="t"><a href="raw/styleguide_details.json">raw/styleguide_details.json</a></span><span class="x">styleguide metadata</span></li>
<li><span class="t"><a href="mcp/get-page-all.json">mcp/get-page-all.json</a></span><span class="x">markdown export from the source tool</span></li>
<li><span class="t"><a href="assets_manifest.json">assets_manifest.json</a></span><span class="x">every downloaded file with sha256</span></li>
<li><span class="t"><a href="inventory.json">inventory.json</a></span><span class="x">page inventory</span></li>
<li><span class="t"><a href="render_report.json">render_report.json</a></span><span class="x">render results</span></li>
<li><span class="t"><a href="files.html">files.html</a></span><span class="x">every file in this repository</span></li>
</ul>
<p class="small">Not included: drafts that were never published, comments and page analytics.
Releases and design token sets do not exist on this plan, so nothing was lost there.</p>
"""
body += FOOT
with open(os.path.join(ROOT, 'index.html'), 'w') as f:
    f.write(body)

# ------------------------------------------------------------- files.html
rows = []
skip_dirs = {'.git'}
for base, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in skip_dirs]
    for fn in files:
        p = os.path.join(base, fn)
        rel = os.path.relpath(p, ROOT)
        if rel in ('files.html',):
            continue
        try:
            size = os.path.getsize(p)
        except OSError:
            continue
        rows.append((rel, size))

# never list files that git ignores: they hold tokens and are not published
import subprocess
listed = subprocess.run(['git', 'check-ignore', '--stdin'], cwd=ROOT,
                        input='\n'.join(r for r, _ in rows), capture_output=True, text=True)
ignored = set(listed.stdout.split())
rows = [r for r in rows if r[0] not in ignored]
rows.sort()
total = sum(s for _, s in rows)
by_top = {}
for rel, size in rows:
    by_top.setdefault(rel.split(os.sep)[0], [0, 0])
    by_top[rel.split(os.sep)[0]][0] += 1
    by_top[rel.split(os.sep)[0]][1] += size

fb = HEAD.format(title='All files · Nuri Design System backup', up='')
fb += f'<h1>All files</h1><p class="meta">{len(rows)} files &middot; {human(total)}</p>\n'
fb += '<div class="cards">\n'
for top in sorted(by_top):
    n, s = by_top[top]
    fb += f'<div class="card"><div class="n">{n}</div><div class="l">{html.escape(top)} &middot; {human(s)}</div></div>\n'
fb += '</div>\n'
fb += '<input class="filter" id="f" type="search" placeholder="Filter files, for example png, json, button">\n'
fb += '<table id="t"><thead><tr><th>File</th><th>Size</th></tr></thead><tbody>\n'
for rel, size in rows:
    fb += f'<tr><td><a href="{html.escape(rel)}">{html.escape(rel)}</a></td><td>{human(size)}</td></tr>\n'
fb += """</tbody></table>
<script>
const f=document.getElementById('f'),t=document.getElementById('t');
f.addEventListener('input',()=>{const q=f.value.toLowerCase();
for(const r of t.tBodies[0].rows){r.style.display=r.cells[0].textContent.toLowerCase().includes(q)?'':'none'}});
</script>
"""
fb += FOOT
with open(os.path.join(ROOT, 'files.html'), 'w') as f:
    f.write(fb)
print('wrote index.html, files.html, site.css; files listed:', len(rows), human(total))
