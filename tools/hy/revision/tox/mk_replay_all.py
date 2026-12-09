#!/usr/bin/env python3
"""Build per-section blind-replay inputs, routing each question to the section that OWNS its card.
Usage: python3 mk_replay_all.py [--draft]"""
import json, os, sys, collections
B = os.path.dirname(os.path.abspath(__file__)) + '/'
order = ['T1','T2','T3','T4','T5','T6','T7','T8','T9','T10','T11','T12','T13']
name = 'draft.json' if '--draft' in sys.argv else 'final.json'
qs = {q['id']: q for q in json.load(open(B + 'tox_classified.json'))['questions']}
owner, cov = {}, {}
for s in order:
    d = json.load(open(f'{B}work/{s}/{name}'))
    for b in d['blocks']:
        for c in b['cards']: owner[c['id']] = s
    for qid, tgt in d['coverage'].items():
        t = str(tgt)
        if qid in cov and not t.startswith(('cut', 'out')): cov[qid] = t
        elif qid not in cov: cov[qid] = t
missing = [q for q in qs if q not in cov]
bad = {q: t for q, t in cov.items() if not t.startswith(('cut', 'out')) and t not in owner}
groups = collections.defaultdict(list)
for qid, t in cov.items():
    if t.startswith(('cut', 'out')) or t not in owner: continue
    groups[owner[t]].append(qid)
for s in order:
    ids = sorted(groups[s])
    json.dump([dict(id=i, stem=qs[i]['stem'], options=qs[i]['options']) for i in ids],
              open(f'{B}work/{s}/replay_q.json', 'w'), ensure_ascii=False, indent=0)
    json.dump({i: dict(key=qs[i]['key'], card=cov[i]) for i in ids},
              open(f'{B}work/{s}/replay_keys.json', 'w'), ensure_ascii=False)
print(' '.join(f'{s}:{len(groups[s])}' for s in order))
print('replayed', sum(len(v) for v in groups.values()), 'of', len(qs),
      '| cut/out', sum(1 for t in cov.values() if t.startswith(('cut','out'))),
      '| uncovered', len(missing), '| unknown card', len(bad))
if missing: print('UNCOVERED', missing[:20])
if bad: print('UNKNOWN CARD', list(bad.items())[:20])
