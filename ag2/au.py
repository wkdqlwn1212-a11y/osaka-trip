import json,sys,collections,glob,os
def load(p):
    t=open(p,encoding='utf8').read()
    try:
        d=json.loads(t);return d if isinstance(d,list) else d.get('items') or [d]
    except Exception:
        o=[]
        for l in t.splitlines():
            l=l.strip().rstrip(',')
            if l.startswith('{'):
                try:o.append(json.loads(l))
                except Exception:pass
        return o
if __name__=='__main__':
    for p in sorted(glob.glob('/tmp/ag2/r2/aud/out_*.json')):
        d=load(p);n=os.path.basename(p)[4:-5]
        if len(sys.argv)>1 and n not in sys.argv[1:]:continue
        print('==',n,len(d),dict(collections.Counter(x['s'] for x in d)))
        if len(sys.argv)>1:
            for x in d:
                if x['s'] in('고침','없어짐','옮김') or (x['s']=='못 확인' and x.get('note')):print('  ',x['s'],'|',x['id'],x['n'],'|',x.get('field'),'|',str(x.get('now'))[:60],'→',str(x.get('new'))[:130],'|',str(x.get('note') or '')[:110])
