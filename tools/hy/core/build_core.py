#!/usr/bin/env python3
"""build_core.py <name> <deck_all.json> <core_ids.json> <render.py> <out.pdf> [extra_id ...]
Filter an HY deck to the chosen cards (original order, original text) and render it."""
import json, sys, subprocess, copy
name, src, idsf, renderer, out = sys.argv[1:6]
ids = set(json.load(open(idsf))) | set(sys.argv[6:])
D = json.load(open(src)); C = copy.deepcopy(D); total = 0; summ = []
secs = []
for s in C['sections']:
    blocks = []
    for b in s['blocks']:
        cards = [c for c in b['cards'] if c['id'] in ids]
        if cards: blocks.append(dict(b, cards=cards))
    n = sum(len(b['cards']) for b in blocks)
    if not n: continue
    total += n; s['blocks'] = blocks
    s['section']['inside'] = [b['title'] for b in blocks]
    s['section']['facts_line'] = f"{n} core cards (of {sum(len(b['cards']) for b in next(x for x in D['sections'] if x['section']['code']==s['section']['code'])['blocks'])}) · " + s['section'].get('facts_line', '')
    secs.append(s); summ.append([s['section']['title'], f"{n} core cards"])
C['sections'] = secs
d = C['deck']; full = sum(len(b['cards']) for s in D['sections'] for b in s['blocks'])
d['title'] = d['title'] + ' · Core'; d['short'] = d.get('short', '') + ' Core'
d['lead'] = (f"The {total} cards from the full {full}-card deck that the evidence points to: every card a real NEET-SS item landed on, "
             f"then the cards the GTs and mocks asked most and where you lost or guessed marks. Card text is unchanged from the fact-checked deck; "
             f"card numbers match the full deck, so a gap in numbering means a card was left out.")
d['sections'] = summ
d['how'] = ['Read the question, answer it in your head, then swipe for the answer.', 'This is the core cut: the foundation cards are left out, so use the full deck to rebuild a topic from the start.', 'The dashed box on each answer is yours for your own hook.']
json.dump(C, open(name + '_core.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', renderer, name + '_core.json', out], check=True)
print(name, total, 'cards ->', out)
