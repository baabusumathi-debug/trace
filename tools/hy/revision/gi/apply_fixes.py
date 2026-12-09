#!/usr/bin/env python3
"""apply_fixes.py draft.json factcheck.json out.json  — apply fact-check find/replace fixes to a section."""
import json, sys
d = json.load(open(sys.argv[1])); fx = json.load(open(sys.argv[2]))
cards = {c['id']: c for b in d['blocks'] for c in b['cards']}
ok, bad = 0, []
for f in fx['fixes']:
    fld = f['field']
    if f['card'] in ('SECTION', 'DECK', 'TOP') and fld in d and not fld.startswith('section.'):
        obj, key = d, fld
    elif f['card'] == 'SECTION' or fld.startswith('section.'):
        obj, key = d['section'], fld.split('.', 1)[-1]
    elif '.' in fld:
        a_, key = fld.split('.', 1); obj = (cards.get(f['card']) or {}).get(a_)
    else:
        obj, key = cards.get(f['card']), fld
    if obj is None or key not in obj:
        bad.append((f['card'], fld, 'missing')); continue
    v = obj[key]
    if isinstance(v, str):
        if v.count(f['find']) >= 1: obj[key] = v.replace(f['find'], f['replace'], 1); ok += 1
        else: bad.append((f['card'], fld, f['find'][:60]))
        continue
    for dump in (lambda x: json.dumps(x, ensure_ascii=False), json.dumps):
        s = dump(v)
        if f['find'] in s:
            try:
                obj[key] = json.loads(s.replace(f['find'], f['replace'], 1)); ok += 1
            except Exception as e:
                bad.append((f['card'], fld, 'json ' + str(e)))
            break
    else:
        bad.append((f['card'], fld, f['find'][:60]))
json.dump(d, open(sys.argv[3], 'w'), ensure_ascii=False, indent=1)
print(f'applied {ok} of {len(fx["fixes"])}')
for b in bad: print('NOT APPLIED', b)
