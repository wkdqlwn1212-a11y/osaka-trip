import sys,json,os;sys.path.insert(0,'/tmp/ph')
import sr
M=json.load(open('/tmp/ph/pick.json'));f='/tmp/ph/lic.json';L=json.load(open(f)) if os.path.exists(f) else {}
norm=lambda t:t.replace('_',' ')
need=[m['t'] for m in M.values() if norm(m['t']) not in L]
print('물을 것',len(need),flush=True)
for r in sr.titles([norm(t) for t in need]) if need else []:L[r['t']]=r
json.dump(L,open(f,'w'),ensure_ascii=False,indent=0)
for k,m in M.items():
  r=L.get(norm(m['t']));print(k,'|',(r['lic'],r['by'][:40],r['ds'][:70]) if r else '없음',flush=True)
