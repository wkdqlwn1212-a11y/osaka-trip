# 상품 하나하나: 옷 · 신발 · 소품 · 엄마 · 아빠 · 기념품. 사진과 한국 값까지
# goods.txt: "= H" 칸(H 신발 W 옷 O 소품 M 엄마 P 아빠 T 기념품), "- 묶음 | 설명", 그 아래 한 줄에 하나
#   이름 | 일본어 | 엔 | 원(- 한국에 없음, 0 모름) | 표시 | 메모 | 파는 곳 | 장소 열쇠들 | 공식 주소
# 표시: * 추천, m 나, b 동생, j 한국에 없어요, c 많이 싸요, d 사지 마세요
import json,hashlib,os,re
D=os.path.dirname(os.path.abspath(__file__))+'/';RT=8.3
SET=[('H','신발','신사이바시 상점가 · 파르코 · 다이마루','사이즈는 cm로 말해요. 나는 27.0, 동생은 26.5예요. 발볼은 D가 좁고 2E, 4E로 갈수록 넓어요. 상자는 공항에서 면세 확인을 받은 뒤에 접어요.'),
('W','옷','신사이바시 파르코 · 다이마루 · 상점가','큰아들 취향에 맞춰 일본 디자이너 옷부터 골랐어요. 꼭 입어 보고 사요.'),
('O','소품','가방 · 시계 · 문구 · 생활용품','가볍고 안 깨지는 것부터 골랐어요.'),
('M','엄마','엄마가 쓰거나 입을 것','구김 안 가는 옷, 가벼운 가방, 손수건처럼 매일 쓰는 것이에요.'),
('P','아빠','아빠가 쓰거나 입을 것','가벼운 패딩, 걷기 편한 신발, 술과 안주예요. 술은 한 사람 2리터, 400달러까지예요.'),
('T','기념품','관광지마다 거기서 살 것','그 자리에서만 파는 것부터 적었어요.')]
FT='일본 값은 세금을 넣은 값이고, 한국 값은 한국 공식 매장 값이에요(2026년 12월). 100엔을 830원으로 셈했어요. 면세를 받으면 일본 값에서 약 10%가 더 빠져요. 사진은 비슷한 물건일 때도 있어요.'
TIP=dict(H=[['신어 볼 때','"시차쿠 시테모 이이데스카?" 하고 물어요. 양쪽 다 끈을 묶고 신어 봐요. 오니츠카와 패트릭은 좁아요.'],['희귀한 신발','가장 귀한 것은 나이키 앱에서 추첨으로 팔고 일본 안으로만 보내 줘요. 여행 중에 살 수 있는 것은 조던 매장이 예고 없이 다시 푸는 것과 "한정판"에 있는 가게 한정 색이에요.'],['재고','12월 26일 온라인 재고예요. 매장마다 달라요.']],
W=[['겨울 세일','1월 3일부터예요. 적힌 값보다 쌀 수 있고, 세일 값은 끝났을 수도 있어요.']])
def rd():
  A=[];k=g=gh=''
  for i,l in enumerate(open(D+'goods.txt'),1):
    l=l.rstrip('\n')
    if not l.strip() or l[0]=='#':continue
    if l[:2]=='= ':k=l[2:].strip();continue
    if l[:2]=='- ':g,gh=([x.strip() for x in l[2:].split('|')]+[''])[:2];continue
    v=[x.strip() for x in l.split('|')]+['']*9;v[7]=' '.join(k for k in re.split(r'[ ,]+',v[7]) if k!='chi');  # 지온인은 일정에서 뺐어요
    assert v[1] and re.fullmatch(r'\d*',v[2]) and re.fullmatch(r'\d*|-',v[3]),(i,l)
    A.append(dict(k=k,g=g,gh=gh,n=v[0],ja=v[1],y=int(v[2] or 0),w=0 if v[3] in('','-') else int(v[3]),no=v[3]=='-',f=v[4],m=v[5],at=v[6],pl=v[7],u=v[8]))
  return A
def build(o):
  if not os.path.exists(D+'goods.txt'):return
  A=rd();PH=json.load(open(D+'gphoto.json')) if os.path.exists(D+'gphoto.json') else {};PX=o.setdefault('px',{});ids={v[0] for s in o['pr'] for k in s['g'] for v in k['v']}
  for k,n,w,h in SET:
    g=[];seen=set()
    for x in A:
      if x['k']!=k:continue
      i='g'+k.lower()+hashlib.md5((x['ja']+x['n']).encode()).hexdigest()[:5];assert i not in ids,(i,x['n']);ids.add(i)
      q=next((q for q in g if q['n']==x['g']),None)
      if not q:q=dict(n=x['g'],h=x.get('gh',''),v=[]);g.append(q)
      fl=x.get('f','');w0=x.get('w',0);y=x['y']
      if x.get('no') and 'j' not in fl:fl+='j'
      if w0 and y:
        r=(w0-y*RT)/w0
        if r>=.25 and 'c' not in fl:fl+='c'
        if r<=-.03 and 'd' not in fl:fl+='d'
      q['v'].append([i,x['n'],x['ja'],y,x.get('m',''),fl])
      ph=PH.get(x['n']) or PH.get(x['ja']) or [0,0]
      PX[i]=[ph[0],w0,x.get('at',''),x.get('u',''),x.get('pl','')]+([1] if ph[1] else [])
    if g:o['pr'].append(dict(k=k,n=n,w=w,h=h,gp=1,th=1,g=g,ft=FT,**({'tip':TIP[k]} if k in TIP else {}),c=sum(len(q['v']) for q in g),u=sum(len(q['v']) for q in g)))
  # 편의점 · 돈키 물건에도 사진과 한국 값
  K=json.load(open(D+'gprice.json')) if os.path.exists(D+'gprice.json') else {};U=json.load(open(D+'cvurl.json')) if os.path.exists(D+'cvurl.json') else {};XU=json.load(open(D+'exurl.json')) if os.path.exists(D+'exurl.json') else {}
  for s in o['pr']:
    if s.get('gp'):continue
    for q in s['g']:
      for v in q['v']:
        ph=PH.get(v[2]);k=K.get(v[2]);u=next((U[c+'|'+v[2]] for c in(v[7] if len(v)>7 and v[7] else s['k']) if c+'|'+v[2] in U),'') or XU.get(v[2],'')
        if ph or k or u:PX[v[0]]=[ph[0] if ph else 0,(k or [0])[0],'',u,'']+([1] if ph and ph[1] else [])
        if k:
          while len(v)<6:v.append('')
          if len(k)>1 and k[1] and 'j' not in v[5]:v[5]+='j'
          if k[0] and v[3]:
            r=(k[0]-v[3]*RT)/k[0]
            if r>=.25 and 'c' not in v[5]:v[5]+='c'
            if r<=-.03 and 'd' not in v[5]:v[5]+='d'
  for s in o['pr']:
    N=[PX.get(v[0],[0,0,'','']) for q in s['g'] for v in q['v']]
    if not s.get('gp') and(sum(1 for x in N if x[0])>=12 or sum(1 for x in N if x[0] or x[3])>=len(N)*.5):s['th']=1
  C=json.load(open(D+'gcred.json')) if os.path.exists(D+'gcred.json') else {}
  for p in {x[0].split('@')[0] for x in PX.values() if x[0]}:
    if p not in o['pcr']:o['pcr'][p]=C[p]
  print('상품',{s['k']:s['c'] for s in o['pr']},'사진',sum(1 for x in PX.values() if x[0]),'한국 값',sum(1 for x in PX.values() if x[1]),'공식 주소',sum(1 for x in PX.values() if x[3]),'그림 칸',''.join(s['k'] for s in o['pr'] if s.get('th')))
