import json,os,collections
B=os.path.dirname(os.path.abspath(__file__))
M=json.load(open(f'{B}/merged.json')); real=json.load(open(f'{B}/real_neet.json'))
SEC={'ALF':'G1','LTX':'G1','CLD':'G2','HE':'G2','HRS':'G3','SBP':'G3','VAR':'G3','HPS':'G3','PANC':'G4','ERCP':'G4','NUT':'G5','UGIB':'G6','SUP':'G6','LGIB':'G6','ACS':'G6','SURG':'G6','COL':'G6','MES':'G6'}
SN={'naven':'Naven','ht':'HT'}
ST={'r':'right, sure','r?':'right (guess not recorded)','rg':'right but guessed','w':'wrong, sure','wg':'wrong, guessed','b':'blank'}
out=collections.defaultdict(list); loss=collections.defaultdict(list)
for x in M:
    res=[]
    for g in x['gt']:
        for w in ('naven','ht'):
            s=g.get(w)
            if not s: continue
            r=dict(who=SN[w],paper=g['paper'],q=g['n'],r=s,picked=g.get(w+'_pick'),when=g.get(w+'_when'))
            res.append(r)
            if s in ('w','wg','b','rg'):
                loss[SEC[x['topic']]].append(f"- {x['id']} · {g['paper']} Q{g['n']} · {SN[w]} {ST[s]}{' · picked '+r['picked'] if r['picked'] else ''} · key {g['key']} · {x['concept']}")
    key=x['key'] or (x['gt'][0]['key'] if x['gt'] else None)
    out[SEC[x['topic']]].append(dict(id=x['id'],ids=x['ids'],source=x['src'],stem=x['stem'],options=x['options'],key=key,cohort_pct=x.get('cohort'),
        classification=dict(topic=x['topic'],concept=x['concept'],shape=x.get('shape')),explanation=x['expl'][:1200],results=res))
for s,v in sorted(out.items()):
    d=f'{B}/work/{s}'; os.makedirs(d,exist_ok=True)
    json.dump(v,open(f'{d}/questions.json','w'),ensure_ascii=False,indent=0)
    json.dump([r for r in real if SEC[r['topic']]==s],open(f'{d}/real_neet.json','w'),ensure_ascii=False,indent=1)
    open(f'{d}/losses.md','w').write(f'# Recorded losses and guesses in this section ({len(loss[s])})\n'+'\n'.join(loss[s])+'\n')
    print(s,len(v),'questions',len([r for r in real if SEC[r['topic']]==s]),'real',len(loss[s]),'losses')
