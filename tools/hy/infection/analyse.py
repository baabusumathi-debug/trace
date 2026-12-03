import json,collections,re
NAMES={'ABX':'Antimicrobial pharmacology','MDR':'Resistance (MDR)','CAP':'CAP & viral pneumonia','VAP':'HAP/VAP','LINE':'Line/device infections','SITE':'Site infections (IE, abdomen, skin, urine)','CDI':'C. difficile','FUN':'Fungal','IMM':'Immunocompromised host','TROP':'Tropical fevers','VIR':'TB, hepatitis, other','IPC':'Infection prevention','CNS':'CNS (neuro deck)'}
lib=json.load(open('lib_tagged.json')); cl=json.load(open('class_lib.json'))
G=json.load(open('gt_all.json')); cg=json.load(open('class_gt.json'))
real=json.load(open('real_neet.json'))
L=[dict(x,**cl[x['id']]) for x in lib if cl.get(x['id'],{}).get('inf')]
GG=[dict(x,**cg[x['id']]) for x in G if cg.get(x['id'],{}).get('inf')]
out={}
# library by topic
lt=collections.Counter(x['topic'] for x in L)
gt=collections.Counter(x['topic'] for x in GG)
rt=collections.Counter(t for _,_,t in real)
def res(xs,who):
    c=collections.Counter()
    for x in xs:
        r=x.get(who)
        if not r: continue
        c['n']+=1
        if r[0]=='r': c['right']+=1; c['right_guess']+= 'g' in r
        elif r[0]=='w': c['wrong']+=1; c['wrong_guess']+= 'g' in r
        else: c['blank']+=1
    return c
print('LIB inf',len(L),'GT inf',len(GG))
print(f"{'topic':10} real lib  gt | Naven n r w b rg | HT n r w b rg | lib cohort%")
for t in NAMES:
    xs=[x for x in GG if x['topic']==t]; a=res(xs,'naven'); b=res(xs,'ht')
    co=[x['cohort'] for x in L if x['topic']==t and x.get('cohort')]
    print(f"{t:10} {rt[t]:4} {lt[t]:4} {gt[t]:3} | {a['n']:2} {a['right']:2} {a['wrong']:2} {a['blank']:2} {a['right_guess']:2} | {b['n']:2} {b['right']:2} {b['wrong']:2} {b['blank']:2} {b['right_guess']:2} | {sum(co)/len(co) if co else 0:.0f}")
X=[x for x in GG if x['topic']!='CNS']
for who in ['naven','ht']:
    a=res(X,who); print(who,dict(a))
# per paper
for p in sorted(set(x['paper'] for x in G)):
    xs=[x for x in X if x['paper']==p]; print(p,len(xs),'naven',dict(res(xs,'naven')),'ht',dict(res(xs,'ht')))
json.dump(dict(L=L,GG=GG),open('merged.json','w'),ensure_ascii=False)
