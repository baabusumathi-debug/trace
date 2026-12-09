import json,glob,re,collections
allq={};src=collections.defaultdict(set)
for f in glob.glob('/mnt/user-data/uploads/Downloads/trace_doct_*.json'):
    d=json.load(open(f)); m=d.get('module') or f
    for k,v in (d.get('questions') or {}).items():
        if not isinstance(v,dict) or 'stem' not in v: continue
        if k not in allq or len(json.dumps(v))>len(json.dumps(allq[k])): allq[k]=v
        src[k].add(m)
by={}
for k,v in allq.items():
    key=re.sub(r'\W+','',v['stem'].lower())[:160]
    b=by.setdefault(key,dict(ids=[],q=v,src=set())); b['ids'].append(k); b['src']|=src[k]
GI=re.compile(r'liver|hepat|cirrho|ascit|varice|variceal|portal|TIPS|encephalopath|ammonia|lactulose|rifaximin|SBP|peritonit|terlipressin|albumin infusion|Child.Pugh|MELD|King.?s College|paracetamol.induced liver|acute.on.chronic|ACLF|bilirubin|jaundice|pancrea|ERCP|lipase|amylase|necrosis|necrosectomy|Ranson|BISAP|Atlanta|gastro|GI bleed|haematemesis|hematemesis|melaena|melena|upper GI|lower GI|endoscop|ulcer|Glasgow.Blatchford|Rockall|Forrest|PPI|pantoprazole|stress ulcer|mesenteric|ischaemic bowel|ischemic bowel|bowel|colitis|megacolon|ulcerative|Crohn|abdominal compartment|intra.abdominal|IAP|bladder pressure|laparotom|obstruction|volvulus|ileus|Ogilvie|oesophag|esophag|Boerhaave|caustic|cholecyst|biliary|cholangitis|enteral|parenteral|nutrition|feeding|NUTRIC|NRS.2002|refeeding|calori|protein intake|glutamine|gastric residual|diarrhoea|diarrhea|appendic|perforat|hepatopulmonary|portopulmonary|platypnoea|platypnea|orthodeoxia|Budd|transplant',re.I)
lib=[];
for b in by.values():
    v=b['q']; t=v['stem']+' '+' '.join(map(str,v.get('options') or []))
    lib.append(dict(id=b['ids'][0],ids=b['ids'],src=sorted(b['src']),gi=bool(GI.search(t)),stem=v['stem'],options=v.get('options'),key=v.get('correct'),cohort=v.get('cohort_pct'),expl=(v.get('explanation') or '')[:1500]))
print(len(allq),len(by),sum(x['gi'] for x in lib))
json.dump(lib,open('lib_all.json','w'),ensure_ascii=False)
json.dump([x for x in lib if x['gi']],open('lib_gi_net.json','w'),ensure_ascii=False)
