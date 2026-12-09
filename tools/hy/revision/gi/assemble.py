#!/usr/bin/env python3
"""Assemble the GI revision deck: python3 assemble.py out.pdf [--draft]"""
import json, sys, subprocess, re, os
B = os.path.dirname(os.path.abspath(__file__)) + '/'
R = '/home/claude/trace/tools/hy/revision/render.py'
order = ['G1','G2','G3','G4','G5','G6']
name = 'draft.json' if '--draft' in sys.argv else 'final.json'
secs = [json.load(open(f'{B}work/{k}/{name}')) for k in order]
ncards = sum(len(b['cards']) for s in secs for b in s['blocks'])
def fl(s):
    n = sum(len(b['cards']) for b in s['blocks'])
    return f"{n} card{'' if n==1 else 's'} · " + re.sub(r'\s*·\s*\d+ cards\s*$', '', s['section'].get('facts_line', ''))
for s in secs: s['section']['short'] = s['section'].get('short') or s['section']['title']
def cutline(x): return re.sub(r'^[A-Za-z0-9\-]+\s*:\s*', '', x.strip(), count=1)
cut = [[s['section']['code'], s['section']['short'], [cutline(x) for x in s.get('cut', [])]] for s in secs]
ncut = sum(len(c[2]) for c in cut)
deck = {
    "title": "GI, Liver & Pancreas Revision",
    "short": "Revision · GI & liver",
    "cover_code": "G0",
    "lead": ("Real NEET has asked GI from its edges more than its centre: feeding, the surgical abdomen, the bladder pressure, one marker each for "
             "pancreatitis and cirrhosis, and rifaximin. The library asks liver and pancreas far more, so both are here as decision rules. "
             f"Each card is one cluster the exam asks, with one plain way to hold the whole set. {ncards} cards in 6 sections, "
             f"and {ncut} single-ask facts on the cut list at the back. The real-exam items are bolded inside the cards and are never cut; "
             "every answer you two lost in the recent mocks is a trap on its card."),
    "sections": [[s['section']['title'], fl(s)] for s in secs],
    "how": [
        "Read the front and the line \"the way to hold it\", say every item aloud (the count is printed), then flip.",
        "A miss, a guess or a slow answer reopens the whole card, not just that item.",
        "The trap box is a mistake you two actually made in a mock, with the paper and the option picked.",
        "Where a DocT key is loose or wrong, the card says so: learn the guideline line, and pick the key's option when it is the best on offer.",
        "The cut list at the back is one line per fact, with its answer: read it once.",
    ],
}
json.dump({'deck': deck, 'sections': secs, 'cut': cut}, open(B + 'deck_all.json', 'w'), ensure_ascii=False)
subprocess.run(['python3', R, B + 'deck_all.json', sys.argv[1]], check=True)
print(ncards, 'cards;', ncut, 'cut lines')
