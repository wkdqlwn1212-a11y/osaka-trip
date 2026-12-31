# 교토 전체 지도 자료 읽기(kyo_t.txt) + 자리 찾기(OSM 이름 → admk/pos.json)   python3 kyo_d.py 로 자리를 다시 찾아요
import re,json,gzip,math
D='/home/claude/v42/admk/'
XZ=lambda la,lo:((lo-135.5)*91553,-(la-34.67)*110950)
def read():
  Z=[];X=[]
  for l in open('/home/claude/v42/kyo_t.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l.strip():continue
    if l[0]=='#':a=l[1:].split('|');Z.append(dict(k=a[0],n=a[1],sh=a[2],t=a[3],s=[]))
    elif l[0]=='@':a=l[1:].split('|');Z[-1]['s'].append(dict(k=a[0],n=a[1],l=a[2],t=a[3],e=a[4],st=a[5],v=[]))
    else:
      x=None
      if l[0]=='%':x,l=l[1:].split('|',1)
      a=l.split('|');c,kd,n,ja,d,st=a[:6];q=[p.strip() for p in (a[6].split(';') if len(a)>6 else [])];ll=None
      if q and re.match(r'^\d+\.\d+,\d+\.\d+$',q[-1]):ll=tuple(map(float,q.pop().split(',')))
      nm=[ja]+[p for p in q if p!=ja];r=(c,kd,n,ja,d,st,nm,ll)
      (X.append((x,)+r) if x else Z[-1]['s'][-1]['v'].append(r))
  return Z,X
# 이름으로 못 찾거나 엉뚱한 곳이 잡힌 자리: OSM 에서 하나씩 보고 적은 것 (2027-01-01)
FIX={'1-1|스타벅스 니넨자카점':(34.99845,135.78060),'1-2|한자 박물관':(35.00352,135.77661),'1-2|미야가와초':(35.00036,135.77111),'1-2|하나미코지':(35.00230,135.77490),'1-2|기온 시라카와':(35.00575,135.77400),'1-2|기온 신바시':(35.00590,135.77500),'1-4|오카자키 짓코쿠부네':(35.01050,135.78780),'1-3|교토 핸디크래프트 센터':(35.01756,135.78025),'1-5|호코지':(34.99215,135.77200),
'2-1|야기 저택':(35.00215,135.74418),'2-1|기야마치 · 다카세강':(35.00700,135.77040),'2-1|이노다 커피 본점':(35.00809,135.76319),'2-1|교토 문화박물관':(35.00922,135.76225),'2-1|신푸칸':(35.00952,135.76039),'2-1|잇포도 차호 본점':(35.01446,135.76736),'2-1|산조 거리의 벽돌 건물':(35.00897,135.76128),'2-2|닌텐도 교토':(35.00341,135.76804),'2-2|다이마루 교토점':(35.00420,135.76330),
'3-1|샤케마치':(35.05830,135.75480),'3-1|아부리모치 이치와':(35.04535,135.74279),'3-2|데마치 마스가타 상점가':(35.03029,135.76870),'3-2|데마치 후타바':(35.03035,135.76945),'3-2|가미시치켄':(35.03000,135.73740),
'4-1|히로사와 연못':(35.02694,135.69018),'4-2|쇼지지 (꽃의 절)':(34.96071,135.65178),'4-2|라쿠사이 대나무 공원':(34.95938,135.68707),
'5-1|교토역 빌딩':(34.98585,135.75880),'5-1|JR 교토 이세탄':(34.98581,135.75698),'5-1|교토 포르타':(34.98673,135.75900),'5-1|교토 라멘 골목':(34.98570,135.75775),'5-2|후시미 술도가 거리':(34.92920,135.76030),'5-2|후시미 짓코쿠부네':(34.92847,135.76152),'5-2|오테스지 상점가':(34.93259,135.76098),'5-2|야마시나 물길':(34.99695,135.81934),
'6-1|지온지 (햐쿠만벤)':(35.02997,135.78108),'6-1|다다스노모리':(35.03697,135.77273),'6-1|게이분샤 이치조지점':(35.04395,135.78482),'6-1|이치조지 라멘 거리':(35.04320,135.78680),'6-2|나무뿌리 길':(35.11848,135.76796),'6-2|기부네 계곡 밥집':(35.12370,135.76370),'6-3|시바큐':(35.11920,135.83180),'6-3|엔랴쿠지 (히에이산)':(35.07044,135.84094),'6-3|히에이산 꼭대기':(35.06642,135.82908),
'7-1|우지교':(34.89295,135.80624),'7-1|뵤도인 앞 찻집 거리':(34.89119,135.80668),'7-1|나카무라 도키치 본점':(34.88941,135.80171),'7-1|고쇼지':(34.88945,135.81333),'7-1|나가타니 소엔 생가':(34.85255,135.89663),'7-2|세와리 둑':(34.88951,135.69242),'7-2|오토쿠니데라':(34.93618,135.68911),'7-2|대나무 길':(34.96173,135.69054),'7-3|구니쿄 궁터':(34.76583,135.86190),'7-3|미나미야마시로 휴게소':(34.76515,136.02451),'7-3|다마가와 둑':(34.79872,135.80705),
'8-1|호즈강 뱃놀이':(35.01800,135.58930),'8-1|도롯코 가메오카역':(35.01314,135.60677),'8-2|아지무노사토':(35.15587,135.41635),'8-2|고토타키 폭포':(35.13883,135.43931),'8-2|루리케이':(35.02990,135.39880),
'9-1|지온지':(35.55859,135.18408),'9-1|옛 미카미 집안 집':(35.53802,135.19116),'9-2|이네 후나야':(35.67496,135.28900),'9-2|단고 마쓰시마':(35.75052,135.13987),'9-2|안노 미쓰마사관':(35.58164,134.94858),'9-2|유히가우라 온천':(35.65956,134.96727),'9-3|고로 스카이타워':(35.46489,135.34360),'9-3|도레토레 센터':(35.45030,135.31453),'9-3|마이즈루항 유람선':(35.47560,135.38600),'9-3|요시와라 물길 마을':(35.45640,135.32830),'9-3|우키시마호 희생자 추모비':(35.50190,135.37250),'4-0|웃디 게이호쿠':(35.15592,135.63332)}
norm=lambda s:re.sub(r'[\s・･（）()「」\-‐ー]','',s or '').replace('髙','高').replace('圓','円').replace('眞','真').replace('佛','仏').replace('瀧','滝')
def index():
  I={}
  for n in('kp_a','kp_b','kp_c','kp_d'):
    for e in json.loads(gzip.open(f'/home/claude/v42/ov/{n}.json.gz').read())['elements']:
      c=e.get('center') or e
      if 'lat' not in c:continue
      t=e['tags']
      for k in('name','name:ja','alt_name','official_name','short_name','old_name'):
        for p in (t.get(k) or '').split(';'):
          if p:I.setdefault(norm(p),[]).append((*XZ(c['lat'],c['lon']),e['type'],t))
  return I
if __name__=='__main__':
  import pickle
  from shapely.geometry import Point
  from shapely.ops import unary_union
  G,_,_=pickle.load(open(D+'geo.pkl','rb'));U={}
  for k,g in G.items():U.setdefault(k.split('|')[0],[]).append(g)
  U={k:unary_union(v) for k,v in U.items()};I=index();P={};bad=[];far=[];df=[]
  RK={'relation':0,'way':1,'node':2}
  def find(k,r):
    c,kd,n,ja,d,st,nm,ll=r;B=[]
    for i,q in enumerate(nm):
      for x,z,ty,t in I.get(norm(q),[]):
        o=U[k].distance(Point(x,z)) if k in U else 0;s=(0 if o<30 else 1 if o<900 else 2,i,0 if t.get('tourism') in('attraction','museum','zoo','aquarium','viewpoint','gallery') or t.get('amenity') in('place_of_worship','theatre') or t.get('historic') else 1,RK[ty])
        B.append((s,o,x,z,q))
    B.sort(key=lambda b:(b[0],b[1]))
    if B and B[0][0][0]<2:return B[0]
    return None
  Z,X=read()
  for z in Z:
    for s in z['s']:
      for r in s['v']:
        K=f"{s['k']}|{r[2]}"
        if K in FIX:
          h=XZ(*FIX[K]);P[K]=[[round(v) for v in h],'확인'];o=U[s['k']].distance(Point(h));o>30 and far.append((K,round(o),'확인'));continue
        b=find(s['k'],r)
        if b:
          P[K]=[[round(b[2]),round(b[3])],'osm '+b[4]]
          if r[7]:
            h=XZ(*r[7]);q=math.dist(h,(b[2],b[3]))
            if q>260:df.append((K,round(q),b[4]))
          if b[1]>30:far.append((K,round(b[1]),b[4]))
        elif r[7]:P[K]=[[round(v) for v in XZ(*r[7])],'손'];o=U[s['k']].distance(Point(XZ(*r[7])));o>30 and far.append((K,round(o),'손'))
        else:bad.append((K,r[3]))
  for x in X:
    b=find(x[0],x[1:]);K=f'{x[0]}|{x[3]}'
    if K in FIX:P[K]=[[round(v) for v in XZ(*FIX[K])],'확인']
    elif b:P[K]=[[round(b[2]),round(b[3])],'osm '+b[4]]
    elif x[8]:P[K]=[[round(v) for v in XZ(*x[8])],'손']
    else:bad.append((K,x[4]))
  json.dump(P,open(D+'pos.json','w'),ensure_ascii=False,indent=0)
  print('자리',len(P),'손으로',sum(1 for v in P.values() if v[1]=='손'),[k for k,v in P.items() if v[1]=='손'])
  print('못 찾음',len(bad),bad);print('구역 밖',far);print('손자리와 다름',df)
