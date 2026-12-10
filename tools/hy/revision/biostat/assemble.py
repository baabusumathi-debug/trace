#!/usr/bin/env python3
"""Assemble the Biostats & Epidemiology revision deck: python3 assemble.py out.pdf [--draft]"""
import json, sys, subprocess, re, os
B = os.path.dirname(os.path.abspath(__file__)) + '/'
R = '/home/claude/trace/tools/hy/revision/render.py'
order = ['B1', 'B2', 'B3']
name = 'draft.json' if '--draft' in sys.argv else 'final.json'
secs = [json.load(open(f'{B}work/{k}/{name}')) for k in order]
ncards = sum(len(b['cards']) for s in secs for b in s['blocks'])
def fl(s):
    n = sum(len(b['cards']) for b in s['blocks'])
    return f"{n} card{'' if n==1 else 's'} · " + s['section'].get('facts_line', '')
def cutline(x): return re.sub(r'^[A-Za-z0-9\-]+\s*:\s*', '', x.strip(), count=1)
cut = [[s['section']['code'], s['section']['short'], [cutline(x) for x in s.get('cut', [])]] for s in secs]
ncut = sum(len(c[2]) for c in cut)
deck = {
    "title": "Biostats & Epidemiology Revision",
    "short": "Revision · Biostats & Epi",
    "cover_code": "B0",
    "lead": ("Real NEET asked three questions here in two years, all from epidemiology: the number needed to treat, I squared, and why a randomised trial is best. "
             "The mocks asked far more, and that is where you two lost marks: chi-square, regression, the sampling interval, the p-value and repeated measures. "
             f"This is written for a first read: each section opens with a foundation card, then the rules with worked numbers, then look-alike pairs to check yourself. "
             f"{ncards} cards in 3 sections, and {ncut} single-ask facts on the cut list at the back."),
    "sections": [[s['section']['title'], fl(s)] for s in secs],
    "how": [
        "Read each foundation card slowly first: every later card leans on it.",
        "On a rule card, read the front and the line \"the way to hold it\", say every item aloud, then flip.",
        "Work every calculation yourself before you read the answer: the numbers are the marks here.",
        "The trap box is a question you two actually lost on a mock, or a real NEET item.",
        "The look-alike card is the check: if a pair is slow, go back to its rule card.",
    ],
}
json.dump({'deck': deck, 'sections': secs, 'cut': cut}, open(B + 'deck_all.json', 'w'), ensure_ascii=False)
subprocess.run(['python3', R, B + 'deck_all.json', sys.argv[1]], check=True)
print(ncards, 'cards;', ncut, 'cut lines')
