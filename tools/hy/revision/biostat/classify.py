import json
sel={x['id']:x for x in json.load(open('/home/claude/bs_work/sel.json'))}
C={
'DATA':['DT1346873','DT1346904','TS460954','DT1347367','DT1346897','LB603603','TS460950','TS454480','DT1347380','DT1347369','M:GT0-145'],
'SAMP':['DT1346888','DT1346890','DT1346908','DT1347385','DT1347398','M:GT1-58'],
'HYP':['DT1346874','DT1346891','DT1346900','DT1346906','DT1346911','DT1346876','DT1346895','DT1346903','DT1347375','DT1347386','DT1347372','DT1347392','DT1347395','DT1347396','TS426684','LB603605','TS262586','M:GT0-146','M:GT0-147','M:GT0-149','M:GT0-150'],
'TEST':['TS262585','DT1346910','DT1346887','DT1347366','DT1347368','DT1347370','DT1347379','DT1347383','TS469342','TS469344','TS460957','TS454481','TS454482','LB603604','M:GT1-97','M:GT1-126'],
'REG':['DT1346882','DT1346889','DT1347400','DT1346909','TS262587','M:GT1-69'],
'DESIGN':['DT1346905','DT1347376','DT1347373','DT1346893','DT1347399','TS426686','DT1347387','DT1347388','DT1347382','M:GT1-86','R:2025-M10-Q6'],
'TRIAL':['DT1346875','DT1346894','DT1346886','DT1346912','DT1346907','DT1346879','DT1347397','DT1347401','DT1347384','TS385024','M:GT1-13','M:GT0-148'],
'EFFECT':['DT1347371','DT1347377','DT1346899','DT1346885','TS385025','TS385026','R:2025-M10-Q4'],
'META':['DT1346892','TS426681','DT1346898','DT1346902','R:2025-M10-Q5'],
'SURV':['DT1347374','DT1346883','M:GT1-23'],
'SCREEN':['DT1347378','DT1347402','DT1347403','DT1347404','DT1347406','DT1347407','DT1347408','DT1347409'],
'MISC':['DT1346878','DT1347391','DT1347389','DT1347394','DT1346881','DT1346896','DT1347393'],
}
# Marrow GT results (28 Oct analyses): N = Naven, H = HT
M={'GT1-58':'N wrong · H right','GT1-69':'N wrong · H wrong','GT1-97':'N wrong · H wrong','GT1-126':'N wrong · H wrong','GT1-13':'right','GT1-23':'right','GT1-86':'right',
   'GT0-145':'N right','GT0-146':'N right','GT0-147':'N wrong','GT0-148':'N wrong','GT0-149':'N wrong','GT0-150':'N wrong'}
allids=[i for v in C.values() for i in v]
miss=[i for i in sel if i not in allids and i not in ('TS262520','TS262589','LB603422','TS480630','TS480341','TS384791','TS317853','TS347070','TS424298')]
print('unclassified',miss)
out={}
for k,v in C.items():
    real=[i for i in v if i.startswith('R:')]; mar=[i for i in v if i.startswith('M:')]; doc=[sel[i] for i in v if i in sel]
    papers=sum(len(x['ids']) for x in doc)+len(mar)
    lost=[f'{i[2:]} {M[i[2:]]}' for i in mar if 'wrong' in M[i[2:]]]
    for x in doc:
        bad={k2:v2 for k2,v2 in x['res'].items() if v2[:1]=='w' or v2[:2]=='rg'}
        if bad: lost.append(f"{x['id']} {bad}")
    out[k]=dict(real=len(real),items=len(doc)+len(mar),asked=papers,lost=lost)
    print(k,out[k]['real'],out[k]['items'],out[k]['asked'],len(lost),lost)
json.dump(dict(C=C,stats=out),open('classified.json','w'),indent=1)
