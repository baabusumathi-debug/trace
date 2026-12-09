#!/usr/bin/env python3
"""Add/refresh the 'Revision GI & Liver' preset in the timer (root + test copies)."""
import json, os, re
B = os.path.dirname(os.path.abspath(__file__)) + '/'
order = ['G1','G2','G3','G4','G5','G6']
rows = []
for i, k in enumerate(order, 1):
    s = json.load(open(f'{B}work/{k}/final.json'))
    n = sum(len(b['cards']) for b in s['blocks'])
    rows.append(f"['{k}','{i} {s['section']['short']}',{n}]")
total = sum(int(r.rsplit(',', 1)[1][:-1]) for r in rows)
deck_js = ("  // Revision · GI & Liver (9 Dec): card IDs G1-01… match the printed PDF.\n"
           "  gi: { label: 'Revision GI & Liver', deck: mkDeck([\n    "
           + ",\n    ".join(",".join(rows[i:i+3]) for i in range(0, len(rows), 3)) + "]) }\n")
btn = f'    <button id="bDeckGI">Load Revision GI &amp; Liver ({total})</button>\n'
for p in ('/home/claude/trace/timer/index.html', '/home/claude/trace/test/timer/index.html'):
    s = open(p).read()
    s = re.sub(r'\n  // Revision · GI & Liver.*?\n  gi: \{.*?\]\]\) \}\n', '\n', s, flags=re.S)
    s = re.sub(r'\n    <button id="bDeckGI">.*?</button>', '', s)
    s = re.sub(r"\n\$\('bDeckGI'\)\.onclick[^\n]*", '', s)
    s = s.replace("['T13','13 The rest',3]]) },\n", "['T13','13 The rest',3]]) }\n")
    anchor = "    ['T13','13 The rest',3]]) }\n"
    assert anchor in s, 'tox preset anchor not found in ' + p
    s = s.replace(anchor, anchor[:-1] + ",\n" + deck_js)
    bt = '    <button id="bDeckTox">Load Revision Toxicology (37)</button>\n'
    assert bt in s, 'tox button anchor not found in ' + p
    s = s.replace(bt, bt + btn)
    hook = "$('bDeckTox').onclick = () => { $('deckIn').value = deckText(DECKS.tox.deck); saveDeck($('deckIn').value); };\n"
    assert hook in s, 'tox hook anchor not found in ' + p
    s = s.replace(hook, hook + "$('bDeckGI').onclick = () => { $('deckIn').value = deckText(DECKS.gi.deck); saveDeck($('deckIn').value); };\n")
    open(p, 'w').write(s)
    print('patched', p)
print(total, 'cards in the GI preset')
