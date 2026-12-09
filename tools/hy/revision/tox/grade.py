import json,sys,os
B=os.path.dirname(os.path.abspath(__file__))+'/'
s=sys.argv[1]; D=f'{B}work/{s}/'
r=json.load(open(D+'replay_raw.json'))['results']; k=json.load(open(D+'replay_keys.json'))
qs={q['id']:q for q in json.load(open(B+'tox_classified.json'))['questions']}
ok=0; miss=[]
for x in r:
    key=(k[x['id']]['key'] or '').strip()[:1].upper(); p=(x.get('picked') or '').strip()[:1].upper()
    if p==key: ok+=1
    else: miss.append((x['id'],p,key,x['status'],k[x['id']]['card'],qs[x['id']]['classification']['concept'],x.get('gap','')))
print(s,f'{ok}/{len(r)}')
for m in miss: print(' ',m)
