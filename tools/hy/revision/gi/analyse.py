import json,re,collections,glob
norm=lambda s: re.sub(r'\W+','',s.lower())[:120]
cand=json.load(open('cand.json')); C={}
for f in sorted(glob.glob('class*.json')): C.update(json.load(open(f)))
gt=json.load(open('gt_all.json')); gtby=collections.defaultdict(list)
for g in gt: gtby[g['norm']].append(g)
real=json.load(open('real_neet.json'))
L=[]
for x in cand:
    c=C.get(x['cid'],{'in':False})
    if not c.get('in'): continue
    x=dict(x,**c); x['gt']=gtby.get(norm(x['stem']),[])
    # library repeat count: distinct DocT ids + papers
    x['asks']=max(len(x['ids']),len(set(x['src'])),1)
    L.append(x)
json.dump(L,open('merged.json','w'),ensure_ascii=False)
T=collections.defaultdict(list)
for x in L: T[x['topic']].append(x)
def opt(x,l):
    if not l: return '?'
    for o in x['options'] or []:
        if o.strip().upper().startswith(l+')') or o.strip().upper().startswith(l+'.'): return o.strip()[3:].strip()[:70]
    i='ABCD'.find(l); return (x['options'][i][:70] if l and 0<=i<len(x['options']) else '?')
rows=[]
for t,xs in T.items():
    rn=[r for r in real if r['topic']==t]
    res={'naven':collections.Counter(),'ht':collections.Counter()}; wrong=[]
    for x in xs:
        for g in x['gt']:
            for w in ('naven','ht'):
                s=g.get(w)
                if s: res[w][s.replace('r?','r')]+=1
                if s in ('w','wg','b'):
                    p=g.get(w+'_pick')
                    wrong.append(f"{w.upper()} {g['paper'][5:]} Q{g['n']} [{s}] picked {p or '-'}: {opt(x,p) if p else '(no pick recorded)'} | key {g['key']}: {opt(x,g['key'])} | {x['concept']}")
    rows.append(dict(t=t,real=len(rn),lib=len(xs),asks=sum(x['asks'] for x in xs),gt=sum(len(x['gt']) for x in xs),res={k:dict(v) for k,v in res.items()},wrong=wrong,
        concepts=collections.Counter(x['concept'] for x in xs).most_common()))
rows.sort(key=lambda r:(-r['real'],-r['asks']))
json.dump(rows,open('topic_summary.json','w'),ensure_ascii=False,indent=1)
for r in rows:
    print(f"\n## {r['t']}  real {r['real']} · library {r['lib']} Qs ({r['asks']} asks) · GT appearances {r['gt']} · Naven {r['res']['naven']} · HT {r['res']['ht']}")
    for w in r['wrong']: print('  -',w)
    print('  concepts:',' ; '.join(f'{k} x{n}' if n>1 else k for k,n in r['concepts']))
