#!/usr/bin/env python3
"""build.py <stage> <out.pdf> — assemble work/V*/<stage>.json into deck_all.json and render it.
stage is draft or final. Prints each card's answer length (keep under about 1,600)."""
import json, sys, subprocess, os, glob
B = os.path.dirname(os.path.abspath(__file__))
stage = sys.argv[1]
secs = [json.load(open(f)) for f in sorted(glob.glob(f'{B}/work/V*/{stage}.json'))]
n = sum(len(b['cards']) for s in secs for b in s['blocks'])
deck = {"deck": {"title": "Sepsis and Shock Revision", "short": "Revision · Sepsis and shock", "cover_code": "V0",
  "lead": f"Everything on sepsis and shock in one deck: recognition and the first hour, fluids and fluid responsiveness, perfusion targets, pressors and steroids, every other shock (haemorrhagic, neurogenic, anaphylactic), and the mechanisms and trials. {n} cards in {len(secs)} sections, built from the real NEET 2024 and 2025 papers, the DocT library and your own misses. Section V5 replaces Special Topics S3-02 to S3-05, S3-07 and S8-01.",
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
