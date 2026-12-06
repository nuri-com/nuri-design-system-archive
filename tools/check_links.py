#!/usr/bin/env python3
"""Verify every relative link in the generated markdown and HTML resolves."""
import html, json, os, re, sys

ROOT = '/home/hermes/workspace/nuri-design-system-archive'
bad, checked = [], 0
targets = []
for base, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d != '.git']
    for fn in files:
        if fn.endswith(('.md', '.html')):
            targets.append(os.path.join(base, fn))

for p in targets:
    txt = open(p, encoding='utf-8', errors='replace').read()
    links = re.findall(r'\]\(([^)\s]+)\)', txt) + re.findall(r'(?:href|src)="([^"]+)"', txt)
    for link in links:
        if link.startswith(('http://', 'https://', '#', 'mailto:', 'data:')):
            continue
        link = html.unescape(link)
        checked += 1
        target = os.path.normpath(os.path.join(os.path.dirname(p), link.split('#')[0]))
        if not os.path.exists(target):
            bad.append((os.path.relpath(p, ROOT), link))

print('files scanned:', len(targets), 'relative links checked:', checked, 'broken:', len(bad))
for p, l in bad[:20]:
    print(' ', p, '->', l)
sys.exit(1 if bad else 0)
