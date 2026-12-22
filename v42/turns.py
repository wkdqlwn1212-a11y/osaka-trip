import json,glob,math,re
from collections import defaultdict,Counter
D='/home/claude/osaka-trip/plan/data/m2/'
KO=json.load(open('/home/claude/v42/ko.json'))
import kona
SK=lambda ja,ko='':kona.OV.get(ja) or ko or KO.get(ja) or ''
# 길잡이가 될 가게
TOP=['ローソン','ファミリーマート','セブン','マクドナルド','スターバックス','ドン・キホーテ','ユニクロ','UNIQLO','GU','Apple','大丸','高島屋','PARCO','ビッグステップ','マツモトキヨシ','ダイコク','ココカラ','吉野家','松屋','すき家','ケンタッキー','モスバーガー','ドトール','タリーズ','サイゼリヤ','ディズニー','サンリオ','ナイキ','NIKE','ABC-MART','GAP','H&M','ZARA','無印','ダイソー','セリア','ミスタードーナツ','一蘭','郵便局','銀行','交番','警察署','ホテル','HOTEL','Hotel','Louis','CHANEL','シャネル','グリコ','今井','くくる','かに道楽','はり重','松竹座','仁王門','八坂の塔','七味家','スミ','どんぐり','よーじや','駅','郵便']
class LM:
  def __init__(s):
    s.g=defaultdict(list)
    for f in glob.glob(D+'[-0-9]*_*.json'):
      a,b=map(int,f.split('/')[-1][:-5].split('_'));j=json.load(open(f))
      for p in j.get('p',[]):
        if p[2] in 'fsteghwbmp' and not(p[2] in 't' and p[3] not in kona.OV.values() and not re.search('[A-Za-z]{4}',p[3])) and p[5] not in('social_facility','hairdresser','massage'):
          if len(p)>7 and p[7] not in(None,1):continue
          s.add(a*1000+p[0],b*1000+p[1],p[3],p[4] or p[3],p[2],p[5])
      for p in j.get('n',[]):
        if p[4]>=22:s.add(a*1000+p[0],b*1000+p[1],p[2],p[3] or p[2],'n',p[4])
  def add(s,x,z,ko,ja,c,k):
    ko=ko.split(';')[0];s.g[(int(x//40),int(z//40))].append((x,z,ko,ja,c,k))
  def best(s,x,z,used=(),R=30):
    B=None
    for dx in(-1,0,1):
      for dz in(-1,0,1):
        for p in s.g.get((int(x//40)+dx,int(z//40)+dz),()):
          d=math.hypot(p[0]-x,p[1]-z);r=R+(p[5]*.45 if p[4]=='n' else 0)
          if d>r or p[2] in used or not p[2] or len(p[2])>14:continue
          sc=d
          if any(t in p[3] for t in TOP):sc-=30
          elif p[4]=='n':sc-=6
          elif p[4] in 'th':sc-=8
          elif p[4]=='w':sc-=4
          else:sc+=14
          if re.search(r'[\u3400-\u9fff]',p[2]):sc+=20
          if not B or sc<B[0]:B=(sc,p,d)
    return B and B[0]<34 and B[1] or None
lm=LM()
BR=lambda a,b:math.degrees(math.atan2(b[0]-a[0],-(b[1]-a[1])))%360
DIR=['북쪽','북동쪽','동쪽','남동쪽','남쪽','남서쪽','서쪽','북서쪽']
JO=lambda w,a,b:w+(a if (ord(w[-1])-0xAC00)%28 and 0xAC00<=ord(w[-1])<=0xD7A3 else b)
def ro(w):
  c=ord(w[-1])-0xAC00
  return w+('로' if not(0<=c<=11171) or c%28 in(0,8) else '으로')
def turns(P,WY,W,sig=None,N=None,end='',start='',ns=None):
  S=[0]
  for a,b in zip(P,P[1:]):S.append(S[-1]+math.dist(a,b))
  L=S[-1]
  def at(s):
    s=max(0,min(L,s))
    for i in range(1,len(S)):
      if S[i]>=s:
        t=(s-S[i-1])/((S[i]-S[i-1]) or 1);return (P[i-1][0]+(P[i][0]-P[i-1][0])*t,P[i-1][1]+(P[i][1]-P[i-1][1])*t)
    return tuple(P[-1])
  if L<8:return [[0,'e',end or '바로 앞이에요',round(P[-1][0]),round(P[-1][1])]]
  C=[];s=6
  while s<L-6:
    w=14;a=BR(at(s-w),at(s));b=BR(at(s),at(s+w));d=(b-a+540)%360-180;C.append((s,d));s+=3
  T=[];i=0
  while i<len(C):
    if abs(C[i][1])>=40:
      j=i;m=i
      while j<len(C) and abs(C[j][1])>=34 and (C[j][1]>0)==(C[i][1]>0):
        if abs(C[j][1])>abs(C[m][1]):m=j
        j+=1
      T.append([C[m][0],C[m][1]]);i=j
    else:i+=1
  # 지그재그(인도 건너 잠깐 꺾기)는 없앰
  k=0
  while k+1<len(T):
    if T[k+1][0]-T[k][0]<20 and abs(T[k][1]+T[k+1][1])<38:del T[k:k+2];k=max(0,k-1)
    elif T[k+1][0]-T[k][0]<13:T[k]=[T[k][0],max(-170,min(170,T[k][1]+T[k+1][1]))];del T[k+1]
    else:k+=1
  T=[t for t in T if abs(t[1])>=58 or lm.best(*at(t[0]),(),24)]
  def seg(a,b):
    nm=Counter();cl=Counter();st=cr=cov=ug=0
    for i in range(len(P)-1):
      x=min(b,S[i+1])-max(a,S[i])
      if x<=0:continue
      w=WY[i]
      if w is None:continue
      q=W[w];cl[q[0]]+=x
      if q[1]:nm[(q[1],q[2])]+=x
      if q[0]=='steps':st+=x
      if q[3]:cr+=1
      if q[5]:cov+=x
      if q[4]:ug+=x
    n=nm.most_common(1);n=n[0][0] if n and n[0][1]>=.3*(b-a) else None
    return n,cl,st,cr,cov,ug
  cuts=[0]+[t[0] for t in T]+[L];O=[];used=set()
  def crosses(a,b):
    k=0;last=-99
    for i in range(len(P)-1):
      if WY[i] is not None and W[WY[i]][3] and a-4<=S[i]<b-4 and S[i]-last>14:k+=1;last=S[i+1]
    return k
  for i in range(len(cuts)-1):
    a,b=cuts[i],cuts[i+1];n,cl,st,cr,cov,ug=seg(a,b);ln=int(round(b-a,-1)) if b-a>=20 else round(b-a)
    nm=SK(*n) if n else '';x,z=at(a);l=lm.best(x,z,used,30) if i else None
    c=crosses(a,b)
    if i==0:
      h=DIR[int((BR(at(0),at(min(L,22)))+22.5)//45)%8];tx=f'{h}으로 출발';k='s'
      l=lm.best(*at(min(18,L/2)),used,26)
      if l:tx+=f' · 옆에 {l[2]}';used.add(l[2])
    else:
      d=T[i-1][1];k='l' if d<0 else 'r';w='왼쪽' if d<0 else '오른쪽'
      if abs(d)<58:w='비스듬히 '+w
      if abs(d)>150:w='뒤로 돌아';k='b'
      tx=(f'{l[2]} 앞에서 {w}' if l else f'{w}으로' if '돌아' not in w else w)
      if l:used.add(l[2])
    tail=[]
    if st>4:tail.append('계단');k='u' if i and st>.5*(b-a) else k
    if nm:tail.append(f'{nm} {ln}m')
    elif ug>.5*(b-a) and ug>18:tail.append(f'지하 통로 {ln}m')
    elif cov>.5*(b-a):tail.append(f'지붕 있는 길 {ln}m')
    else:tail.append(f'{ln}m 직진' if ln>12 else '')
    if c:tail.append('신호 건너기' if c==1 else f'횡단보도 {c}번')
    tail=[t for t in tail if t]
    O.append([round(a),k,tx+(' → '+' · '.join(tail) if tail else ''),round(x),round(z)]+([l[3]] if l else []))
    # 긴 직진 중간 확인 지점
    if b-a>260:
      m=lm.best(*at(a+(b-a)*.55),used,24)
      if m:used.add(m[2]);q=at(a+(b-a)*.55);O.append([round(a+(b-a)*.55),'k',f'{JO(m[2],"이","가")} 보이면 맞게 가는 중',round(q[0]),round(q[1]),m[3]])
  O.append([round(L),'e',(end+' 도착') if end else '도착',round(P[-1][0]),round(P[-1][1])]);return O
class Match:
  def __init__(s,g):
    s.G=g;s.e=defaultdict(list)
    for a in g.A:
      for b,d,w in g.A[a]:
        if a<b:
          p,q=g.N[a],g.N[b];n=max(1,int(d//12))
          for i in range(n+1):s.e[(int((p[0]+(q[0]-p[0])*i/n)//12),int((p[1]+(q[1]-p[1])*i/n)//12))].append((p,q,w))
  def way(s,a,b):
    m=((a[0]+b[0])/2,(a[1]+b[1])/2);h=BR(a,b);B=None
    for dx in(-1,0,1):
      for dz in(-1,0,1):
        for p,q,w in s.e.get((int(m[0]//12)+dx,int(m[1]//12)+dz),()):
          L=math.dist(p,q) or 1;t=max(0,min(1,((m[0]-p[0])*(q[0]-p[0])+(m[1]-p[1])*(q[1]-p[1]))/L/L));d=math.dist(m,(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t));an=abs((BR(p,q)-h+90)%180-90)
          c=d+an*.12
          if d<11 and (not B or c<B[0]):B=(c,w)
    return B and B[1]
  def __call__(s,P):
    Q=[P[0]];W=[]
    for a,b in zip(P,P[1:]):
      n=max(1,int(math.dist(a,b)//25))
      for i in range(1,n+1):
        q=(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n);W.append(s.way(Q[-1],q));Q.append(q)
    return Q,W
if __name__=='__main__':
  import rt3
  g=rt3.G('os_*');k=rt3.G('ky_*')
  for G,a,b,n in((g,(0,-548),(238,-388),'이마이야'),(g,(88,-361),(-150,-260),'빅스텝'),(g,(2366,-1913),(2429,-2172),'고자부네')):
    r=G.path([a,b]);print(r['len']);[print('  ',t) for t in turns(r['p'],r['w'],G.W,end=n)]
  R=json.load(open('/home/claude/osaka-trip/plan/data/routes.json'))['legs']
  M=Match(k)
  for l in('k8_kumonocha_ninen','k8_yasaka_t_kennin','k8_chion_ysk'):
    P,W=M(R[l]['p']);print(l,R[l]['len']);[print('  ',t) for t in turns(P,W,k.W,end='끝')]
