#!/usr/bin/env python3
"""Build the browsable markdown site from the design-system dumps.

Inputs (already on disk):
  raw/pages.json, raw/blocks.json, raw/styleguide_details.json
  mcp/get-page-all.json          (design-system MCP markdown per page)
  assets_manifest.json           (downloaded files + sha256)
  inventory.json                 (navigation tree, urls, tabs)

Outputs:
  pages/<nav>/<category>/<id>-<slug>/index.md   one file per page
  pages-raw/<id>-<slug>.md                      markdown rebuilt from raw deltas
  INDEX.md                                      table of contents
"""
import json, os, re, collections

ROOT = '/home/hermes/workspace/nuri-design-system-archive'
RAW = os.path.join(ROOT, 'raw')


def load(p):
    with open(p) as f:
        return json.load(f)


pages = load(os.path.join(RAW, 'pages.json'))['pages']
blocks = load(os.path.join(RAW, 'blocks.json'))['blocks']
det = load(os.path.join(RAW, 'styleguide_details.json'))
inv = load(os.path.join(ROOT, 'inventory.json'))
man = load(os.path.join(ROOT, 'assets_manifest.json'))
mcp = load(os.path.join(ROOT, 'mcp', 'get-page-all.json'))

by_sha = {}
for d in man['downloaded']:
    if d.get('sha256'):
        by_sha[d['sha256']] = d['path']

block_assets = collections.defaultdict(dict)
for d in man['downloaded']:
    if d['kind'] in ('image', 'json', 'thumb'):
        block_assets[(d['page_id'], d['block_id'], d['version_id'])][d['kind']] = d['path']

inv_by_id = {p['id']: p for p in inv['pages']}
blocks_by_page = collections.defaultdict(list)
for bid, b in blocks.items():
    blocks_by_page[b['page_id']].append(b)


def slugify(s):
    s = re.sub(r'[^a-z0-9]+', '-', (s or '').lower().replace('\xa0', ' ')).strip('-')
    return s or 'page'


def path_for(page_id):
    p = inv_by_id.get(page_id, {})
    nav = slugify(p.get('navigation') or 'no-nav')
    cat = slugify((p.get('path') or 'no-category').split(' > ')[-1])
    return os.path.join(nav, cat, f"{page_id}-{slugify(p.get('name'))}")


UP = '../../'


def inline(text, at):
    if at.get('code'):
        text = '`' + text + '`'
    if at.get('bold'):
        text = '**' + text + '**'
    if at.get('italic'):
        text = '*' + text + '*'
    if at.get('link'):
        text = f"[{text}]({at['link']})"
    return text


def delta_to_md(ops):
    """Convert a design-system Quill delta into markdown."""
    out = []
    cur = []
    cur_at = {}

    def emit(at):
        text = ''.join(cur).strip()
        cur.clear()
        if at.get('td'):
            out.append('| ' + text + ' |')
            return
        if not text and not at.get('header') and not at.get('list'):
            out.append('')
            return
        if at.get('header'):
            out.append('#' * int(at['header']) + ' ' + text)
        elif at.get('list'):
            bullet = '1. ' if at['list'] == 'ordered' else '- '
            indent = '  ' * int(at.get('indent') or 0)
            out.append(indent + bullet + text)
        else:
            out.append(text)

    for op in ops:
        ins = op.get('insert')
        at = op.get('attributes') or {}
        if isinstance(ins, str):
            parts = ins.split('\n')
            for i, chunk in enumerate(parts):
                if chunk:
                    cur.append(inline(chunk, at))
                    cur_at = at
                if i < len(parts) - 1:
                    emit(at)
        elif isinstance(ins, dict):
            if cur:
                emit(cur_at)
            if 'divider' in ins:
                out.append('')
                out.append('---')
                out.append('')
            elif 'image-zh' in ins:
                v = ins['image-zh'] or {}
                img = v.get('image') or ''
                if img.startswith('/uploads/'):
                    out.append(f"![image]({UP}assets/uploads/{os.path.basename(img)})")
                elif img.startswith('/images/'):
                    out.append(f"![image]({UP}assets/zhapp/{os.path.basename(img)})")
                elif img:
                    out.append(f"![image]({img})")
            elif 'codev2' in ins:
                v = ins['codev2'] or {}
                out.append('```' + (v.get('syntaxLanguage') or ''))
                out.append(v.get('code') or '')
                out.append('```')
            elif 'dos-donts' in ins:
                dd = ins['dos-donts']
                items = dd if isinstance(dd, list) else [dd]
                for i, item in enumerate(items):
                    if not isinstance(item, dict):
                        continue
                    label = 'Do' if i == 0 else "Don't"
                    out.append(f"> **{label}** — {item.get('text', '')}")
            elif 'shortcut-tiles' in ins:
                for t in ins['shortcut-tiles'] or []:
                    out.append(f"- [{t.get('title')}]({t.get('link')}) — {t.get('description', '')}")
            elif 'sketch-items' in ins:
                v = ins['sketch-items'] or {}
                names = [x.get('display_name') or x.get('name') or '' for x in (v.get('versions') or [])]
                out.append('')
                out.append('**Design assets:** ' + ', '.join(n for n in names if n))
                out.append('')
            elif 'embed' in ins:
                out.append('*(embedded content)*')
            elif 'table-image' in ins:
                out.append('*(table with images)*')
            else:
                out.append('*(unsupported block: ' + ', '.join(sorted(ins)) + ')*')
    if cur:
        emit(cur_at)
    text = '\n'.join(out)
    text = re.sub(r'\n{3,}', '\n\n', text).strip()
    return text + '\n'


def asset_table(page_id):
    rows = []
    for b in blocks_by_page.get(page_id, []):
        for v in b['versions']:
            a = block_assets.get((page_id, b['id'], v.get('version_id')), {})
            name = v.get('display_name') or v.get('name') or v.get('path') or '(unnamed)'
            rows.append((name, v.get('kind') or '', v.get('library_name') or '',
                         v.get('image_width'), v.get('image_height'), a.get('image'), a.get('json')))
    if not rows:
        return ''
    md = ['', '## Design assets', '',
          '| Item | Kind | Figma library | Size | Image | Figma JSON |',
          '|---|---|---|---|---|---|']
    for name, kind, lib, w, h, img, data in rows:
        size = f"{w}×{h}" if w and h else ''
        im = f"[png]({UP}{img})" if img else ''
        js = f"[json]({UP}{data})" if data else ''
        md.append(f"| {name} | {kind} | {lib} | {size} | {im} | {js} |")
    return '\n'.join(md) + '\n'


asset_map = {}
_am = os.path.join(ROOT, 'mcp', 'asset_map.json')
if os.path.exists(_am):
    asset_map = json.load(open(_am))


def rewrite_mcp(md):
    """Point local-image://<sha> links at the downloaded file."""
    def rep(m):
        sha = m.group(2)
        entry = asset_map.get(sha) or asset_map.get(m.group(1))
        path = entry.get('path') if isinstance(entry, dict) else entry
        if not path:
            path = by_sha.get(sha)
        if path:
            return f"![]({UP}{path})"
        return f"*(image {sha[:12]} not in asset dump)*"
    md = re.sub(r'!\[[^\]]*\]\((local-image://([a-f0-9]{64}))\)', rep, md)
    md = re.sub(r'local-image://([a-f0-9]{64})', rep, md)
    return md


EMPTY_LINK = re.compile(r'\[([^\]]*)\]\(\s*\)')


def tabs_of(p):
    try:
        content = json.loads(p['content']) if p.get('content') else {}
    except Exception:
        content = {}
    return sorted((content.get('tabs') or {}).items(),
                  key=lambda kv: (kv[1].get('order') is None, kv[1].get('order') or 0))


os.makedirs(os.path.join(ROOT, 'pages'), exist_ok=True)
os.makedirs(os.path.join(ROOT, 'pages-raw'), exist_ok=True)
index_rows = []
missing_mcp = []
img_hits = 0
img_miss = 0

for p in pages:
    pid = p['id']
    info = inv_by_id.get(pid, {})
    rel = path_for(pid)
    UP = '../' * (len(rel.split(os.sep)) + 1)
    d = os.path.join(ROOT, 'pages', rel)
    os.makedirs(d, exist_ok=True)

    body = mcp.get(str(pid))
    if isinstance(body, str) and body.strip():
        body = rewrite_mcp(body)
        img_hits += len(re.findall(r'!\[\]\(\.\./+assets/', body))
    else:
        missing_mcp.append(pid)
        parts = []
        for tuid, tab in tabs_of(p):
            parts.append(f"\n## {tab.get('name') or 'Tab'}\n")
            parts.append(delta_to_md((tab.get('content') or {}).get('ops', [])))
        body = '\n'.join(parts)

    header = [f"# {p['name']}", '',
              f"- page id: `{pid}`",
              f"- navigation: {info.get('navigation') or ''} / {info.get('path') or ''}",
              f"- last updated: {p.get('latest_version_updated_at') or ''}",
              f"- version id: {p.get('version_id')}", '']
    body = EMPTY_LINK.sub(r'\1', body)
    with open(os.path.join(d, 'index.md'), 'w') as f:
        f.write('\n'.join(header) + '\n' + body.strip() + '\n' + asset_table(pid))

    raw_parts = [f"# {p['name']} (raw delta export)", '', f"page id `{pid}`", '']
    UP = '../'
    for tuid, tab in tabs_of(p):
        raw_parts.append(f"\n## Tab: {tab.get('name') or tuid}\n")
        raw_parts.append(delta_to_md((tab.get('content') or {}).get('ops', [])))
    with open(os.path.join(ROOT, 'pages-raw', f"{pid}-{slugify(p['name'])}.md"), 'w') as f:
        f.write(EMPTY_LINK.sub(r'\1', '\n'.join(raw_parts)))

    index_rows.append((info.get('navigation') or '', info.get('path') or '', p['name'], pid,
                       info.get('url') or '', os.path.join('pages', rel, 'index.md'),
                       len(blocks_by_page.get(pid, []))))

print('pages written:', len(pages))
print('mcp markdown used:', len(pages) - len(missing_mcp), 'raw fallback:', missing_mcp)
print('local image links from MCP markdown:', img_hits)

lines = ['# Nuri Design System — archive', '',
         f"Styleguide id `{det['id']}` · team `{det['team_name']}`", '',
         f"Pages: {len(pages)} · design blocks: {len(blocks)} · block versions: "
         f"{sum(len(b['versions']) for b in blocks.values())} · "
         f"downloaded files: {len(man['downloaded'])}", '',
         '## Contents', '',
         '| Navigation | Category | Page | id | Blocks |',
         '|---|---|---|---|---:|']
for nav, cat, name, pid, url, path, nb in sorted(index_rows):
    lines.append(f"| {nav} | {cat} | [{name}]({path}) | `{pid}` | {nb} |")

lines += ['', '## Pages without content', '',
          'Present in the navigation tree but empty; the source tool redirected them to the styleguide home.', '',
          '| id | uid | Category | Name |', '|---|---|---|---|']
for m in inv['pages_without_content']:
    lines.append(f"| `{m['id']}` | `{m.get('uid')}` | {m.get('path')} | {m.get('name')} |")

lines += ['', '## Raw data', '',
          '- `raw/pages.json` — every page with its Quill delta and ProseMirror tree',
          '- `raw/blocks.json` — every design block and all its versions',
          '- `raw/styleguide_details.json` — styleguide metadata, navigation, categories',
          '- `mcp/get-page-all.json` — markdown export from the source tool',
          '- `mcp/list-pages.json` — MCP navigation hierarchy',
          '- `assets_manifest.json` — every downloaded file with size and sha256',
          '- `assets/blocks/<block>/<version>__image.png` — Figma renders',
          '- `assets/blocks/<block>/<version>__thumb.png` — thumbnails',
          '- `assets/blocks/<block>/<version>__data.json` — Figma inspector JSON',
          '- `assets/uploads/` — images uploaded directly into pages', '']
with open(os.path.join(ROOT, 'INDEX.md'), 'w') as f:
    f.write('\n'.join(lines))
print('wrote INDEX.md')
