#!/usr/bin/env python3
"""build.py <draft_or_final.json> <out.pdf> — sections W1..Wn, renders with ../render.py, puts the nephron picture after the cover."""
import json, sys, subprocess, os
from pypdf import PdfReader, PdfWriter
B = os.path.dirname(os.path.abspath(__file__))
src = json.load(open(sys.argv[1])); secs = src['sections']
n = sum(len(b['cards']) for s in secs for b in s['blocks'])
deck = {"deck": {"title": "Sodium, Water and the Nephron", "short": "Revision · Sodium and water", "cover_code": "W0",
  "lead": (f"One picture, the nephron, holds sodium, water, potassium and the tubular syndromes. Sodium level is a water problem run by ADH; "
           f"body volume is a sodium problem run by aldosterone. Every syndrome copies a diuretic at its segment. {n} cards, each naming the number on the picture it lives at."),
  "sections": [[s['section']['title'], f"{sum(len(b['cards']) for b in s['blocks'])} cards · " + s['section'].get('facts_line', '')] for s in secs],
  "how": ["The page after this one is the picture: glance at it before each section.",
          "Read the question, say every item aloud (the count is printed), then flip.",
          "Every trap box is a question from your own papers or the real NEET-SS."]},
  "sections": secs}
json.dump(deck, open(B + '/deck_all.json', 'w'), ensure_ascii=False, indent=1)
tmp = B + '/_cards.pdf'
subprocess.run(['python3', B + '/../render.py', B + '/deck_all.json', tmp], check=True)
r = PdfReader(tmp); pic = PdfReader(B + '/nephron_page.pdf'); w = PdfWriter()
w.add_page(r.pages[0]); w.add_page(pic.pages[0])
for p in r.pages[1:]: w.add_page(p)
w.write(sys.argv[2]); os.remove(tmp)
for s in secs:
    for b in s['blocks']:
        for c in b['cards']:
            a = c['a'] if isinstance(c['a'], str) else json.dumps(c['a'], ensure_ascii=False)
            print(c['id'], len(a), 'chars')
