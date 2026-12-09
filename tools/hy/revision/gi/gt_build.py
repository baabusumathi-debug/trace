import json,re
R='/home/claude/trace/'
norm=lambda s: re.sub(r'\W+','',s.lower())[:120]
out=[]
def st(s,g): return {'right':'rg' if g else 'r','wrong':'wg' if g else 'w','blank':'b'}.get(s)
for p in ('GT7','GT8'):
    d=json.load(open(R+f'data/gt/{p}.json'))
    for q in d['q']:
        n=q['n']; row=dict(paper='DocT '+p,n=n,stem=q['stem'],options=q['options'],key=q['key'],expl=q.get('doct',''))
        for who,k in (('Trace','naven'),('HT','ht')):
            pp=d['people'].get(who)
            if not pp: continue
            c=pp['res'][n-1]; g=n in pp['guess']
            row[k]={'r':'rg' if g else 'r','w':'wg' if g else 'w','b':'b'}[c]
            row[k+'_pick']=pp['picks'].get(str(n))
        out.append(row)
for r in json.load(open(R+'tools/gt/captures/GT9_HT.json'))['rows']:
    out.append(dict(paper='DocT GT9',n=r['n'],stem=r['stem'],options=r['options'],key=r['key'],expl=r['explanation'],ht=st(r['status'],r.get('guess')),ht_pick=None,cohort=r.get('cohort')))
m={ (x['paper'],x['n']):x for x in json.load(open(R+'tools/gt/mock_6dec/merged.json'))}
n1={r['n']:r for r in json.load(open(R+'tools/gt/captures/GT_2026-12-01_Naven.json'))['rows']}
for (p,n),x in m.items():
    row=dict(paper='DocT '+('All India Mock 2 (2026)' if p=='AIM2' else 'All India Mock 3 (2026)'),n=n,stem=x['stem'],options=x['options'],key=x['key'],expl=x['expl'],cohort=x.get('cohort'),sys6=x.get('sys'),concept6=x.get('concept'))
    if p=='AIM2': row['naven']=x['naven']; row['naven_pick']=x['naven_pick']; row['naven_when']='6 Dec'
    else:
        row['ht']=x['ht']; row['ht_pick']=x['ht_pick']; row['ht_when']='6 Dec'
        r=n1.get(n)
        if r: row['naven']=st(r['status'],r.get('guess')); row['naven_pick']=r.get('pick'); row['naven_when']='1 Dec'
    out.append(row)
for x in out: x['norm']=norm(x['stem'])
json.dump(out,open('gt_all.json','w'),ensure_ascii=False)
import collections; print(len(out), collections.Counter((x['paper'],x.get('naven'),x.get('ht')) for x in out).most_common(8))
