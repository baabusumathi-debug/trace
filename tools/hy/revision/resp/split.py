import json,sys,copy
def split(path, cid, k, new):
    """split card cid after its first k answer parts/rows/lines; new = dict of fields for the second card (id,title,anchor,why,trap)."""
    d=json.load(open(path))
    for b in d['blocks']:
        for i,c in enumerate(b['cards']):
            if c['id']!=cid: continue
            c2=copy.deepcopy(c)
            ql=c['q'].split('\n'); head=ql[0]; parts=ql[1:]
            def letter(lines,off):
                out=[]
                for j,l in enumerate(lines):
                    out.append(chr(97+j)+l[1:] if len(l)>1 and l[1]==' ' and l[0].isalpha() else l)
                return out
            c['q']='\n'.join([head]+parts[:k]); c2['q']='\n'.join([new.get('head',head)]+letter(parts[k:],0))
            a=c['a']
            if isinstance(a,dict) and 'rows' in a:
                c['a']=dict(a,rows=a['rows'][:k]); rows=copy.deepcopy(a['rows'][k:])
                for j,r in enumerate(rows):
                    if len(r[0])>1 and r[0][1]==' ': r[0]=chr(97+j)+r[0][1:]
                c2['a']=dict(a,rows=rows)
            elif isinstance(a,dict) and 'steps' in a:
                c['a']=dict(a,steps=a['steps'][:k]); c2['a']=dict(a,steps=a['steps'][k:])
            else:
                c['a']=a[:k]; c2['a']=letter(a[k:],0)
            c['count']=new.get('count1',k); c2['count']=new.get('count2',len(parts)-k)
            c2.update({x:new[x] for x in ('id','title','anchor','why','trap') if x in new})
            if 'title1' in new: c['title']=new['title1']
            b['cards'].insert(i+1,c2)
            json.dump(d,open(path,'w'),ensure_ascii=False,indent=1); print('split',cid,'->',c2['id']); return
    print('NOT FOUND',cid)
if __name__=='__main__':
    split(sys.argv[1],sys.argv[2],int(sys.argv[3]),json.loads(sys.argv[4]))
