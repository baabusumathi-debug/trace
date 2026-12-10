#!/usr/bin/env python3
"""Add/refresh the 'Revision Biostats & Epi' preset in the timer (root + test copies). Idempotent."""
import json, os, re
B = os.path.dirname(os.path.abspath(__file__)) + '/'
order = ['B1', 'B2', 'B3']
rows = []
for i, k in enumerate(order, 1):
    s = json.load(open(f'{B}work/{k}/final.json'))
    n = sum(len(b['cards']) for b in s['blocks'])
    rows.append(f"['{k}','{i} {s['section']['short']}',{n}]")
total = sum(int(r.rsplit(',', 1)[1][:-1]) for r in rows)
deck_js = ("  // Revision · Biostats & Epi (10 Dec): card IDs B1-01… match the printed PDF.\n"
           "  biostat: { label: 'Revision Biostats & Epi', deck: mkDeck([\n    " + ",".join(rows) + "]) }\n")
btn = f'    <button id="bDeckBio">Load Revision Biostats &amp; Epi ({total})</button>\n'
gi_end = "    ['G4','4 Pancreas',5],['G5','5 Nutrition',3],['G6','6 Bleeding and abdomen',8]]) }"
for p in ('/home/claude/trace/timer/index.html', '/home/claude/trace/test/timer/index.html'):
    s = open(p).read()
    s = re.sub(r'\n  // Revision · Biostats & Epi.*?\n  biostat: \{.*?\]\]\) \}\n', '\n', s, flags=re.S)
    s = s.replace(gi_end + ",\n", gi_end + "\n")
    s = re.sub(r'\n    <button id="bDeckBio">.*?</button>', '', s)
    s = re.sub(r"\n\$\('bDeckBio'\)\.onclick[^\n]*", '', s)
    assert gi_end + "\n" in s, 'GI preset anchor not found in ' + p
    s = s.replace(gi_end + "\n", gi_end + ",\n" + deck_js, 1)
    bt = '    <button id="bDeckGI">Load Revision GI &amp; Liver (31)</button>\n'
    assert bt in s; s = s.replace(bt, bt + btn)
    hook = "$('bDeckGI').onclick = () => { $('deckIn').value = deckText(DECKS.gi.deck); saveDeck($('deckIn').value); };\n"
    assert hook in s
    s = s.replace(hook, hook + "$('bDeckBio').onclick = () => { $('deckIn').value = deckText(DECKS.biostat.deck); saveDeck($('deckIn').value); };\n")
    open(p, 'w').write(s); print('patched', p)
print(total, 'cards in the biostat preset')
