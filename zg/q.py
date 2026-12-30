import urllib.request,urllib.parse,time,gzip,json,sys,os
U='https://overpass.openstreetmap.fr/api/interpreter'
def q(name,ql,tries=3):
  fn=f'/tmp/zg/{name}.json.gz'
  if os.path.exists(fn):return json.loads(gzip.open(fn).read())
  for a in range(tries):
    try:
      t=time.time();r=urllib.request.Request(U,data=urllib.parse.urlencode({'data':ql}).encode(),headers={'User-Agent':'osaka-trip-map/1.0 (personal family trip map)'})
      d=urllib.request.urlopen(r,timeout=100).read();j=json.loads(d)
      if j.get('remark'):print('remark',name,j['remark'][:200],flush=True)
      gzip.open(fn,'wb',5).write(d);print(name,len(d)//1024,'KB',len(j['elements']),round(time.time()-t,1),'s',flush=True);return j
    except Exception as e:print('retry',name,repr(e)[:200],flush=True);time.sleep(5*(a+1))
