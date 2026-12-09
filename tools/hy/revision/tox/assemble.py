#!/usr/bin/env python3
"""Assemble the Toxicology revision deck: python3 assemble.py out.pdf [--draft]"""
import json, sys, subprocess, re, os
B = os.path.dirname(os.path.abspath(__file__)) + '/'
R = '/home/claude/trace/tools/hy/revision/render.py'
order = ['T1','T2','T3','T4','T5','T6','T7','T8','T9','T10','T11','T12','T13']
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
    "title": "Toxicology Revision",
    "short": "Revision · Toxicology",
    "cover_code": "T0",
    "lead": ("Toxicology is cheap to hold and swings hard: the real 2024 paper asked twenty questions on it and the 2025 paper only three, "
             "so the whole subject is worth one clean pass and no more. Almost every question is a named poison with a named antidote, a dose, or a gap. "
             f"Each card is one cluster the exam asks, with one plain way to hold the whole set. {ncards} cards in 13 sections, "
             f"and {ncut} single-ask facts on the cut list at the back. The twenty-five real-exam items are bolded inside the cards and are never cut."),
    "sections": [[s['section']['title'], fl(s)] for s in secs],
    "how": [
        "Read the front and the line \"the way to hold it\", say every item aloud (the count is printed), then flip.",
        "A miss, a guess or a slow answer reopens the whole card, not just that item.",
        "The trap box is a mistake you two actually made, or the tempting wrong option the cohort fell for.",
        "Doses are bolded because that is what the question turns on: say the number, not \"give the antidote\".",
        "The cut list at the back is one line per fact, with its answer: read it once.",
    ],
}
json.dump({'deck': deck, 'sections': secs, 'cut': cut}, open(B + 'deck_all.json', 'w'), ensure_ascii=False)
subprocess.run(['python3', R, B + 'deck_all.json', sys.argv[1]], check=True)
print(ncards, 'cards;', ncut, 'cut lines')
