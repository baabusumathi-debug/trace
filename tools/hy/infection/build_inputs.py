#!/usr/bin/env python3
"""Build per-section writer inputs for the HY Infection deck.

Usage: python3 build_inputs.py OUT_DIR
Reads merged.json (classified library + GT questions) and real_neet.json from this folder.
Writes OUT_DIR/I1..I7/questions.json with library + GT questions for that section, and
OUT_DIR/I1..I7/real_neet.json. Existing-card files (cards.json) are added separately from Drive.
"""
import json, os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/hyinf'
SEC = {'ABX': 'I1', 'MDR': 'I2', 'VAP': 'I3', 'LINE': 'I3', 'CDI': 'I3', 'IPC': 'I3', 'CAP': 'I4',
       'FUN': 'I5', 'IMM': 'I6', 'SITE': 'I7', 'TROP': 'I7', 'VIR': 'I7'}  # CNS -> neuro deck, excluded
m = json.load(open(os.path.join(HERE, 'merged.json')))
real = json.load(open(os.path.join(HERE, 'real_neet.json')))
conc = collections.Counter(x['concept'] for x in m['L'] + m['GG'])
for s in sorted(set(SEC.values())):
    os.makedirs(os.path.join(OUT, s), exist_ok=True)
    qs, n = [], 0
    for x in m['L']:
        if SEC.get(x['topic']) != s: continue
        n += 1
        qs.append(dict(id=f'{s}-L{n:03d}', doct_ids=x['ids'], source='DocT QBank/GT: ' + ', '.join(x['src']),
                       topic=x['topic'], concept=x['concept'], concept_count=conc[x['concept']], shape=x['shape'],
                       stem=x['stem'], options=x['options'], key=x['key'], cohort_pct=x.get('cohort'),
                       explanation=x.get('expl', ''), your_result=None))
    n = 0
    for x in m['GG']:
        if SEC.get(x['topic']) != s: continue
        n += 1
        res = []
        for who, k in (('Naven', 'naven'), ('HT', 'ht')):
            r = x.get(k)
            if r:
                res.append(f"{who}: " + {'r': 'right', 'w': 'wrong', 'b': 'blank'}[r[0]] + (' (guessed)' if 'g' in r else ''))
        qs.append(dict(id=f'{s}-G{n:03d}', source=f"{x['paper']} Q{x['n']}", topic=x['topic'], concept=x['concept'],
                       concept_count=conc[x['concept']], shape=x['shape'], stem=x['stem'], options=x['options'],
                       key=x['key'], cohort_pct=x.get('cohort'), explanation=x.get('expl', ''),
                       your_result='; '.join(res) or None))
    json.dump(qs, open(os.path.join(OUT, s, 'questions.json'), 'w'), ensure_ascii=False, indent=1)
    rn = [dict(year=y, item=t, topic=tp) for y, t, tp in real if SEC.get(tp) == s]
    json.dump(rn, open(os.path.join(OUT, s, 'real_neet.json'), 'w'), ensure_ascii=False, indent=1)
    print(s, 'questions', len(qs), 'real', len(rn))
