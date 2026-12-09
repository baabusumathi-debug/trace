import json,re,collections
m=json.load(open('merged.json')); ren=m['ren']
CL=[
('K1','Finding AKI',[
 ('K1-01','KDIGO stages and the older systems',r'KDIGO|RIFLE|AKIN|stage 3|creatinine rise 0.3|AKI hallmark|AKI risk factors'),
 ('K1-02','Biomarkers and why creatinine misleads',r'biomarker|NGAL|cystatin|IL-6|creatinine unreliable|creatinine as AKI marker|furosemide stress|TIMP'),
 ('K1-03','Prerenal, intrinsic or postrenal',r'FENa|FEUrea|prerenal|urinary indices|muddy|BUN|hydronephrosis|postrenal|Doppler in oliguric|retroperitoneal|isomorphic|obstruct|post-obstructive'),
 ('K1-04','Protecting the kidney: what works and what does not',r'MAP|balanced|crystalloid|fluid responsiveness|echo assessment|PEEP oliguria|Septic AKI|norepinephrine'),
]),
('K2','Causes the exam names',[
 ('K2-01','Rhabdomyolysis',r'rhabdo|myoglobin|electrical injury|heat stroke'),
 ('K2-02','Contrast-associated AKI',r'contrast'),
 ('K2-03','Hepatorenal syndrome and AKI in cirrhosis',r'HRS|hepatorenal|cirrhosis|SBP'),
 ('K2-04','Intra-abdominal hypertension and compartment syndrome',r'abdominal|IAH|IAP|ACS:'),
 ('K2-05','Nephrotoxic drugs and interstitial nephritis',r'AIN|interstitial|aminoglycoside|gentamicin|neomycin|amphotericin|calcineurin|tacrolimus|nephrogenic DI|lithium nephro|rifampicin|ATN|atheroembol|cholesterol embol|vulnerable'),
 ('K2-06','Tumour lysis, toxins, bites and thrombotic microangiopathy',r'TLS|tumour lysis|uric|rasburicase|ethylene glycol|oxalate|snake|viper|TMA|TTP|HUS|thrombotic micro|scleroderma|IgA|APOL1|malaria'),
]),
('K3','Deciding on dialysis',[
 ('K3-01','When dialysis is needed now',r'hyperkalaemia|RRT indication|uraem|uremi|not urgent|clear-cut'),
 ('K3-02','Early or late: the timing trials, and when to stop',r'AKIKI|ELAIN|IDEAL|STARRT|timing|stop RRT|wean'),
 ('K3-03','IHD, CRRT, SLED or PD',r'IHD|CRRT preferred|CRRT vs|CRRT:|less haemodynamic|PIRRT|SLED|PD:|disequilibrium|efficient|SCUF for|ultrapure'),
]),
('K4','Running CRRT',[
 ('K4-01','How CRRT clears: diffusion, convection, the four modes',r'convection|diffusi|CVVH|SCUF|CytoSorb|middle molecule|adsorb'),
 ('K4-02','The prescription: dose, dilution, access',r'dose|effluent|predilution|filtration fraction|catheter|subclavian'),
 ('K4-03','Anticoagulating the circuit: citrate and heparin',r'citrate|HIT|heparin|argatroban'),
 ('K4-04','Alarms, clotting and complications on CRRT',r'pressure|clot|anaemia|blood loss|hypophosph|monitor|ammonia'),
]),
('K5','Drugs and the kidney',[
 ('K5-01','Dosing rules in AKI and on RRT',r'loading dose|Vd|augmented|extended infusion|dialysable drug|CRRT: therapeutic|Vancomycin on CRRT|most common reason|dosing in CKD|beta-lactam'),
 ('K5-02','ICU drugs to adjust or avoid in renal failure',r'morphine|fentanyl|remifentanil|cisatracurium|levetiracetam|LMWH|enoxaparin|metformin contra|nitroprusside|tirofiban|cefazolin|linezolid|voriconazole|phenytoin|gentamicin in CKD|digoxin Fab|artesunate'),
 ('K5-03','Poisons the dialyser removes, and those it cannot',r'haemodialysis|hemodialysis|dialysis ineffective|Lithium|salicylate|propylene|iron|atenolol|ethylene glycol: haemo|fomepizole'),
]),
('K6','The kidney patient in the ICU (+ plus)',[
 ('K6-01','Uraemic bleeding, dialysis access and the transplant kidney',r'transplant|graft|allograft|rejection|desmopressin|platelet|fistula|dialysis dementia|aluminium|kidney-pancreas|catheter infection|antibiotic lock'),
 ('K6-02','Urinary tract problems in the ICU',r'pyelonephritis|candiduria|fungal ball|CAUTI|urinary catheter|medulla'),
]),
]
def assign(x):
    s=x['concept']
    order=[c for _,_,cs in CL for c in cs]
    # topic-guided
    pref={'DEF':['K1-01','K1-02'],'DIAG':['K1-03'],'PREV':['K1-04'],'IND':['K3-01'],'TIME':['K3-02'],'MOD':['K3-03'],'CRRT':['K4-01','K4-02','K4-04'],'ANTI':['K4-03'],'TROUB':['K4-04'],'DRUG':['K5-03','K5-02','K5-01'],'MISC':['K6-01','K6-02'],'CAUSE':['K2-01','K2-02','K2-03','K2-04','K2-05','K2-06','K1-03','K1-04']}[x['topic']]
    cmap={c[0]:c for c in order}
    for cid in pref:
        if re.search(cmap[cid][2],s,re.I): return cid
    for c in order:
        if re.search(c[2],s,re.I): return c[0]
    return pref[0]
cm=collections.defaultdict(list)
for x in ren: x['cluster']=assign(x); cm[x['cluster']].append(x['id'])
REAL={'K1-01':['2024-M5-Q8'],'K1-03':['2025-M5-Q11'],'K3-03':['2024-M5-Q9','2025-M5-Q12'],'K2-04':['2025-M5-Q13'],'K5-02':['2024-M4-Q3'],'K4-03':['2025-M5-Q10 (citrate, bridge)'],'K3-01':['2025-M3-Q12 (hyperK, bridge)']}
for sc,st,cs in CL:
    print(sc,st)
    for cid,t,_ in cs:
        xs=[x for x in ren if x['cluster']==cid]
        gtn=sum(len(x['gt']) for x in xs); lost=sum(1 for x in xs for g in x['gt'] for w in ('naven','ht') if g.get(w) in ('w','wg','rg','b'))
        print(f"  {cid} {t}: {len(xs)} lib, {gtn} GT, {lost} lost/guessed, real {REAL.get(cid,[])}")
        for x in xs[:40]: print('      ',x['concept'])
json.dump(dict(CL=[[a,b,[[c,d] for c,d,_ in cs]] for a,b,cs in CL],map={k:v for k,v in cm.items()},real=REAL),open('cluster_map.json','w'),indent=0)
json.dump(ren,open('ren.json','w'),ensure_ascii=False)
