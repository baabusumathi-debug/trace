#!/usr/bin/env python3
"""Per-section writer inputs for the Resp & MV revision deck: questions.json, real_neet.json, clusters.json (cards.json added from old decks)."""
import json, os, re, collections
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'work')
m = json.load(open(os.path.join(HERE, 'merged.json'))); cm = json.load(open(os.path.join(HERE, 'cluster_map.json')))
real = json.load(open(os.path.join(HERE, 'real_neet.json')))
conc = collections.Counter(x['concept'] for x in m['L'])
gt = collections.defaultdict(list)
for g in m['GG']: gt[g['lib_id']].append(g)
def opt(opts, l):
    for o in opts or []:
        if l and o.strip().startswith(l): return re.sub(r'\s+', ' ', o).strip()
    return l
def res(g):
    out = []
    for who, k, pk in (('Naven', 'naven', 'naven_pick'), ('HT', 'ht', 'ht_pick')):
        r = g.get(k)
        if not r: continue
        s = {'r': 'right', 'w': 'wrong', 'b': 'blank'}[r[0]] + (' (guessed)' if 'g' in r else '')
        if r[0] == 'w' and g.get(pk): s += f" — picked {opt(g['options'], g[pk])}"
        out.append(f"{who} ({g['paper']} Q{g['n']}): {s}")
    return out
for sec in ['R1', 'R2', 'R3', 'R4', 'R5', 'R6']:
    d = os.path.join(OUT, sec); os.makedirs(d, exist_ok=True)
    qs = []
    for x in m['L']:
        c = cm.get(x['id'])
        if not c or not c.startswith(sec): continue
        yr = [s for g in gt.get(x['id'], []) for s in res(g)]
        qs.append(dict(id=x['id'], cluster=c, source='DocT: ' + ', '.join(x['src']), concept=x['concept'],
                       concept_count=conc[x['concept']], shape=x['shape'], stem=x['stem'], options=x['options'],
                       key=x['key'], key_text=opt(x['options'], x['key']), cohort_pct=x.get('cohort'),
                       explanation=x.get('expl', ''), your_result='; '.join(yr) or None))
    rn = [dict(r, cluster=cm.get(f"NEET{r['year']}-{r['rid']}")) for r in real if (cm.get(f"NEET{r['year']}-{r['rid']}") or '').startswith(sec)]
    cl = collections.defaultdict(lambda: {'questions': [], 'real_neet': []})
    for q in qs: cl[q['cluster']]['questions'].append(q['id'])
    for r in rn: cl[r['cluster']]['real_neet'].append(f"{r['year']} {r['rid']}: {r['item']}")
    json.dump(qs, open(os.path.join(d, 'questions.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(rn, open(os.path.join(d, 'real_neet.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(dict(sorted(cl.items())), open(os.path.join(d, 'clusters.json'), 'w'), ensure_ascii=False, indent=1)
    print(sec, 'questions', len(qs), 'real', len(rn), 'clusters', len(cl))
