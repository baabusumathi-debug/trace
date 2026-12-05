import json,re,collections
lib=json.load(open('lib_cand.json')); G=json.load(open('gt_all.json'))
cl={}
for i in range(1,5): cl.update(json.load(open(f'class{i}.json')))
norm=lambda s:re.sub(r'\W+','',s.lower())[:160]
L=[dict(x,**cl[x['id']]) for x in lib if cl.get(x['id'],{}).get('in')]
lk={norm(x['stem']):x for x in L}
GG=[]
for g in G:
    m=lk.get(norm(g['stem']))
    if m: GG.append(dict(g,topic=m['topic'],concept=m['concept'],shape=m['shape'],lib_id=m['id']))
real=json.load(open('real_neet.json'))
print('LIB in',len(L),'GT in',len(GG))
T=['LPV','ARDS','MODE','ASYN','MECH','OXY','WEAN','OBS','ECMO','GAS','CAPNO','PE','PLEU','AIR','MISC']
lt=collections.Counter(x['topic'] for x in L); gt=collections.Counter(x['topic'] for x in GG); rt=collections.Counter(x['topic'] for x in real)
def bucket(r):
    if not r: return None
    if r[0]=='r': return 'right-guessed' if 'g' in r else 'right-known'
    if r[0]=='w': return 'wrong-guessed' if 'g' in r else 'wrong-sure'
    return 'blank'
B=['right-known','right-guessed','wrong-guessed','wrong-sure','blank']
print(f"{'topic':6} real  lib  gt | Naven {' '.join(b[:7] for b in B)} | HT ...")
tot={'naven':collections.Counter(),'ht':collections.Counter()}
for t in T:
    row=f"{t:6} {rt[t]:4} {lt[t]:4} {gt[t]:3} |"
    for who in ['naven','ht']:
        c=collections.Counter(bucket(x.get(who)) for x in GG if x['topic']==t and x.get(who)); tot[who]+=c
        row+=' '+' '.join(f"{c[b]:2}" for b in B)+' |'
    print(row)
for w in tot: print(w,dict(tot[w]),sum(tot[w].values()))
print(collections.Counter(x['shape'] for x in L).most_common())
json.dump(dict(L=L,GG=GG),open('merged.json','w'),ensure_ascii=False)
