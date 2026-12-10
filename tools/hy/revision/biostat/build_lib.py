import json,glob,re,collections,sys
RAW=sys.argv[1]; OUT=sys.argv[2]
allq={};src=collections.defaultdict(set);res=collections.defaultdict(dict)
for f in glob.glob(RAW+'/*.json'):
    d=json.load(open(f)); m=d.get('module')
    for k,v in (d.get('questions') or {}).items():
        if not isinstance(v,dict) or 'stem' not in v: continue
        if k not in allq or len(json.dumps(v))>len(json.dumps(allq[k])): allq[k]=v
        src[k].add(m)
        if v.get('chosen'):
            ok=v['chosen']==v.get('correct'); g=v.get('guess')
            res[k][m]=('r' if ok else 'w')+('g' if g else '')+':'+v['chosen']
by={}
for k,v in allq.items():
    key=re.sub(r'\W+','',v['stem'].lower())[:160]
    b=by.setdefault(key,dict(ids=[],q=v,src=set(),res={})); b['ids'].append(k); b['src']|=src[k]; b['res'].update(res[k])
BS=re.compile(r'statistic|p.value|p value|confidence interval|standard (deviation|error)|\bmean\b|median|\bmode\b|skew|normal distribution|gaussian|chi.?square|t.test|ANOVA|Mann|Wilcoxon|Kruskal|McNemar|Fisher|regression|correlation|Pearson|Spearman|sampl|power of|type I|type II|alpha error|beta error|null hypothesis|hypothesis|sensitivity|specificity|predictive value|likelihood ratio|ROC|kappa|odds ratio|relative risk|risk ratio|attributable|number needed|NNT|NNH|absolute risk|incidence|prevalence|cohort study|case.control|cross.sectional|randomi[sz]|blinding|bias|confound|intention.to.treat|per.protocol|meta.analys|systematic review|heterogeneity|I2|I-squared|forest plot|funnel|Kaplan|survival analys|hazard ratio|life table|screening|lead.time|length.time|epidemiolog|study design|cross.over|crossover|ecological|variable|qualitative|quantitative|nominal|ordinal|interval scale|ratio scale|histogram|bar (chart|diagram)|central limit|margin of error|validity|reliability|precision|accuracy|Bayes|pre.test|post.test|non.inferior|equivalence trial|phase (I|II|III|IV)|clinical trial phase|evidence|GRADE|level of evidence',re.I)
lib=[]
for b in by.values():
    v=b['q']; t=v['stem']+' '+' '.join(map(str,v.get('options') or []))
    lib.append(dict(id=b['ids'][0],ids=b['ids'],src=sorted(b['src']),bs=bool(BS.search(t)),stem=v['stem'],options=v.get('options'),key=v.get('correct'),cohort=v.get('cohort_pct'),res=b['res'],expl=(v.get('explanation') or '')[:1500]))
print(len(allq),len(by),sum(x['bs'] for x in lib))
json.dump(lib,open(OUT+'/lib_all.json','w'),ensure_ascii=False)
json.dump([x for x in lib if x['bs']],open(OUT+'/lib_bs_net.json','w'),ensure_ascii=False)
