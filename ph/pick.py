# 고른 사진만 받는다: pick.py 목록.txt  (줄 = 열쇠<TAB>글<TAB>파일 이름 일부)
import sys,re,json,os,time,urllib.request,urllib.error
sys.path.insert(0,'/tmp/ph')
import dl,hm
O='/tmp/ph/p';os.makedirs(O,exist_ok=True)
def get(u,f,mx=900):
  t0=time.time()
  while time.time()-t0<mx:
    try:
      b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':dl.UA}),timeout=40).read();open(f,'wb').write(b);time.sleep(1.5);return 1
    except urllib.error.HTTPError as e:
      if e.code in(429,503):
        w=int(e.headers.get('retry-after') or 5);time.sleep(min(90,max(3,w+2)));continue
      print('   ',e.code,u[-70:],flush=True);return 0
    except Exception as e:time.sleep(4)
  print('    느려서 그만',u[-60:],flush=True);return 0
if __name__=='__main__':
  M={}
  mf='/tmp/ph/pick.json'
  if os.path.exists(mf):M=json.load(open(mf))
  for l in open(sys.argv[1]):
    l=l.rstrip('\n')
    if not l or l[0]=='#':continue
    k,a,q=l.split('\t');f=f'{O}/{k}.jpg'
    if os.path.exists(f) and M.get(k,{}).get('q')==q:continue
    if a=='C':
      import hashlib,urllib.parse
      n=q.replace(' ','_');h=hashlib.md5(n.encode()).hexdigest();L=[(n,'',f'https://thumb.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{urllib.parse.quote(n)}/500px-{urllib.parse.quote(n)}')]
    else:L=[x for x in (hm.items(a) if os.path.exists(f"/tmp/ph/ml/{a}.html") else dl.items(a)) if q in x[0]]
    if not L:print('못 찾음',k,a,q,flush=True);continue
    t,c,u=L[0];ok=get(re.sub(r'/\d+px-','/960px-',u),f) or get(u,f)
    if ok:M[k]=dict(q=q,t=t,cap=c,a=a,u=u);json.dump(M,open(mf,'w'),ensure_ascii=False,indent=0);print('받음',k,t[:60],os.path.getsize(f)//1024,'KB',flush=True)
  print('끝',flush=True)
