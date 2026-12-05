import json,glob,re,collections,ast
# ---- library (dedupe, prefer copies with a key)
allq={};src=collections.defaultdict(set)
for f in sorted(glob.glob('/mnt/user-data/uploads/Downloads/trace_doct_*.json')):
    d=json.load(open(f)); m=d.get('module') or f.split('trace_doct_')[1].split('_2026')[0]
    for k,v in d['questions'].items():
        if not v.get('stem'): continue
        if k in allq and allq[k].get('correct') and not v.get('correct'): src[k].add(m); continue
        allq[k]=v; src[k].add(m)
by={}
for k,v in allq.items():
    key=re.sub(r'\W+','',v['stem'].lower())[:160]
    if key in by:
        b=by[key]; b['ids'].append(k); b['src']|=src[k]
        if not b['q'].get('correct') and v.get('correct'): b['q']=v
    else: by[key]=dict(ids=[k],q=v,src=set(src[k]))
RX=r"ventilat|\bard?s\b|ards|berlin|peep|plateau|pplat|driving pressure|tidal volume|compliance|resistance|auto-?peep|intrinsic peep|scalar|waveform|flow.time|pressure.time|asynchron|dyssynchron|trigger|cycling|wean|extubat|\bsbt\b|spontaneous breathing trial|rsbi|rapid shallow|tracheost|reintubat|niv\b|non-?invasive|bipap|cpap|high.flow|hfnc|hfno|nasal cannula|oxygen|venturi|non-?rebreath|fio2|spo2|pao2|hypox|hypercap|paco2|copd|asthma|bronch|emphysema|ecmo|extracorporeal|oxygenator|cannula|prone|recruit|neuromuscular block|cisatracurium|apr?v|hfov|oscillat|a-?a gradient|alveolar.arterial|shunt|dead space|v/?q|west zone|hypoxic pulmonary|capnog|etco2|end.tidal|pulmonary embol|\bpe\b|wells|d-dimer|thrombolys|mcconnell|pleura|effusion|light'?s|pneumothorax|chest tube|thoracent|lung (ultra|us)|b-lines|a-lines|lung sliding|barcode|intubat|airway|laryngos|rsi\b|rapid sequence|cricothyr|front.of.neck|supraglottic|lma\b|bougie|mallampati|macocha|preoxygen|apnoeic|apneic|surfactant|laplace|spirometr|fev1|pulmonary hypertension|haemoptysis|hemoptysis|ild\b|interstitial lung|pulmonary fibrosis|respiratory failure|respiratory acidosis|hape|altitude|drowning|aspiration|atelectasis|humidif|hme\b|nebuli|aerosol|inhaler|mpaw|mean airway|pv loop|pressure.volume|volume control|pressure control|prvc|psv|pressure support|simv|nava|pav\b|elastance|time constant|diaphragm|p0\.1|nif\b|cuff"
def isresp(t): return bool(re.search(RX,t.lower()))
lib=[]
for b in by.values():
    v=b['q']; t=v['stem']+' '+' '.join(v.get('options') or [])
    if isresp(t): lib.append(dict(id=b['ids'][0],ids=b['ids'],src=sorted(b['src']),stem=v['stem'],options=v.get('options'),key=v.get('correct'),cohort=v.get('cohort_pct'),expl=v.get('explanation','')))
print('unique',len(by),'resp-candidates',len(lib),'nokey',sum(1 for x in lib if not x['key']))
json.dump(lib,open('lib_cand.json','w'),ensure_ascii=False)
# ---- GT papers with results
G=[];C='/home/claude/trace/tools/gt/captures/'
st=lambda s,g:{'right':'r','wrong':'w','blank':'b'}.get(s,'?')+('g' if g else '')
for x in json.load(open(C+'GT_2026-12-01_Naven.json'))['rows']:
    G.append(dict(paper='DocT Group GT 1 Dec',n=x['n'],stem=x['stem'],options=x['options'],key=x['key'],cohort=x.get('cohort'),naven=st(x['status'],x.get('guess')),naven_pick=x.get('pick'),ht=None,expl=x.get('explanation','')))
for x in json.load(open(C+'GT9_HT.json'))['rows']:
    G.append(dict(paper='DocT GT9',n=x['n'],stem=x['stem'],options=x['options'],key=x['key'],cohort=x.get('cohort'),naven=None,ht=st(x['status'],x.get('guess')),ht_pick=x.get('pick'),sys=x.get('sys'),expl=x.get('explanation','')))
for p in ['GT7','GT8']:
    d=json.load(open(f'/home/claude/trace/data/gt/{p}.json')); pp=d['people']
    for x in d['q']:
        n=x['n']; r={}; pk={}
        for k,v in pp.items():
            gs=v.get('guess') or []
            if isinstance(gs,str): gs=ast.literal_eval(gs)
            r[k]=v['res'][n-1]+('g' if n in gs else '')
            p_=v.get('picks')
            if isinstance(p_,str):
                try: p_=ast.literal_eval(p_)
                except Exception: pass
            if isinstance(p_,dict): pk[k]=p_.get(str(n)) or p_.get(n)
            elif isinstance(p_,(list,str)) and len(p_)>=n: pk[k]=p_[n-1]
        G.append(dict(paper=f'DocT {p}',n=n,stem=x['stem'],options=x['options'],key=x['key'],cohort=x.get('cohort'),naven=r.get('Trace'),ht=r.get('HT'),naven_pick=pk.get('Trace'),ht_pick=pk.get('HT'),sys=x.get('sys'),expl=x.get('doct','')))
for x in G: x['id']=f"{x['paper']}#{x['n']}"
gc=[x for x in G if isresp(x['stem']+' '+' '.join(x['options'] or [])) or (x.get('sys') or '').lower().startswith(('resp','pulm','vent','airway'))]
print('GT all',len(G),'resp-cand',len(gc), collections.Counter(x.get('sys') for x in G if x.get('sys')).most_common(30))
print('picks sample',[ (x['id'],x.get('naven_pick'),x.get('ht_pick')) for x in G[300:303]])
json.dump(G,open('gt_all.json','w'),ensure_ascii=False); json.dump(gc,open('gt_cand.json','w'),ensure_ascii=False)
