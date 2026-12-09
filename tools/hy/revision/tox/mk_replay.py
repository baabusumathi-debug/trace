import json,sys
s=sys.argv[1]; D=f'work/{s}/'
f=json.load(open(D+'final.json')); qs={q['id']:q for q in json.load(open(D+'questions.json'))}
cov=f['coverage']
ids=[k for k,v in cov.items() if k in qs and not str(v).startswith(('cut','out'))]
json.dump([dict(id=i,stem=qs[i]['stem'],options=qs[i]['options']) for i in ids],open(D+'replay_q.json','w'),ensure_ascii=False,indent=0)
json.dump({i:dict(key=qs[i]['key'],card=cov[i]) for i in ids},open(D+'replay_keys.json','w'),ensure_ascii=False)
print(s,len(ids),'of',len(qs))
