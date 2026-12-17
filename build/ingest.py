#!/usr/bin/env python3
"""Copy canvas files that an artifact read saved to disk into build/src, matched by SHA-256.

usage: python3 build/ingest.py MANIFEST.json SCAN_DIR [SCAN_DIR...]
MANIFEST.json: {"files":[{"path":"project/Main.dc.html","sha256":"<hex>"}, ...]}  (path and sha256 as the artifact tools report them)
Only project/*.dc.html entries are used. Exits 1 if any listed file is not found.
"""
import sys, os, json, hashlib, re, shutil
here = os.path.dirname(os.path.abspath(__file__)); dst = os.path.join(here, 'src')
man = json.load(open(sys.argv[1])); want = {}
for f in man['files']:
    m = re.fullmatch(r'project/([A-Za-z0-9-]+\.dc\.html)', f.get('path', ''))
    if m and re.fullmatch(r'[0-9a-f]{64}', f.get('sha256', '')): want[f['sha256']] = m.group(1)
found = {}
for root in sys.argv[2:]:
    for d, _, names in os.walk(root):
        for n in names:
            p = os.path.join(d, n)
            try:
                if os.path.islink(p) or os.path.getsize(p) > 2_000_000: continue
                h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
            except OSError: continue
            if h in want: found[h] = p
missing = [want[h] for h in want if h not in found]
if missing: sys.exit('not found on disk: ' + ', '.join(sorted(missing)))
changed = []
for h, name in sorted(want.items(), key=lambda x: x[1]):
    t = os.path.join(dst, name); old = open(t, 'rb').read() if os.path.exists(t) else None
    new = open(found[h], 'rb').read()
    if old != new: shutil.copyfile(found[h], t); changed.append(name)
gone = sorted(n for n in os.listdir(dst) if n.endswith('.dc.html') and n not in want.values())
print(json.dumps({'changed': changed, 'unchanged': len(want) - len(changed), 'in_repo_but_not_in_canvas': gone}))
