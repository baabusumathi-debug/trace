#!/usr/bin/env python3
"""build.py <section.json> <out.pdf> — wrap the one transplant section as a deck and render it."""
import json, sys, subprocess, os
B = os.path.dirname(os.path.abspath(__file__))
s = json.load(open(sys.argv[1]))
n = sum(len(b['cards']) for b in s['blocks'])
deck = {"deck": {"title": "Transplant Revision", "short": "Revision · Transplant", "cover_code": "X0",
  "lead": f"Transplant questions hang on two things: who is attacking whom, and how long since the transplant. The facts were already on your cards, split across the infection, neuro, renal and toxicology decks; here they sit side by side. {n} cards, each with a trap you actually fell into.",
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
