import json,sys,re
sys.path.insert(0,'.'); from tagger import tag
G=[]
m=json.load(open('/home/claude/gtnew/GT_2026-12-01_Naven.json'))['rows']
st=lambda s,g:{'right':'r','wrong':'w','blank':'b'}.get(s,'?')+('g' if g else '')
for x in m: G.append(dict(paper='DocT Group GT 1 Dec',n=x['n'],stem=x['stem'],options=x['options'],key=x['key'],cohort=x.get('cohort'),naven=st(x['status'],x.get('guess')),ht=None,expl=x.get('explanation','')))
g=json.load(open('/home/claude/gtnew/GT9_HT.json'))['rows']
for x in g: G.append(dict(paper='DocT GT9',n=x['n'],stem=x['stem'],options=x['options'],key=x['key'],cohort=x.get('cohort'),naven=None,ht=st(x['status'],x.get('guess')),sys=x.get('sys'),expl=x.get('explanation','')))
for p in ['GT7','GT8']:
    d=json.load(open(f'/home/claude/trace/data/gt/{p}.json')); pp=d['people']
    for x in d['q']:
        n=x['n']; r={}
        for k,v in pp.items():
            gs=v.get('guess') or []
            if isinstance(gs,str): gs=json.loads(gs)
            r[k]=v['res'][n-1]+('g' if n in gs else '')
        G.append(dict(paper=f'DocT {p}',n=n,stem=x['stem'],options=x['options'],key=x['key'],cohort=x.get('cohort'),naven=r.get('Trace'),ht=r.get('HT'),expl=x.get('doct','')))
for x in G:
    x['id']=f"{x['paper']}#{x['n']}"; x['tags']=tag(x['stem']+' '+' '.join(x['options'] or []))
json.dump(G,open('gt_all.json','w'),ensure_ascii=False)
cand=[x for x in G if x['tags'] or x.get('sys')=='Infections' or x.get('sys')=='Infection']
print(len(G),'candidates',len(cand))
import collections; print(collections.Counter(x.get('sys') for x in G if x.get('sys')))
