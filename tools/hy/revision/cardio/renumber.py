import json
ren={}
for s in ['C1','C2','C3','C4','C5','C6']:
    p=f'work/{s}/final.json';d=json.load(open(p));k=0
    for b in d['blocks']:
        for c in b['cards']:
            k+=1;new=f'{s}-{k:02d}';ren[c['id']]=new;c['id']=new
    d['coverage']={q:ren.get(v,v) for q,v in d['coverage'].items()}
    d['real_coverage']={q:ren.get(v,v) for q,v in d.get('real_coverage',{}).items()}
    json.dump(d,open(f'work/{s}/final_print.json','w'),ensure_ascii=False,indent=1)
json.dump(ren,open('id_renumber.json','w'),indent=1)
print(ren)
