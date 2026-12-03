import json,glob,collections,re,sys
sys.path.insert(0,'.'); from tagger import tag,NAMES,EXCL
allq={}; src=collections.defaultdict(set)
for f in glob.glob('/mnt/user-data/uploads/Downloads/trace_doct_*.json'):
    d=json.load(open(f)); m=d.get('module') or f.split('trace_doct_')[1].split('_2026')[0]
    for k,v in d['questions'].items():
        allq[k]=v; src[k].add(m)
bystem={}
for k,v in allq.items():
    key=re.sub(r'\W+','',v['stem'].lower())[:160]
    if key in bystem: bystem[key]['ids'].append(k); bystem[key]['src']|=src[k]
    else: bystem[key]=dict(ids=[k],q=v,src=set(src[k]))
lib=[]
for key,b in bystem.items():
    v=b['q']; txt=v['stem']+' '+' '.join(v.get('options') or [])
    t=tag(txt)
    if not t: continue
    sepsisish=bool(re.search(EXCL,v['stem'].lower())) and set(t)<= {'ABX','MDR'}
    lib.append(dict(id=b['ids'][0],ids=b['ids'],src=sorted(b['src']),tags=t,sepsis=sepsisish,stem=v['stem'],options=v.get('options'),key=v.get('correct'),cohort=v.get('cohort_pct'),expl=v.get('explanation','')))
print('unique',len(bystem),'tagged',len(lib), 'sepsis-flag',sum(x['sepsis'] for x in lib))
c=collections.Counter(x['tags'][0] for x in lib if not x['sepsis']); print(c)
c2=collections.Counter(t for x in lib if not x['sepsis'] for t in x['tags']); print(c2)
json.dump(lib,open('lib_tagged.json','w'),ensure_ascii=False)
