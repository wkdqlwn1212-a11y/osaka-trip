import json,re,sys,glob,os
import kona
D='/home/claude/osaka-trip/plan/data/'
N=set()
for f in glob.glob(D+'*.json')+glob.glob(D+'cr/*.json'):
  b=os.path.basename(f)
  if b in('routes.json','plans.json','guide.json','turns.json','city.json','terrain.json','cr_index.json','streets.json','nmko.json'):continue
  try:j=json.load(open(f))
  except:continue
  if not isinstance(j,dict):continue
  for p in j.get('p',[]):
    if b=='floors.json':N.add(p[2])
    elif len(p)>4 and p[3] and not p[4]:N.add(p[3])
  for p in j.get('px',[]):
    if len(p)>5 and p[2] and not p[3] and p[5] in 'hweg' and p[6] not in('information','social_facility'):N.add(p[2])
  for v in (j.get('bm') or {}).values():
    if v and isinstance(v[0],str):N.add(v[0])
N={n for n in N if n and re.search(r'[\u3040-\u30ff\u3400-\u9fff]',n) and len(n)<=40}
KO=json.load(open('ko.json'));need=[n for n in N if n not in KO];KO.update(kona.conv(need))
J=kona._node(sorted(N));o={}
for n in N:
  k=(kona.OV.get(kona.norm(n)) or KO.get(n,'')).split(';')[0]
  if k and re.sub(r'\s','',k)!=re.sub(r'\s','',J[n][0]) and not re.search(r'[\u3400-\u9fff]',k):o[n]=k
json.dump(o,open(D+'nmko.json','w'),ensure_ascii=False,separators=(',',':'),sort_keys=True)
import gzip;s=open(D+'nmko.json','rb').read();print(len(N),len(o),len(s)//1024,'KB gz',len(gzip.compress(s))//1024)
print(list(o.items())[:12])
