#!/usr/bin/env python3
"""build.py <stage> <out.pdf> — assemble work/S*/<stage>.json into deck_all.json and render it.
stage is draft or final. Prints each card's answer length (keep under about 1,600)."""
import json, sys, subprocess, os, glob
B = os.path.dirname(os.path.abspath(__file__))
stage = sys.argv[1]
secs = [json.load(open(f)) for f in sorted(glob.glob(f'{B}/work/S*/{stage}.json'))]
n = sum(len(b['cards']) for s in secs for b in s['blocks'])
deck = {"deck": {"title": "Special Topics Revision", "short": "Revision · Special topics", "cover_code": "S0",
  "lead": f"The last revision deck: every chapter no other deck covers. Obstetrics, bleeding and transfusion, trauma, cancer emergencies, burns and cold, ethics and Indian law, scores, anaphylaxis and the ultrasound extras. {n} cards in {len(secs)} sections, built from the real NEET 2024 and 2025 papers, the DocT library and your own misses.",
  "sections": [[s['section']['title'], f"{sum(len(b['cards']) for b in s['blocks'])} cards · " + s['section']['facts_line']] for s in secs],
  "how": ["Read the front and the line \"the way to hold it\", say every item aloud (the count is printed), then flip.",
          "A miss, a guess or a slow answer reopens the whole card, not just that item.",
          "The trap box is a question from your own papers or the real NEET paper.",
          "Each page prints the deck name and the section number, so the colour is never the only cue."]},
  "sections": secs}
json.dump(deck, open(B + '/deck_all.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', B + '/../render.py', B + '/deck_all.json', sys.argv[2]], check=True)
for s in secs:
    for b in s['blocks']:
        for c in b['cards']:
            a = c['a'] if isinstance(c['a'], str) else json.dumps(c['a'], ensure_ascii=False)
            flag = '  <-- long' if len(a) > 1600 else ''
            print(c['id'], len(a), 'chars', flag)
print(n, 'cards')
