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
REN=re.compile(r'renal|kidney|nephr|\bAKI\b|KDIGO|creatinin|oliguri|anuri|urine output|dialys|haemofiltr|hemofiltr|CRRT|CVVH|SLED|\bIHD\b|ultrafiltr|citrate|effluent|rhabdo|myoglobin|hepatorenal|contrast.(induced|associated)|uraemi|uremi|\bBUN\b|FE ?Na|fractional excretion|RIFLE|AKIN|nephrotox|cystatin|NGAL|furosemide stress|ELAIN|AKIKI|STARRT|IDEAL|acute tubular|\bATN\b|glomerul|disequilibrium|vancomycin level|dose adjust|renal dos|creatinine clearance|CrCl|eGFR|abdominal compartment|intra.abdominal pressure',re.I)
AB=re.compile(r'potassium|kalaem|kalem|sodium|natraem|natrem|calcium|calcaem|calcem|magnesium|phosph|chloride|bicarbonate|anion gap|acidosis|alkalosis|acid.base|\bABG\b|osmol|ketoacid|Winter|delta ratio|base excess|Stewart|strong ion|PaCO2|HCO3|SIADH|diabetes insipidus|tumou?r lysis|RTA|renal tubular',re.I)
lib=[]
for b in by.values():
    v=b['q']; t=v['stem']+' '+' '.join(map(str,v.get('options') or []))
    r=bool(REN.search(t)); a=bool(AB.search(t))
    if r or a: lib.append(dict(id=b['ids'][0],ids=b['ids'],src=sorted(b['src']),ren=r,ab=a,stem=v['stem'],options=v.get('options'),key=v.get('correct'),cohort=v.get('cohort_pct'),expl=(v.get('explanation') or '')[:2000]))
print(len(allq),len(by),len(lib),sum(x['ren'] for x in lib),sum(x['ab'] and not x['ren'] for x in lib))
json.dump(lib,open('lib.json','w'),ensure_ascii=False)
