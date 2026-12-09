#!/usr/bin/env python3
"""Trial render of selected sections: python3 assemble_part.py out.pdf T5 T12 [--draft]"""
import json, sys, subprocess, re, os
B = os.path.dirname(os.path.abspath(__file__)) + '/'
R = '/home/claude/trace/tools/hy/revision/render.py'
args=[a for a in sys.argv[2:] if not a.startswith('--')]
name = 'draft.json' if '--draft' in sys.argv else 'final.json'
secs = [json.load(open(f'{B}work/{k}/{name}')) for k in args]
for s in secs: s['section']['short'] = s['section'].get('short') or s['section']['title']
def cutline(x): return re.sub(r'^[A-Za-z0-9\-]+\s*:\s*', '', x.strip(), count=1)
cut = [[s['section']['code'], s['section']['short'], [cutline(x) for x in s.get('cut', [])]] for s in secs]
deck = {"title":"Toxicology Revision — TRIAL","short":"Revision · Toxicology","cover_code":"T0",
        "lead":"Trial render for layout checking only.",
        "sections":[[s['section']['title'], s['section'].get('facts_line','')] for s in secs],
        "how":["Trial render."]}
json.dump({'deck':deck,'sections':secs,'cut':cut},open(B+'trial.json','w'),ensure_ascii=False)
subprocess.run(['python3',R,B+'trial.json',sys.argv[1]],check=True)
print('rendered', sum(len(b['cards']) for s in secs for b in s['blocks']),'cards')
