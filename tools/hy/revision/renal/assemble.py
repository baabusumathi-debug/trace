#!/usr/bin/env python3
"""Assemble the Renal + CRRT revision deck: python3 assemble.py out.pdf"""
import json, sys, subprocess, re, os
B = os.path.dirname(os.path.abspath(__file__)) + '/'
R = '/home/claude/trace/tools/hy/revision/render.py'
order = ['K1', 'K2', 'K3', 'K4', 'K5', 'K6']
secs = [json.load(open(f'{B}work/{k}/final.json')) for k in order]
ncards = sum(len(b['cards']) for s in secs for b in s['blocks'])
def fl(s):
    n = sum(len(b['cards']) for b in s['blocks'])
    return f"{n} cards · " + re.sub(r'\s*·\s*\d+ cards\s*$', '', s['section'].get('facts_line', ''))
for s in secs: s['section']['short'] = s['section'].get('short') or s['section']['title']
def cutline(x):
    x = re.sub(r'^[A-Za-z0-9\-]+\s*:\s*', '', x.strip(), count=1)
    return x
cut = [[s['section']['code'], s['section']['short'], [cutline(x) for x in s.get('cut', [])]] for s in secs]
ncut = sum(len(c[2]) for c in cut)
deck = {
    "title": "Renal and CRRT Revision",
    "short": "Revision · Renal & CRRT",
    "cover_code": "K0",
    "lead": ("Renal questions are where both of you guessed most on the mock papers: KDIGO numbers, which AKI cause has a low FENa, and which dialysis fits which patient. "
             f"Each card is one cluster the exam asks, with one plain way to hold the whole set. {ncards} cards in 6 sections, and {ncut} single-ask facts on the cut list at the back. "
             "Acid-base and electrolytes are a separate deck; only the bridge points (dialysis triggers, citrate, phosphate on CRRT) are here."),
    "sections": [[s['section']['title'], fl(s)] for s in secs],
    "how": [
        "Read the front and the line \"the way to hold it\", say every item aloud (the count is printed), then flip.",
        "A miss, a guess or a slow answer reopens the whole card, not just that item.",
        "The trap box is a mistake you two actually made, or the tempting wrong option the cohort fell for.",
        "Cards marked \"+ plus\" are lower yield: skip them when running behind.",
        "The cut list at the back is one line per fact, with its answer: read it once.",
    ],
}
json.dump({'deck': deck, 'sections': secs, 'cut': cut}, open(B + 'deck_all.json', 'w'), ensure_ascii=False)
subprocess.run(['python3', R, B + 'deck_all.json', sys.argv[1]], check=True)
print(ncards, 'cards;', ncut, 'cut lines')
