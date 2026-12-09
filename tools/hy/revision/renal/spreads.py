"""Re-order a revision deck PDF for two-page view: each card's question on an odd page, its answer beside it on the next even page.
A two-page answer gets the question page again: Q | A1, then Q | A2. Card content is not changed; blank pages pad the gaps.
usage: python3 spreads.py in.pdf out.pdf"""
import sys, re, pypdf
r = pypdf.PdfReader(sys.argv[1]); w = pypdf.PdfWriter()
def kind(p):
    t = re.sub(r'[\s\x00]+', '', p.extract_text() or '')
    if not re.match(r'[A-Z]\d+-\d\d', t): return '-'          # card pages start with their card id
    if 'ANSWER' in t: return 'A'
    if 'RECALLALL' in t: return 'Q'
    return '-'
pages = list(r.pages); kinds = [kind(p) for p in pages]
W, H = float(pages[0].mediabox.width), float(pages[0].mediabox.height)
out = []
i = 0
while i < len(pages):
    if kinds[i] == 'Q':
        q = pages[i]; ans = []
        i += 1
        while i < len(pages) and kinds[i] == 'A': ans.append(pages[i]); i += 1
        if len(out) % 2: out.append(None)          # question must land on an odd page
        for a in ans: out += [q, a]
    else:
        out.append(pages[i]); i += 1
for p in out:
    if p is None: w.add_blank_page(W, H)
    else: w.add_page(p)
w.write(sys.argv[2])
print(len(pages), '->', len(out), 'pages;', kinds.count('Q'), 'cards')
