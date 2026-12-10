#!/usr/bin/env python3
"""Add/refresh the 'Revision Special Topics' preset in the timer: test/timer first, then timer/ (same file)."""
import json, os, re, glob
B = os.path.dirname(os.path.abspath(__file__)) + '/'
R = '/home/claude/trace/'
rows = []
for i, f in enumerate(sorted(glob.glob(B + 'work/S*/final.json')), 1):
    s = json.load(open(f))
    n = sum(len(b['cards']) for b in s['blocks'])
    rows.append(f"['{s['section']['code']}','{i} {s['section']['short']}',{n}]")
total = sum(int(r.rsplit(',', 1)[1][:-1]) for r in rows)
deck_js = ("  // Revision · Special topics (10 Dec): card IDs S1-01… match the printed PDF.\n"
           "  special: { label: 'Revision Special Topics', deck: mkDeck([\n    "
           + ",\n    ".join(",".join(rows[i:i+3]) for i in range(0, len(rows), 3)) + "]) }\n")
btn = f'    <button id="bDeckSpecial">Load Revision Special Topics ({total})</button>\n'
for p in (R + 'test/timer/index.html', R + 'timer/index.html'):
    s = open(p).read()
    s = re.sub(r',\n  // Revision · Special topics.*?\n  special: \{.*?\]\]\) \}\n', '\n', s, flags=re.S)
    s = re.sub(r'\n    <button id="bDeckSpecial">.*?</button>', '', s)
    s = re.sub(r"\n\$\('bDeckSpecial'\)\.onclick[^\n]*", '', s)
    end = "]]) }\n};\nconst DEFAULT_DECK"
    assert s.count(end) == 1, 'deck list end not found in ' + p
    s = s.replace(end, "]]) },\n" + deck_js + "};\nconst DEFAULT_DECK")
    btns = list(re.finditer(r'    <button id="bDeck[A-Za-z]+">Load [^<]*</button>\n', s))
    assert btns, 'no deck buttons in ' + p
    i = btns[-1].end(); s = s[:i] + btn + s[i:]
    hooks = list(re.finditer(r"\$\('bDeck[A-Za-z]+'\)\.onclick = \(\) => \{ \$\('deckIn'\)[^\n]*\n", s))
    assert hooks, 'no deck hooks in ' + p
    i = hooks[-1].end(); s = s[:i] + "$('bDeckSpecial').onclick = () => { $('deckIn').value = deckText(DECKS.special.deck); saveDeck($('deckIn').value); };\n" + s[i:]
    open(p, 'w').write(s)
    print('patched', p)
print(total, 'cards in the Special topics preset')
