# 새 길찾기: OSM(Overpass) 그래프 + 한글 길 안내
import json,glob,gzip,math,heapq,re,sys,pickle,os
from collections import defaultdict
XZ=lambda la,lo:((lo-135.5)*91553,-(la-34.67)*110950)
WALK={'footway':.95,'pedestrian':.85,'living_street':.95,'residential':1,'unclassified':1.02,'tertiary':1.08,'secondary':1.12,'primary':1.15,'service':1.12,'path':1.1,'steps':1.5,'corridor':1.25,'track':1.2,'cycleway':1.05,'road':1.05,'trunk':1.6,'tertiary_link':1.2,'secondary_link':1.3,'primary_link':1.4}
CAR={'primary':1,'secondary':1.02,'tertiary':1.1,'trunk':1,'unclassified':1.35,'residential':1.6,'living_street':2.2,'primary_link':1.05,'secondary_link':1.05,'tertiary_link':1.1,'trunk_link':1.05,'service':3}
class G:
  def __init__(s,pat):
    pk='/home/claude/v42/g_'+re.sub(r'\W','',pat)+'.pkl'
    if os.path.exists(pk):s.N,s.A,s.W,s.sig,s.C=pickle.load(open(pk,'rb'));s.grid();return
    s.N={};s.A=defaultdict(list);s.C=defaultdict(list);s.W=[];s.sig=set();seen=set()
    for f in sorted(glob.glob(f'/home/claude/v42/ov/{pat}.json.gz')):
      for e in json.loads(gzip.open(f).read())['elements']:
        if (e['type'],e['id']) in seen:continue
        seen.add((e['type'],e['id']));t=e.get('tags') or {}
        if e['type']=='node':
          if t.get('highway')=='traffic_signals' or t.get('crossing')=='traffic_signals':s.sig.add(e['id'])
          continue
        if e['type']!='way' or not e.get('nodes'):continue
        hw=t.get('highway')
        if not hw or t.get('area')=='yes' and hw not in('pedestrian','footway'):continue
        if t.get('foot')=='no' and hw not in CAR:continue
        if t.get('access') in('private','no') and t.get('foot') not in('yes','designated','permissive') :continue
        w=(hw,t.get('name') or '',t.get('name:ko') or '',1 if t.get('footway')=='crossing' or t.get('path')=='crossing' else 0,1 if (t.get('indoor') in('yes','corridor') or str(t.get('layer','0')).startswith('-') or str(t.get('level','0')).startswith('-') or t.get('tunnel')=='yes') else 0,1 if t.get('covered') in('yes','arcade') or t.get('arcade')=='yes' else 0,t.get('bridge') or '',t.get('oneway') or '')
        wi=len(s.W);s.W.append(w);ns=e['nodes'];g=e['geometry']
        for n,p in zip(ns,g):
          if p and n not in s.N:s.N[n]=XZ(p['lat'],p['lon'])
        for a,b in zip(ns,ns[1:]):
          if a in s.N and b in s.N:
            d=math.dist(s.N[a],s.N[b])
            if hw in WALK and t.get('foot')!='no':s.A[a].append((b,d,wi));s.A[b].append((a,d,wi))
            if hw in CAR:
              ow=t.get('oneway')
              if ow!='-1':s.C[a].append((b,d,wi))
              if ow not in('yes','1','true'):s.C[b].append((a,d,wi))
    # 걷는 길: 본류에 안 붙은 조각은 가까운 점끼리 잇기(22m 안)
    comp={};cs=[]
    for n in s.A:
      if n in comp:continue
      q=[n];comp[n]=len(cs);k=0
      while k<len(q):
        for b,_,_ in s.A[q[k]]:
          if b not in comp:comp[b]=len(cs);q.append(b)
        k+=1
      cs.append(q)
    cs.sort(key=len,reverse=True);main=set(cs[0]);gd=defaultdict(list)
    for n in s.A:gd[(int(s.N[n][0]//25),int(s.N[n][1]//25))].append(n)
    br=0;vw=len(s.W);s.W.append(('footway','','',0,0,0,'',''));cid={}
    for i,c in enumerate(cs):
      for n in c:cid[n]=i
    for i,c in enumerate(cs[1:],1):
      best=None
      for n in c[::max(1,len(c)//60)]:
        x,z=s.N[n]
        for dx in(-1,0,1):
          for dz in(-1,0,1):
            for m in gd[(int(x//25)+dx,int(z//25)+dz)]:
              if cid[m]!=i:
                d=math.dist(s.N[m],(x,z))
                if d<22 and (not best or d<best[0]):best=(d,n,m)
      if best:d,n,m=best;s.A[n].append((m,d*1.3+3,vw));s.A[m].append((n,d*1.3+3,vw));br+=1
    print(pat,'점',len(s.N),'길',len(s.W),'조각',len(cs),'이음',br,flush=True)
    pickle.dump((s.N,s.A,s.W,s.sig,s.C),open(pk,'wb'));s.grid()
  def grid(s):
    s.g={0:defaultdict(list),1:defaultdict(list)}
    for k,A in((0,s.A),(1,s.C)):
      for n in list(A):
        if A[n]:x,z=s.N[n];s.g[k][(int(x//60),int(z//60))].append(n)
  def near(s,p,car=0,ok=None):
    best=None
    for r in range(1,6):
      for dx in range(-r,r+1):
        for dz in range(-r,r+1):
          for n in s.g[car].get((int(p[0]//60)+dx,int(p[1]//60)+dz),()):
            if ok and not ok(n):continue
            d=math.dist(s.N[n],p)
            if not best or d<best[0]:best=(d,n)
      if best and best[0]<r*60:return best[1]
    return best and best[1]
  def one(s,a,b,car=0,opt={}):
    A=s.C if car else s.A;CO=CAR if car else WALK;T=s.N[b];D={a:0};Pv={};H=[(math.dist(s.N[a],T)*.8,0,a)];dn=set();cc=0
    while H:
      _,_,n=heapq.heappop(H)
      if n in dn:continue
      if n==b:break
      dn.add(n);c0=D[n]
      for m,d,w in A[n]:
        W=s.W[w];c=d*CO.get(W[0],1.2)
        if not car:
          if W[4]:c*=opt.get('ug',1.7)
          if W[5]:c*=.8
          if W[0]=='steps':c+=opt.get('st',12)
          if W[3]:c+=6
          for nm,f in opt.get('like',{}).items():
            if nm in W[1]:c*=f
        nc=c0+c
        if nc<D.get(m,1e18):D[m]=nc;Pv[m]=(n,w);cc+=1;heapq.heappush(H,(nc+math.dist(s.N[m],T)*.8,cc,m))
    if b not in D:return None
    P=[(b,None)];n=b
    while n!=a:n,w=Pv[n];P.append((n,w))
    P.reverse();return P   # [(node, way으로 다음 점까지)]
  def edges(s,car):
    k='_e%d'%car
    if not hasattr(s,k):
      d=defaultdict(list);A=s.C if car else s.A
      for n in list(A):
        for m,l,w in A[n]:
          if car or n<m:
            p,q=s.N[n],s.N[m];c=max(1,int(l//20))
            for i in range(c+1):
              key=(int((p[0]+(q[0]-p[0])*i/c)//20),int((p[1]+(q[1]-p[1])*i/c)//20))
              if not d[key] or d[key][-1]!=(n,m,l,w):d[key].append((n,m,l,w))
      setattr(s,k,d)
    return getattr(s,k)
  def snap(s,p,car=0,opt={}):
    E=s.edges(car);B=None
    for r in range(0,9):
      for dx in range(-r,r+1):
        for dz in range(-r,r+1):
          if max(abs(dx),abs(dz))!=r:continue
          for n,m,l,w in E.get((int(p[0]//20)+dx,int(p[1]//20)+dz),()):
            W=s.W[w]
            if not car and (W[4] or W[0]=='steps') and not opt.get('ugok'):pen=25
            elif car and W[0]=='service':pen=15
            else:pen=0
            a,b=s.N[n],s.N[m];L=l or 1;t=max(0,min(1,((p[0]-a[0])*(b[0]-a[0])+(p[1]-a[1])*(b[1]-a[1]))/L/L));q=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t);d=math.dist(p,q)+pen
            if not B or d<B[0]:B=(d,n,m,l,w,t,q)
      if B and B[0]<r*20:break
    return B
  def path(s,pts,car=0,opt={}):
    A=s.C if car else s.A;tmp=[];V=[]
    for i,p in enumerate(pts):
      B=s.snap(p,car,opt)
      if not B:return None
      d,n,m,l,w,t,q=B;v=f'v{i}';s.N[v]=q;A[v]=[(m,l*(1-t),w)];
      if any(x[0]==n for x in A[m]) or not car:A[v].append((n,l*t,w))
      A[n].append((v,l*t,w));tmp.append(n)
      if any(x[0]==n for x in A[m] if x[0]!=v) or not car:A[m].append((v,l*(1-t),w));tmp.append(m)
      for j,(d2,n2,m2,l2,w2,t2,q2) in enumerate(V):
        if {n2,m2}=={n,m} and w2==w:
          A[v].append((f'v{j}',math.dist(q,q2),w));A[f'v{j}'].append((v,math.dist(q,q2),w))
      V.append((d,n,m,l,w,t,q))
    out=[]
    ok=True
    for i in range(len(pts)-1):
      q=s.one(f'v{i}',f'v{i+1}',car,opt)
      if q is None:ok=False;break
      out=out[:-1]+q if out else q
    xy=[s.N[n] for n,_ in out]
    for n in tmp:A[n]=[x for x in A[n] if not(isinstance(x[0],str))]
    for i in range(len(pts)):A.pop(f'v{i}',None)
    if not ok:return None
    wy=[w for n,w in out[:-1]]
    if not opt.get('noend'):
      if math.dist(pts[0],xy[0])>3:xy=[tuple(pts[0])]+xy;wy=[None]+wy
      if math.dist(pts[-1],xy[-1])>3:xy=xy+[tuple(pts[-1])];wy=wy+[None]
    P=[xy[0]];WY=[]
    for i in range(1,len(xy)):
      if math.dist(P[-1],xy[i])<.6:continue
      WY.append(wy[i-1]);P.append(xy[i])
    L=sum(math.dist(a,b) for a,b in zip(P,P[1:]))
    return dict(p=[[round(x,1),round(z,1)] for x,z in P],w=WY,len=round(L))
if __name__=='__main__':
  import time
  t=time.time();g=G('os_*');k=G('ky_*');print(time.time()-t)
  r=g.path([(0,-548),(238,-388)]);print(r['len'],len(r['p']))
