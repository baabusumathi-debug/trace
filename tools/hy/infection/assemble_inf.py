#!/usr/bin/env python3
"""Assemble the whole HY Infection deck: python3 assemble_inf.py out.pdf"""
import json, sys, subprocess, re
B = '/home/claude/hyinf/'
order = ['I1', 'I2', 'I3', 'I4', 'I5', 'I6', 'I7']
secs = [json.load(open(f'{B}{k}/final.json')) for k in order]
ncards = sum(len(b['cards']) for s in secs for b in s['blocks'])
nplus = sum(1 for s in secs for b in s['blocks'] for c in b['cards'] if c.get('plus'))

def fl(s):
    n = sum(len(b['cards']) for b in s['blocks'])
    t = re.sub(r'\s*·\s*\d+ cards\s*$', '', s['section'].get('facts_line', ''))
    return f"{n} cards · " + t

deck = {
    "title": "Infection High Yield",
    "short": "HY Infection",
    "cover_code": "I0",
    "lead": ("Infection is about 18 of the 150 questions on 11 December: the real NEET-SS asked 30 in 2024–25, "
             "almost all ICU-side one-liners. You two answered about two-thirds right but knew only a quarter; "
             "the rest were guesses, and the misses were the neighbour option. So this deck builds the structure "
             "first and tests it with those look-alike pairs at the end of each section. "
             f"{ncards} cards in {len(secs)} sections; {ncards - nplus} core, {nplus} marked “+ plus”."),
    "sections": [[s['section']['title'], fl(s)] for s in secs],
    "how": [
        "Sections 1 and 2 are the rules every later card uses: read them first.",
        "Each block opens with a foundation card: read it first; every card after it builds on it.",
        "Look-alike pairs come last in each section: they test the structure, so do them after the rest.",
        "Cards marked \"+ plus\" are lower yield: skip them when running behind.",
        "The dashed box on each answer is yours for your own hook.",
    ],
}
json.dump({'deck': deck, 'sections': secs}, open(B + 'deck_all.json', 'w'), ensure_ascii=False)
subprocess.run(['python3', B + 'render.py', B + 'deck_all.json', sys.argv[1]], check=True)
print(ncards, 'cards,', nplus, 'plus')
