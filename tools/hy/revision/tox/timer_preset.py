#!/usr/bin/env python3
"""Add/refresh the 'Revision Toxicology' preset in the timer (root + test copies)."""
import json, os, re
B = os.path.dirname(os.path.abspath(__file__)) + '/'
order = ['T1','T2','T3','T4','T5','T6','T7','T8','T9','T10','T11','T12','T13']
rows = []
for i, k in enumerate(order, 1):
    s = json.load(open(f'{B}work/{k}/final.json'))
    n = sum(len(b['cards']) for b in s['blocks'])
    rows.append(f"['{k}','{i} {s['section']['short']}',{n}]")
total = sum(int(r.rsplit(',', 1)[1][:-1]) for r in rows)
deck_js = ("  // Revision · Toxicology (9 Dec): card IDs T1-01… match the printed PDF.\n"
           "  tox: { label: 'Revision Toxicology', deck: mkDeck([\n    "
           + ",\n    ".join(",".join(rows[i:i+3]) for i in range(0, len(rows), 3)) + "]) }\n")
btn = f'    <button id="bDeckTox">Load Revision Toxicology ({total})</button>\n'
for p in ('/home/claude/trace/timer/index.html', '/home/claude/trace/test/timer/index.html'):
    s = open(p).read()
    s = re.sub(r'\n  // Revision · Toxicology.*?\n  tox: \{.*?\}\) \}\n', '\n', s, flags=re.S)
    s = re.sub(r'\n    <button id="bDeckTox">.*?</button>', '', s)
    s = re.sub(r"\n\$\('bDeckTox'\)\.onclick[^\n]*", '', s)
    anchor = "['K4','4 Running CRRT',5],['K5','5 Drugs and the kidney',5],['K6','6 The kidney patient in the ICU',3]]) }\n"
    assert anchor in s, 'renal preset anchor not found in ' + p
    s = s.replace(anchor, anchor[:-1] + ",\n" + deck_js)
    bt = '    <button id="bDeckRenal">Load Revision Renal &amp; CRRT (32)</button>\n'
    assert bt in s, 'renal button anchor not found in ' + p
    s = s.replace(bt, bt + btn)
    hook = "$('bDeckRenal').onclick = () => { $('deckIn').value = deckText(DECKS.renal.deck); saveDeck($('deckIn').value); };\n"
    assert hook in s, 'renal hook anchor not found in ' + p
    s = s.replace(hook, hook + "$('bDeckTox').onclick = () => { $('deckIn').value = deckText(DECKS.tox.deck); saveDeck($('deckIn').value); };\n")
    open(p, 'w').write(s)
    print('patched', p)
print(total, 'cards in the tox preset')
