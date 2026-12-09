#!/usr/bin/env python3
"""build.py <section.json> <out.pdf> — wrap the one endocrine section as a deck and render it."""
import json, sys, subprocess, os
B = os.path.dirname(os.path.abspath(__file__))
s = json.load(open(sys.argv[1]))
n = sum(len(b['cards']) for b in s['blocks'])
deck = {"deck": {"title": "Endocrine Revision", "short": "Revision · Endocrine", "cover_code": "E0",
  "lead": f"Endocrine questions are mostly emergencies with exact numbers: DKA and HHS, low glucose, thyroid storm and myxoedema coma, adrenal crisis, phaeochromocytoma, diabetes insipidus and calcium. {n} cards built from your own misses and the real NEET items, each with a trap from your papers.",
  "sections": [[s['section']['title'], f"{n} cards · " + s['section']['facts_line']]],
  "how": ["Read the front and the anchor, say every item aloud (the count is printed), then flip.",
          "A miss, a guess or a slow answer reopens the whole card.",
          "Every trap box is a question from your own papers."]},
  "sections": [s]}
json.dump(deck, open(B + '/deck_all.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', B + '/../render.py', B + '/deck_all.json', sys.argv[2]], check=True)
for b in s['blocks']:
    for c in b['cards']:
        a = c['a'] if isinstance(c['a'], str) else json.dumps(c['a'], ensure_ascii=False)
        print(c['id'], len(a), 'chars')
