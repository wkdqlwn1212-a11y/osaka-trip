# 물건 고르기: prod_cv.txt(편의점) · prod_dk.txt(돈키 · 피부) → G.pr
# 줄: 이름|일본어|값(0이면 매장에서)|메모|표시  (* 추천, n 12월 신상, k 간사이에서만, p 부모님, s 아들들, h 집에 가져가기, x 한국에 못 가져가요)
import hashlib,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
SH=dict(
 L=dict(w='1/5 밤 · 1/6 밤 · 1/8 밤, 공항',h='숙소 앞 로손이에요. 후식과 닭튀김을 잘해요. 12월 26일 로손 누리집 목록에 맞췄어요. 신상은 빨리 사라져요.'),
 S=dict(w='1/8 교토',h='1/8 교토에서 들러요. 1/7에는 지나가다 있으면 봐요. 가게에서 튀긴 카레빵과 치이카와 찐빵이 세븐에만 있어요. 12월 26일 간사이 목록에 맞췄어요.'),
 F=dict(w='1/7 밤, 1/8 교토',h='1/7 저녁집에서 1분이에요. 닭튀김 파미치키, 수플레 푸딩, 오사카 한정 양말이 유명해요. 12월 26일 간사이 목록에 맞췄어요.'),
 D=dict(w='1/7 저녁 전, 40분',h='1층 약과 과자, 2층 먹을 것과 생활용품, 3층 화장품 순서로 담고 면세 계산대로 가요. 약은 자격 있는 직원이 있을 때만 팔아서 먼저 사요. 값은 조금씩 달라요. 액체와 크림은 캐리어에 넣어요.'),
 C=dict(w='돈키 · 편의점 · 공항',h='한국보다 싸거나 한국에 없는 것만 골랐어요. 하나씩 다 사면 @T이에요.',
  tip=[['뺀 것','치즈 초콜릿은 1등으로 팔리지만 느끼하다는 말이 있고 값 차이도 작아요. 표고버섯 과자는 딱딱하다는 말이 있어요. 피노는 무거운데 몇천 원만 싸요. 이치란 라면은 돼지고기 국물이라 세관이 걱정돼요. 메구리즘과 자가리코 타코야키맛은 한국에서 사도 값이 비슷해요. 선크림은 겨울이라 안 급해요. 한국 화장품은 한국이 더 싸요'],['5% 쿠폰','술을 빼고 세금 넣어 11,000엔을 넘기면 써요. 우리 목록은 14,800엔쯤이라 700엔쯤 아껴요. 계산하기 전에 쿠폰 화면을 열어 둬요'],['돈 쓰는 선','돈키에서는 넷이 합쳐 20만 원까지만 써요. 목록 말고 끌리는 것은 한 사람에 하나씩만 담아요']],
  ft='순위는 돈키호테 도톤보리 미도스지점이 2025년 3월에 알려 준 것, 돈키 2025년 히트상품 대상, 2026년 상반기 면세 판매 집계예요. 값은 조금씩 달라요.'),
 N=dict(w='편의점 셋과 돈키, 공항',h='이름난 것만 한 번에 모았어요. 줄마다 어디서 파는지 적었고, 담으면 그 가게 장보기 목록에 들어가요.'),
 V=dict(w='1/7 돈키',h='가수 케이윌이 2026년 12월 16일에 올린 돈키호테 영상에서 가져왔어요. 왼쪽 "영상"을 누르면 그 물건이 나오는 장면부터 나와요. 값은 도쿄 긴자점 계산대에 찍힌 값에 세금을 더한 것이라 도톤보리점은 다를 수 있어요.',
  ft='벤자블록 감기약도 샀지만 일본에서 먹으려고 산 것이에요. 한국에는 못 가져와요. 컵 모양 곤약젤리도 안 돼요. 약은 설명서대로 쓰고, 먹는 약이 있으면 약사에게 먼저 물어봐요. 약은 한 사람에 모두 합쳐 6개까지 가져와요.'),
 A=dict(w='1/7 돈키 1층(약)과 3층(화장품)',h='',
  tip=[['먼저','새 제품은 한 번에 하나씩, 사나흘 사이를 두고 써요. 그래야 무엇이 맞고 안 맞는지 알아요'],['빨갛고 아픈 것','크림 하나만 골라 그 자리에만 하루 두세 번 얇게 발라요. 두 개를 섞지 않아요'],['오돌토돌 · 까만 점','짜거나 코팩으로 뜯지 말고 씻는 것을 바꿔요. 효소 세안과 진흙 세안은 일주일에 두세 번만, 다른 날에 써요'],['병원에 갈 때','몇 주를 써도 그대로거나 크고 아픈 것이 여러 개면 한국 피부과에 가요. 좁쌀과 블랙헤드는 병원에서 주는 아다팔렌 · 과산화벤조일이 가장 잘 들어요(일본피부과학회 여드름 진료지침 2023)'],['안 사도 되는 것','테라코트릴(스테로이드라 여드름이 심해질 수 있어요), 도르마이신, 오로나인, 비후나이토'],['가져올 수 있는 만큼','약은 한 사람에 모두 합쳐 6개까지예요']],
  ft='제품 설명서와 진료지침을 보고 고른 것이고 진단은 아니에요. 먹는 약이 있거나 피부가 예민하면 약사나 의사에게 먼저 물어봐요.'))
def load():
  O=[];s=k=None;ids=set()
  for f in('prod_nm.txt','prod_cv.txt','prod_dk.txt'):
    for n,l in enumerate(open(D+f)):
      l=l.rstrip('\n')
      if not l:continue
      if l[0]=='@':
        c,nm=l[1:].split('|');s=dict(k=c,n=nm,**SH[c],g=[]);O.append(s);continue
      if l[0]=='#':
        nm,h=l[1:].split('|');k=dict(n=nm,h=h,v=[]);s['g'].append(k);continue
      if l[0]=='=':k['v'].append(l[1:]);continue
      q=l.split('|');wh=''
      if s['k'] in 'NC':assert len(q)==6 and set(q[5])<=set('LSFDK'),(f,n+1,l);wh=q.pop()
      assert len(q)==5,(f,n+1,l)
      i=s['k'].lower()+hashlib.md5(q[1].encode()).hexdigest()[:4];assert i not in ids,(i,l);ids.add(i)
      assert set(q[4])<=set('*nkpshx'),(f,n+1,l)
      k['v'].append([i,q[0],q[1],int(q[2]),q[3],q[4]]+([0,wh] if wh else []))
  # '=일본어' 줄은 다른 가게 목록에 있는 것을 그대로 가져와요(번호가 같아서 담은 표시도 같아요)
  M={v[2]:(v[:6]+[1,v[7]],0) for s in O if s['k']=='N' for k in s['g'] for v in k['v'] if isinstance(v,list)}
  M.update({v[2]:(v[:6]+[1,'D' if s['k']=='V' else s['k']],0) for s in O if s['k'] not in 'NC' for k in s['g'] for v in k['v'] if isinstance(v,list)})
  def rf(v):
    a,_,b=v.partition('|');r=list(M[a][0]);r[4]=b or r[4];return r
  for s in O:
    for k in s['g']:k['v']=[v if isinstance(v,list) else rf(v) for v in k['v']]
    s['c']=sum(len(k['v']) for k in s['g']);s['u']=sum(not(len(v)>6 and v[6]) for k in s['g'] for v in k['v'])
  c=O[0];t=sum(v[3] for k in c['g'] for v in k['v']);c['h']=c['h'].replace('@T',f'{round(t/100)*100:,}엔, 약 {round(t*8.3/1e4,1):g}만 원');print('꼭 살 것',c['c'],t)
  return O
P=load()
IX={v[2]:v for s in P if s['k']!='C' for k in s['g'] for v in k['v'] if not(s['k']=='V' and len(v)>6 and v[6])}
if __name__=='__main__':
  import json
  for s in P:print(s['k'],s['n'],s['c'],'추천',sum('*' in v[5] for k in s['g'] for v in k['v']),[(k['n'],len(k['v'])) for k in s['g']])
  print(sum(s['u'] for s in P),'개',len(json.dumps(P,ensure_ascii=False).encode())//1024,'KB')
