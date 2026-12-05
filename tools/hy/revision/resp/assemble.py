#!/usr/bin/env python3
"""Assemble the Resp & MV revision deck: python3 assemble.py out.pdf [R1 R2 ...]"""
import json, sys, subprocess, re, os
B = os.path.dirname(os.path.abspath(__file__)) + '/'
order = sys.argv[2:] or ['R1', 'R2', 'R3', 'R4', 'R5', 'R6']
secs = [json.load(open(f'{B}work/{k}/final.json')) for k in order]
allsecs = [json.load(open(f'{B}work/{k}/final.json')) for k in ['R1','R2','R3','R4','R5','R6'] if os.path.exists(f'{B}work/{k}/final.json')]
ncards = sum(len(b['cards']) for s in allsecs for b in s['blocks'])
def fl(s):
    n = sum(len(b['cards']) for b in s['blocks'])
    return f"{n} cards · " + re.sub(r'\s*·\s*\d+ cards\s*$', '', s['section'].get('facts_line', ''))
for s in secs: s['section']['short'] = s['section'].get('short') or s['section']['title']
deck = {
    "title": "Resp & MV Revision",
    "short": "Revision · Resp & MV",
    "cover_code": "R0",
    "lead": ("Respiratory and ventilation is about 1 in 5 questions on 11 December: the real NEET-SS asked 69 in 2024–25. "
             "You already know most of it; what fades is the numbers, the last item of a list, and which rule belongs to which patient. "
             f"Each card is one cluster the exam asks: say the whole set aloud before you flip. {ncards} cards in 6 sections."),
    "sections": [[s['section']['title'], fl(s)] for s in secs],
    "how": [
        "Read the front, say every item aloud (the count is printed), then flip.",
        "A miss, a guess or a slow answer reopens the whole card, not just that item.",
        "The anchor line is the one idea that rebuilds the set; the trap box is a mistake you two actually made.",
        "Cards marked \"+ plus\" are lower yield: skip them when running behind.",
        "The dashed box on each answer is yours for your own hook.",
    ],
}
json.dump({'deck': deck, 'sections': secs}, open(B + 'deck_all.json', 'w'), ensure_ascii=False)
subprocess.run(['python3', B + 'render.py', B + 'deck_all.json', sys.argv[1]], check=True)
print(ncards, 'cards total;', sum(len(b['cards']) for s in secs for b in s['blocks']), 'in this file')
