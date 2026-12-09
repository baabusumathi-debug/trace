#!/usr/bin/env python3
"""select_core.py <scores.json> <N> -> prints and writes <scores>.core.json: every card with a real NEET hit, then top score, to N."""
import json, sys, collections
S = json.load(open(sys.argv[1])); N = int(sys.argv[2])
pick = [s for s in S if s['real'] > 0]
rest = sorted([s for s in S if s['real'] == 0 and s['score'] > 0], key=lambda s: -s['score'])
for s in rest:
    if len(pick) >= N: break
    pick.append(s)
ids = {s['id'] for s in pick}
order = [s for s in S if s['id'] in ids]
json.dump([s['id'] for s in order], open(sys.argv[1].replace('.json', '.core.json'), 'w'))
print(len(order), 'cards · real hits', sum(1 for s in order if s['real']), '· cut-off score', min(s['score'] for s in order))
print(collections.Counter(s['sec'] for s in order), 'of', collections.Counter(s['sec'] for s in S))
