# 물건 고르기: prod_cv.txt(편의점) · prod_dk.txt(돈키 · 피부) → G.pr
# 줄: 이름|일본어|값(0이면 매장에서)|메모|표시  (* 추천, n 12월 신상, k 간사이에서만, p 부모님, s 아들들, h 집에 가져가기, x 한국에 못 가져가요)
import hashlib,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
SH=dict(
 L=dict(w='1/5 밤 · 1/6 밤 · 1/8 밤, 공항',h='숙소 앞 로손이에요. 후식과 닭튀김을 잘해요. 12월 26일 로손 누리집 목록에 맞췄어요. 신상은 빨리 사라져요.'),
 S=dict(w='1/7 밤, 1/8 교토',h='난바 가게에 가요. 가게에서 튀긴 카레빵과 치이카와 찐빵이 세븐에만 있어요. 12월 26일 간사이 목록에 맞췄어요.'),
 F=dict(w='1/7 밤, 1/8 교토',h='세븐에서 3분이에요. 닭튀김 파미치키, 수플레 푸딩, 오사카 한정 양말이 유명해요. 12월 26일 간사이 목록에 맞췄어요.'),
 D=dict(w='1/7 밤, 35분',h='약을 살 거면 위층 약 코너부터 가요. 자격 있는 직원이 있을 때만 팔아요. 그다음 1층에서 과자를 담고 3층에서 계산해요. 값은 조금씩 달라요. 액체와 크림은 캐리어에 넣어요.'),
 N=dict(w='편의점 셋과 돈키, 공항',h='이름난 것만 한 번에 모았어요. 줄마다 어디서 파는지 적었고, 담으면 그 가게 장보기 목록에 들어가요.'),
 A=dict(w='1/7 밤 돈키 위층',h='',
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
      if s['k']=='N':assert len(q)==6 and set(q[5])<=set('LSFDK'),(f,n+1,l);wh=q.pop()
      assert len(q)==5,(f,n+1,l)
      i=s['k'].lower()+hashlib.md5(q[1].encode()).hexdigest()[:4];assert i not in ids,(i,l);ids.add(i)
      assert set(q[4])<=set('*nkpshx'),(f,n+1,l)
      k['v'].append([i,q[0],q[1],int(q[2]),q[3],q[4]]+([0,wh] if wh else []))
  # '=일본어' 줄은 다른 가게 목록에 있는 것을 그대로 가져와요(번호가 같아서 담은 표시도 같아요)
  M={v[2]:(v,s['k']) for s in O if s['k']!='N' for k in s['g'] for v in k['v']}
  for s in O:
    for k in s['g']:k['v']=[v if isinstance(v,list) else M[v][0][:6]+[1,M[v][1]] for v in k['v']]
    s['c']=sum(len(k['v']) for k in s['g']);s['u']=sum(not(len(v)>6 and v[6]) for k in s['g'] for v in k['v'])
  return O
P=load()
IX={v[2]:v for s in P for k in s['g'] for v in k['v']}
if __name__=='__main__':
  import json
  for s in P:print(s['k'],s['n'],s['c'],'추천',sum('*' in v[5] for k in s['g'] for v in k['v']),[(k['n'],len(k['v'])) for k in s['g']])
  print(sum(s['u'] for s in P),'개',len(json.dumps(P,ensure_ascii=False).encode())//1024,'KB')
