import json,re,collections
lib=json.load(open('lib.json'))
C={}
for i in (1,2,3): C.update(json.load(open(f'class{i}.json')))
gt=json.load(open('/home/claude/trace/tools/hy/revision/cardio/gt_all.json'))
norm=lambda s: re.sub(r'\W+','',s.lower())[:120]
gtby=collections.defaultdict(list)
for g in gt: gtby[norm(g['stem'])].append(g)
L=[]
for x in lib:
    c=C.get(x['id'],{'in':False})
    if c.get('in') in (False,None): continue
    x.update(c); x['gt']=gtby.get(norm(x['stem']),[])
    L.append(x)
ren=[x for x in L if x['in'] is True]; ab=[x for x in L if x['in']=='ab']
print('renal',len(ren),'ab',len(ab))
print(collections.Counter(x['topic'] for x in ren).most_common())
print(collections.Counter(x['topic'] for x in ab).most_common())
def res(xs,who):
    c=collections.Counter()
    for x in xs:
        for g in x['gt']: c[g.get(who)]+=1
    return dict(c)
for nm,xs in (('renal',ren),('ab',ab)):
    print(nm,'GT appearances',sum(len(x['gt']) for x in xs),'naven',res(xs,'naven'),'ht',res(xs,'ht'))
cc=collections.Counter((x['topic'],x['concept']) for x in ren)
for (t,k),n in sorted(cc.items(),key=lambda z:(z[0][0],-z[1])): print(t,n,k)
json.dump(dict(ren=ren,ab=ab),open('merged.json','w'),ensure_ascii=False)
