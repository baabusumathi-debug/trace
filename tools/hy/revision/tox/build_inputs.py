import json, os, collections
B=os.path.dirname(os.path.abspath(__file__))
qs=json.load(open(f'{B}/tox_classified.json'))['questions']
misc=json.load(open(f'{B}/misc_map.json'))
real=json.load(open(f'{B}/real_neet.json'))
TOPIC={'TOXI':'T1','ELIM':'T2','ANTI':'T3','PCM':'T4','SAL':'T4','CARD':'T5','TCA':'T5',
       'OP':'T6','GAS':'T7','ALC':'T8','LI':'T9','BITE':'T11'}
mi={}
for k,v in misc.items():
    for i in v: mi[i]=(k[:3] if k.startswith('T13') else k, k)
out=collections.defaultdict(list)
for q in qs:
    t=q['classification']['topic']
    if t=='MISC':
        sec,grp=mi[q['id']]; q=dict(q, misc_group=grp)
    else:
        sec=TOPIC[t]
    out[sec].append(q)
for sec,v in sorted(out.items()):
    d=f'{B}/work/{sec}'; os.makedirs(d,exist_ok=True)
    json.dump(v,open(f'{d}/questions.json','w'),ensure_ascii=False,indent=0)
    json.dump([r for r in real if r['section']==sec],open(f'{d}/real_neet.json','w'),ensure_ascii=False,indent=1)
print(' '.join(f'{k}:{len(v)}' for k,v in sorted(out.items(),key=lambda x:int(x[0][1:]))), '| total', sum(len(v) for v in out.values()))
