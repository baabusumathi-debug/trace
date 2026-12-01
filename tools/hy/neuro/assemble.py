#!/usr/bin/env python3
"""Assemble the whole HY Neuro deck: python3 assemble.py out.pdf"""
import json, sys, subprocess
B = '/home/claude/hyneuro/'
files = {'N1': 'final_nmd_trim.json', 'N2': 'N2/final.json', 'N3': 'N3/final.json', 'N4': 'N4/final.json',
         'N5': 'N5/final.json', 'N6': 'N6/final.json', 'N7': 'N7/final.json', 'N8': 'N8/final.json'}
order = sys.argv[2].split(',') if len(sys.argv) > 2 else list(files)
secs = [json.load(open(B + files[k])) for k in order]
base = json.load(open(B + 'deck_final.json'))['deck']
ncards = sum(len(b['cards']) for s in secs for b in s['blocks'])
nplus = sum(1 for s in secs for b in s['blocks'] for c in b['cards'] if c.get('plus'))
deck = dict(base)
deck['short'] = 'HY Neuro'
import re
def fl(s):
    n = sum(len(b['cards']) for b in s['blocks'])
    t = re.sub(r'\s*·\s*\d+ cards\s*$', '', s['section'].get('facts_line', ''))
    return f"{n} cards · " + t
deck['sections'] = [[s['section']['title'], fl(s)] for s in secs]
deck['lead'] = (base['lead'] + f" {ncards} cards in {len(secs)} sections; {ncards - nplus} core, {nplus} marked “+ plus”.")
json.dump({'deck': deck, 'sections': secs}, open(B + 'deck_all.json', 'w'), ensure_ascii=False)
subprocess.run(['python3', B + 'render.py', B + 'deck_all.json', sys.argv[1]], check=True)
print(ncards, 'cards,', nplus, 'plus')
