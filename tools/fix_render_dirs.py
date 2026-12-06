#!/usr/bin/env python3
"""Normalise render directory names so every URL is plain ASCII.

render_pages.py kept '&' in category names. Rename those directories to use
'and', and update render_report.json so the site links stay correct.
"""
import json, os, re, shutil

ROOT = '/home/hermes/workspace/nuri-design-system-archive'
rep_path = os.path.join(ROOT, 'render_report.json')
rep = json.load(open(rep_path))


def clean(seg):
    seg = seg.replace('&', 'and')
    seg = re.sub(r'[^A-Za-z0-9._-]+', '-', seg)
    return re.sub(r'-{2,}', '-', seg).strip('-').lower()


changed = 0
for r in rep:
    old = r['dir']
    parts = old.split(os.sep)
    new_parts = [clean(p) for p in parts]
    new = os.sep.join(new_parts)
    if new == old:
        continue
    src = os.path.join(ROOT, old)
    dst = os.path.join(ROOT, new)
    if os.path.isdir(src):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.exists(dst):
            shutil.rmtree(dst)
        shutil.move(src, dst)
    r['dir'] = new
    changed += 1

# drop directories that are now empty
for base, dirs, files in os.walk(os.path.join(ROOT, 'render'), topdown=False):
    if not os.listdir(base):
        os.rmdir(base)

json.dump(rep, open(rep_path, 'w'), indent=1)
print('renamed render dirs:', changed)
bad = [r['dir'] for r in rep if not re.fullmatch(r'[a-z0-9._/-]+', r['dir'])]
print('dirs with non-url characters left:', len(bad))
for b in bad[:10]:
    print(' ', b)
missing = [r['dir'] for r in rep if not os.path.exists(os.path.join(ROOT, r['dir'], 'page.pdf'))]
print('missing pdf after rename:', len(missing))
