#!/usr/bin/env python3
"""apply_fixes_multi.py draft.json factcheck.json out.json — apply find/replace fixes to a multi-section deck {"sections": [...]}.
card = card id (e.g. W5-02) or "SECTION:W3" for a section field."""
import json, sys
d = json.load(open(sys.argv[1])); fx = json.load(open(sys.argv[2]))
cards = {c['id']: c for s in d['sections'] for b in s['blocks'] for c in b['cards']}
secs = {s['section']['code']: s['section'] for s in d['sections']}
ok, bad = 0, []
for f in fx['fixes']:
    fld = f['field']; cid = f['card']
    if cid.startswith('SECTION'):
        obj, key = secs.get(cid.split(':', 1)[-1]), fld.split('.', 1)[-1]
    elif '.' in fld:
        a_, key = fld.split('.', 1); obj = (cards.get(cid) or {}).get(a_)
    else:
        obj, key = cards.get(cid), fld
    if obj is None or key not in obj: bad.append((cid, fld, 'missing')); continue
    v = obj[key]
    if isinstance(v, str):
        if f['find'] in v: obj[key] = v.replace(f['find'], f['replace'], 1); ok += 1
        else: bad.append((cid, fld, f['find'][:60]))
        continue
    s = json.dumps(v, ensure_ascii=False)
    if f['find'] in s:
        try: obj[key] = json.loads(s.replace(f['find'], f['replace'], 1)); ok += 1
        except Exception as e: bad.append((cid, fld, 'json ' + str(e)))
    else: bad.append((cid, fld, f['find'][:60]))
json.dump(d, open(sys.argv[3], 'w'), ensure_ascii=False, indent=1)
print(f'applied {ok} of {len(fx["fixes"])}')
for b in bad: print('NOT APPLIED', b)
