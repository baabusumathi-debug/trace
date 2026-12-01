import json,collections,re
T={'A':'TBI, ICP & neuromonitoring','B':'Subarachnoid haemorrhage','C':'Intracerebral haemorrhage','D':'Ischaemic stroke & stroke syndromes','E':'Seizures & status epilepticus','F':'Neuromuscular (MG, GBS, CIP/CIM, botulism)','G':'Coma, brain death & post-arrest prognosis','H':'Sedation, analgesia & delirium (PADIS)','I':'Encephalopathies & mimics (Wernicke, PRES, hydrocephalus, drug/toxic)','J':'Spinal cord injury','K':'Bedside neurology signs (Bell, Gerstmann, Griesinger)','L':'CNS infection (meningitis, encephalitis, tetanus)'}
# papers: list of (paper, n, topic, Naven, HT) ; results r/w/b (+g guess) or None
P=[]
mock=json.load(open('/home/claude/gtnew/GT_2026-12-01_Naven.json'))['rows']; M={x['n']:x for x in mock}
mt={3:'A',5:'J',12:'A',44:'A',45:'I',46:'I',51:'I',55:'G',58:'G',60:'C',61:'C',62:'C',68:'E',71:'B',74:'B',77:'B',80:'E',84:'E',87:'F',90:'F',93:'F',97:'F',103:'D',104:'F',105:'F',106:'F',107:'F',108:'F',109:'F',110:'F',73:'L',86:'L',111:'L',112:'L',94:'L',50:'I',21:'I',18:'I'}
st=lambda x:{'right':'r','wrong':'w','blank':'b'}[x['status']]+('g' if x.get('guess') else '')
for n,t in mt.items(): P.append(('DocT Group GT 1 Dec',n,t,st(M[n]),None,M[n]['stem'],M[n]['cohort']))
g9=json.load(open('/home/claude/gtnew/GT9_HT.json'))['rows']; G={x['n']:x for x in g9}
gt9={2:'C',5:'B',11:'J',17:'D',19:'F',26:'I',32:'E',40:'B',41:'A',78:'E',122:'F',123:'I',140:'L',10:'I'}
for n,t in gt9.items(): P.append(('DocT GT9',n,t,None,st(G[n]),G[n]['stem'],G[n]['cohort']))
for g,tags in [('GT7',{112:'A',113:'I',114:'I',115:'F',117:'E',118:'E',119:'E',120:'D',140:'A'}),('GT8',{4:'A',102:'D',103:'A',104:'G',105:'G',106:'I',107:'D',110:'A',111:'B',121:'I'})]:
    d=json.load(open(f'/home/claude/trace/data/gt/{g}.json')); Q={x['n']:x for x in d['q']}; pp=d['people']
    # also find CNS infection qs
    for x in d['q']:
        s=x['stem'].lower()
        if x['n'] not in tags and re.search(r'mening|encephalit|tetanus|brain abscess|cryptococc',s): tags[x['n']]='L'
    for n,t in tags.items():
        r={k:v['res'][n-1]+('g' if n in (v.get('guess') or []) else '') for k,v in pp.items()}
        P.append((f'DocT {g}',n,t,r['Trace'],r['HT'],Q[n]['stem'],Q[n].get('cohort')))
real=[('NEET 2024','GCS M3','G'),('NEET 2024','Griesinger sign','K'),('NEET 2024','SDH vs EDH vessels','A'),('NEET 2024','Non-invasive ICP (CVP distractor)','A'),('NEET 2024','Best sedation scale (RASS)','H'),('NEET 2024','Midazolam anterograde amnesia','H'),('NEET 2024','Brown-Sequard syndrome','J'),('NEET 2024',"Bell's palsy",'K'),('NEET 2024','ACA syndrome','D'),
('NEET 2025','TBI ICP 25: next step (tiers)','A'),('NEET 2025','Hypothermia in TBI trials','A'),('NEET 2025','CPP = MAP - ICP','A'),('NEET 2025','Mesial temporal sclerosis','E'),('NEET 2025','Levetiracetam vs phenytoin','E'),('NEET 2025','Critical illness myopathy','F'),('NEET 2025','Decrement on RNS: MG vs LEMS','F'),('NEET 2025','Gerstmann syndrome','K'),('NEET 2025','Dexmedetomidine per PADIS','H'),('NEET 2025','Thiamine in alcoholics','I'),('NEET 2025','Propofol infusion syndrome','H'),('NEET 2025','Tramadol vs morphine (immunity)','H')]
json.dump(dict(T=T,P=P,real=real),open('tags.json','w'),ensure_ascii=False)
