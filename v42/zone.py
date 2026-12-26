# 동네 안내: 있는 자료(장소 칸 · 가게 목록 · 식당 순위)를 작은 구역으로 나누고, 빠진 곳을 채워요 → guide.json 의 zn
import json,re,math,sys
D='/home/claude/osaka-trip/plan/data/'
R=lambda a,b,c,d:[(a,b),(c,b),(c,d),(a,d)]
def pin(p,x,z):
  c=False;j=len(p)-1
  for i in range(len(p)):
    (a,b),(e,f)=p[i],p[j]
    if (b>z)!=(f>z) and x<(e-a)*(z-b)/(f-b)+a:c=not c
    j=i
  return c
nz=lambda s:re.sub(r'[\s·()\[\]~\-,.&/\'’“”"!?:]','',re.sub(r'\d\.\d\d$','',s or '')).lower()
from zone_d import Z   # 동네 · 구역 · 새로 채운 곳

# 종류: 이름과 설명에서 골라요
KE=[('맥도날드','햄버거'),('밥 골목|아코야차야','밥집'),('도지마롤','단것 · 간식'),('노점|이카야키','길거리 간식'),('551','만두 · 중식'),('회전초밥','회전초밥'),('초밥|스시|회 ','초밥 · 회'),('타코야키|타코센|파 타코','타코야키'),('라멘','라멘'),('꼬치튀김|구시카쓰','꼬치튀김'),('야키니쿠|숯불 와규|와규|스테이크','고기'),('오코노미야키|도테야키','철판 · 조림'),('우동|소바|국수','면'),('오므라이스|커틀릿|양식|함박|카레','양식 · 카레'),('돈카츠|돈까스|규카츠','튀긴 고기'),('소룡포|만두|교자|중식|중화|딤섬','만두 · 중식'),('닭','닭 요리'),('도미밥|덮밥|요시노야|주먹밥|도시락|롤케이크|편의점','밥 · 도시락'),('커피|찻집|스타벅스|털리스|카페|홍차|쉬는 곳|앉아 쉬는','커피 · 찻집'),('말차|파르페|단팥|당고|오하기|칡|모찌|떡|야쓰하시','일본 단것'),('케이크|타르트|푸딩|크레페|쿠키|슈크림|과자|사탕|주스|아이스|추로스|선데|팝콘|버터비어','단것 · 간식'),('빵|크루아상|샌드','빵'),('식당|그릴|레스토랑|다이닝','식당'),('고로케|꼬치|게 |게살|핫도그|치킨','길거리 간식')]
KB=[('핸즈','문구 · 잡화'),('니폰메이드|케마리','신발 · 운동'),('노스페이스','옷'),('코코카라','약 · 화장품'),('하비센터','장난감'),('시노비야','선물 · 기념품'),('사이사이','양념'),('복 대나무','축제'),('포켓몬카드|카드','카드'),('축구|미즈노|아식스|살로몬|나이키|뉴발란스|아디다스|신발|운동화|구두|스케처스|디스턴스|타이거|ABC|아트모스','신발 · 운동'),('뽑기|시플라|가샤','뽑기'),('포켓몬|점프|지브리|도토리|캐릭터|산리오|치이카와|닌텐도|고질라|스밋코|미피|팝마트|한류|미니언|마리오|해리포터|올리밴더|허니듀크스|필치|시네마 4','캐릭터'),('드럭|드러그|마쓰모토|코쿠민|선드럭|다이코쿠|약국|쓰루하','약 · 화장품'),('100엔|다이소|세리아|3코인|330엔|390엔|아소코|돈키|잡화','싼 잡화'),('향|부채|칠기|도자기|그릇|다시마|차 가게|찻잎|기념품|부적|도장책|선물|천가방|기모노|보자기|쇼에이도|요지야|시치미|야쓰하시|과자|카스텔라|이치비리안|만카도|말브랑슈|교바움|호쿠사이|손수건|열쇠고리','선물 · 기념품'),('시계|안경|스와치|온데이즈','시계 · 안경'),('중고|구제|세컨드|코메효|다이코쿠야|북오프|KOMEHYO','중고'),('루이|샤넬|구찌|에르메스|불가리|명품','명품'),('옷|패션|편집숍|브랜드|유니클로|자라|티셔츠|모자|청바지|디자이너|꼼데|베이프|이세이|사카이|휴먼메이드|조던|갭|라코스테|챔피온|토미|데시구알|그라니프|위고|잉그니|에비스|아녜스','옷'),('백화점|시티|파크스|지하상가|크리스타|이세탄','백화점 · 상가'),('카메라|가전|에디온|야마다|애플','전자제품'),('슈퍼|맥스밸류|마트|조미료','장보기'),('책|서점|음반|악기','책 · 음악'),('유니버설|기프트|스토어|매장|숍','기념품 매장')]
KS=[('농림회관','옛 건물'),('다이마루 건물|매장 구경','건물'),('구찌|샤넬|루이비통|휴고','명품 거리'),('건물 겉모습|꼼데가르송 매장|교토역|교토 타워','건물'),('공원','공원'),('가게쓰','극장'),('오테몬|시계|금 창고','성'),('지구본','사진 자리'),('쿠파','놀이기구'),('벤케이|도편수|난간|본당|금각사','절 · 옛 건물'),('시장','시장'),('신사|곤피라|미용수|등불 무대|본전|남쪽 정문|서쪽 붉은','신사'),('절|삼문|문$|탑|불상|무대|폭포|비석|천장|용과|쌍룡|병풍|신도|정원|오쿠노인|자안탑|인왕문|법당|조온테이','절 · 옛 건물'),('간판|인형|문어|다루마|관람차','큰 간판'),('다리','다리'),('성|천수각|망루|돌담|석벽|해자|대포|금 창고|돌','성'),('쇼|퍼레이드|드론|불빛','쇼'),('카트|트롤리|어드벤처|드림|다이너소어|죠스|여행|4-D|빌런콘|타요','놀이기구'),('길|골목|자카|거리|코지|시라카와','거리')]
def kd(c,n,d,z=''):
  if z:
    q={'a1':'신발 · 운동','a2':'옷','a3':'뽑기 · 장난감','a5':'선물 · 기념품','a6':'싼 잡화','a7':'약 · 화장품','a8':'시계 · 안경','a9':'중고'}.get(z)
    if q:return q
  for L in(KE if c=='e' else KB if c=='b' else KS if c=='s' else [('뽑기|게임|오락|크레인|시플라|가샤|북오프','뽑기 · 게임'),('노래방','노래방'),('모형|굽는|점괘|스티커','체험'),('박물관','박물관'),('팝마트','캐릭터')],):
    for t in(n,d):
      for r,k in L:
        if re.search(r,t):return k
  return ''
SKIP='^이치란 · 긴류|^표 사는 곳|조코엔역|^본방 입구|^정문$|구역$|^덴덴타운 \\(만화|^해리포터$|월드 입구|^그래머시|토관 입구|^해유관 수족관|^2층 역에서|^오니츠카 타이거 · '
RN={('dai','건물 겉모습'):'다이마루 건물',('nor','꼼데가르송 매장'):'꼼데가르송 매장 구경',('chi','위층 불상'):'삼문 위층 불상',('chi','본당 (미에이도)'):'지온인 본당',('ysk','남쪽 정문'):'야사카 신사 남쪽 문',('ysk','본전'):'야사카 신사 본전',('ysk','서쪽 붉은 문'):'야사카 신사 서쪽 문',('ken','법당 쌍룡'):'겐닌지 쌍룡 천장화',('ken','방장 모래 정원'):'겐닌지 모래 정원',('ken','○△□ 정원'):'겐닌지 ○△□ 정원'}
def walk():
  P=json.load(open(D+'plans.json'));L=json.load(open(D+'routes.json'))['legs'];o=[]
  for d in P['plans'][P['cur']]['days']:
    for s in d:
      for i in s.get('legs') or []:
        g=L.get(i)
        if g and g['m']=='walk':
          for a,b in zip(g['p'],g['p'][1:]):o.append((*a[:2],*b[:2]))
  return o
def dist(w,W):
  m=1e9;x,z=w[:2]
  for a,b,c,d in W:
    if min(a,c)-m>x or max(a,c)+m<x or min(b,d)-m>z or max(b,d)+m<z:continue
    dx,dz=c-a,d-b;l=dx*dx+dz*dz or 1;k=max(0,min(1,((x-a)*dx+(z-b)*dz)/l));m=min(m,math.hypot(a+dx*k-x,b+dz*k-z))
  return m
def build(G,quiet=1):
  st=G['st']['p'];W=walk()
  S=[]
  for p in G['pl']:
    for t in 'seb':
      for gi,g in enumerate(p['T'].get(t) or []):
        for i,x in enumerate(g.get('i') or []):
          num=bool(x.get('r')) and not g.get('f')
          if not x.get('w') or re.search(SKIP,x['n']):continue
          c='e' if '551' in x['n'] else t if not(t=='b' and re.search('뽑기|스티커',x['n'])) else 'p'
          S.append(dict(c=c,r=['p',p['k'],t,f'{gi}-{i}'],n=RN.get((p['k'],x['n']),x['n']),rn=(p['k'],x['n']) in RN,d=x.get('d',''),j=x.get('j',''),w=x['w'],s=1 if num else 3,k=0))
  for q in G['in']:# 걷는 순서 목록에만 있는 것
    if q.get('fl'):continue
    for i,v in enumerate(q['v']):
      if re.search(SKIP,v['n']):continue
      S.append(dict(c={'see':'s','eat':'e','shop':'b','ride':'s'}.get(v['t'],'s'),r=['i',q['k'],i],n=v['n'],d=v.get('d',''),j=v.get('ja',''),w=[v['x'],v['z']],s=1 if v.get('r') else 3,k=1))
  for ai,a in enumerate(G['eat']):
    for vi,v in enumerate(a['v']):
      if v.get('xz'):S.append(dict(c='e',r=['e',ai,vi],n=v['n'],d=v.get('c',''),j=v.get('ja',''),w=v['xz'],s=1 if v.get('v')==1 else 3,k=1.2))
  for a,s in enumerate(G['fam'][:3]):# 점검표에서 안 가는 곳 · 틈나면 가는 곳
    for b,x in enumerate(s['v']):
      if x[1]!=1 and not re.search(SKIP,x[0]):S.append(dict(c='e' if a==2 else 's',r=['g',a,b],n=x[0],d=x[2],j='',w=x[3] or None,s=x[1],k=.5))
  CT={'b1':'s','b2':'p','b3':'e','b4':'e','b5':'b','b6':'p','b7':'e','b8':'u','a1':'b','a2':'b','a3':'p','a4':'e','a5':'b','a6':'b','a7':'b','a8':'b','a9':'b'}
  for i,v in enumerate(st):
    if not v.get('xz') or v['c'] in('wc','at','lk','hp','cv'):continue
    c=CT.get(v['z'],'b') if v['c'] in('dt','ar') else 'e' if v['c']=='sk' or v['c']=='sm' and '빵' in v['n'] else 'b'
    if v['c']=='so' and re.search('뽑기|시플라|가샤|게임',v['n']+v.get('o','')[:14]):c='p'
    if c=='u' or v['c']=='dt' and v['z']=='b1' and '맨홀' in v['n']:continue
    S.append(dict(c=c,r=['t',i],n=v['n'],d=v.get('o',''),j=v.get('ja',''),w=v['xz'],s=3,k=2 if v['c'] in('dt','ar') else 3,z=v['z'] if v['c']=='ar' else ''))
  def same(a,b):
    na,nb=nz(a['n']),nz(b['n'])
    if not a['w'] or not b['w']:return na==nb
    d=math.hypot(a['w'][0]-b['w'][0],a['w'][1]-b['w'][1])
    if na==nb and len(na)>3 and d<260 and 'g' in(a['r'][0],b['r'][0]):return 1
    if d>45:return 0
    ja,jb=nz(a['j']),nz(b['j']);sh=lambda x,y:len(x)>1 and len(y)>1 and (x in y or y in x)
    if ja and jb and (ja==jb or len(ja)>3 and len(jb)>3 and (ja in jb or jb in ja)) and (a['c']!='e' or b['c']!='e' or d<14 and (sh(na,nb) or a['k']!=b['k'])):return 1
    if na==nb or sh(na,nb):return 1
    if a['c']==b['c']=='e' and d<9 and a['k']!=b['k'] and (sh(nz(a['d'])[:5],nb) or sh(nz(b['d'])[:5],na)):return 1
    return 0
  for q in Z:
    for s in q['s']:
      s['v']=[]
      for x in s.get('n_',[]):s['v'].append(dict(c=x[0],s=x[1],kd=x[2],n=x[3],d=x[4],w=list(x[5]) if x[5] else None,j=x[6] if len(x)>6 else '',x=x[7] if len(x)>7 else None,r=['n'],k=.4,new=1))
  o=[a for q in Z for s in q['s'] for a in s['v']];left=[];pl0=[]
  for a in sorted(S,key=lambda q:q['k']):
    b=next((b for b in o if same(a,b)),None)
    if b:
      if a['s']==1 and b['s']!=1 and not b.get('new'):b['s']=1
      if b.get('new') and a['k']==0 and b['r']==['n']:b['r']=a['r'];b['s']=min(b['s'],a['s']) if a['s']==1 else b['s']
      elif b.get('new') and a['r'][0]=='g' and b['r']==['n']:b['g']=a['r'][1:]
      continue
    o.append(a);pl0.append(a)
  for a in pl0:
    hit=None
    for q in Z:
      for s in q['s']:
        if a['r'][0]=='p' and a['r'][1] in s.get('pl',()) or a['r'][0]=='p' and a['r'][1] in s.get('pb',()) and 40<a['w'][0]<140 or a['w'] and s.get('p') and any(pin(p,*a['w'][:2]) for p in s['p']):hit=s;break
      if hit:break
    if not hit and a['r'][0]=='g':
      T={'우메다 공중정원':('ume',1),'한신백화점 이카야키':('ume',0),'해유관 수족관 · 덴포잔 관람차':None,'나라 사슴공원':('far',3),'후시미 이나리 (붉은 문 길)':('kyo',12),'금각사':('kyo',12),'아라시야마 대나무 숲':('kyo',12)}.get(a['n'],0)
      if T:hit=next(q for q in Z if q['k']==T[0])['s'][T[1]]
    if hit and not any(re.search(x,a['n']) for x in hit.get('no',())):hit['v'].append(a)
    elif not hit:left.append(a)
  zn=[]
  for q in Z:
    Q=dict(k=q['k'],n=q['n'],ic=q['ic'],h=q['h'],s=[])
    if q.get('off'):Q['off']=1
    for s in q['s']:
      v=[]
      for a in s['v']:
        m=None
        if a['w'] and a['s'] in(2,3):
          e=dist(a['w'],W);m=0 if e<45 else round(e*1.28/70+.3) if e<1900 else None
        a['m']=m
      O={'s':0,'p':1,'e':2,'b':3}
      for a in sorted(s['v'],key=lambda a:(O[a['c']],{1:0,2:1,3:2,0:3,9:4}[a['s']],a['m'] if a['m'] is not None else 99)):
        k=a.get('kd') or kd(a['c'],a['n'],a['d'],a.get('z',''))
        x=dict(c=a['c'],s=a['s'],k=k)
        if a['m'] is not None:x['m']=a['m']
        if a['r'][0]=='n':
          x.update(n=a['n'],d=a['d'],j=a['j'])
          if a['w']:x['w']=a['w']
          if a.get('g'):x['g']=a['g']
          if a.get('x'):x['x']=a['x']
        else:x['r']=a['r'];(a.get('new') or a.get('rn')) and x.update(n=a['n'])
        v.append(x)
      w=[a['w'] for a in s['v'] if a['w']]
      b=[round(f(p[i] for p in w)) for f,i in((min,0),(min,1),(max,0),(max,1))] if w else None
      e=dict(n=s['n'],t=s['t'],v=v)
      for f in('pk','off','nf'):
        if s.get(f):e[f]=s[f]
      if s.get('p'):e['p']=[[round(c) for pt in p for c in pt] for p in s['p']]
      if b:e['b']=b
      Q['s'].append(e)
    zn.append(Q)
  import over_d as OV;G['zn']=OV.add(zn);G['rv']=[list(r) for r in OV.RV]
  if not quiet:
    n=0
    for q in Z:
      print('=====',q['n'],sum(len(s['v']) for s in q['s']))
      for s in q['s']:
        n+=len(s['v']);print('--',s['n'],{c:sum(a['c']==c for a in s['v']) for c in 'speb'})
        for a in s['v']:print('     ',a['c'],a['s'],a.get('m'),a.get('kd') or kd(a['c'],a['n'],a['d'],a.get('z','')) or '???','|',a['n'],'|',a['d'][:30],'|',a['r'])
    print('모두',n,'남은 것',len(left));
    for a in left:print('   ',a['c'],a['n'],a['w'],a['r'])
  return zn
if __name__=='__main__':
  G=json.load(open(D+'guide.json'));build(G,0);print(len(json.dumps(G['zn'],ensure_ascii=False,separators=(',',':')).encode())//1024,'KB')
