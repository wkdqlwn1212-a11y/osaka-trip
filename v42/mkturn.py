# 모든 플랜의 걷는 구간 → 길 안내 문장
import json,math,rt3,turns
R=json.load(open('/home/claude/osaka-trip/plan/data/routes.json'));L=R['legs'];T=json.load(open('tu_new.json'));N=json.load(open('plans43.json'))['N'];DEC=json.load(open('dec43.json'));pl=json.load(open('pl3.json'))
NM={'HOTEL':'숙소','IMA':'JR 이마미야역','OKJ':'오사카조코엔역','CASTLE':'오사카성 천수각','GOZA':'황금배 타는 곳','KYOBG':'교바시구치','UCI':'유니버설시티역','KIYO':'기요미즈데라','KUMONOCHA':'산넨자카 가게들','AKOYA':'아코야차야','NINEN':'니넨자카','YASAKA_T':'야사카탑','KENNIN':'겐닌지','YASUI':'야스이 곤피라구','ISHIBE':'이시베코지','KODAI':'네네노미치','CHION':'지온인 정문','YSK':'야사카 신사','HANAMI':'하나미코지','EBISU_K':'교토 에비스 신사','TATSUMI':'시라카와 다쓰미바시','GSJ':'기온시조역','TAKA':'다카시마야 앞 택시','POKE_DX':'다이마루 본관','DOT':'에비스바시 다리','HOZENJI':'호젠지 요코초','SANKAKU':'삼각공원','ORANGE':'오렌지스트리트','DOT_TX':'미도스지 큰길'}
M={}
use={}
def pr(p,a,b):
  L=math.dist(a,b)**2 or 1;t=max(0,min(1,((p[0]-a[0])*(b[0]-a[0])+(p[1]-a[1])*(b[1]-a[1]))/L));return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def ln(P):return sum(math.dist(a,b) for a,b in zip(P,P[1:]))
def tail(P):
  # 목적지를 지나쳤다가 돌아오는 꼬리 자르기
  E=P[-1]
  for i in range(len(P)-2):
    q=pr(E,P[i],P[i+1]);r=ln([q]+P[i+1:])
    if math.dist(q,E)<=6.5 and 9<r<70:return P[:i+1]+[[round(q[0],1),round(q[1],1)],E]
  return P
def clean(P):
  P=[list(p) for p in P];P=tail(P);P=tail(P[::-1])[::-1];k=1
  while k:
    k=0
    for i in range(1,len(P)-2):
      for j in range(len(P)-2,i+1,-1):
        if math.dist(P[i],P[j])<4 and 14<ln(P[i:j+1])<60:P=P[:i+1]+P[j+1:];k=1;break
      if k:break
  return P
for q in list(N.values())+[dict(days=[o['ops'][1]['ins']['steps'] for D in DEC for o in D['opts'] if o['ops']],places=pl)]:
  for d in q['days']:
    for s in d:
      lg=[l for l in s.get('legs') or [] if l in L]
      for i,l in enumerate(lg):
        if L[l]['m']!='walk':continue
        nm=(NM.get(s.get('at')) or (q['places'].get(s.get('at')) or pl.get(s.get('at')) or ['','',''])[2]) if i==len(lg)-1 else ''
        nx=L[lg[i+1]]['m'] if i<len(lg)-1 else ''
        use.setdefault(l,nm or {'bus':'택시 타는 곳','train':'역 승강장','metro':'역 승강장'}.get(nx,''))
L['ysk_hanami']=dict(L['ysk_hanami'],p=L['k8_ysk_hanami']['p'],len=L['k8_ysk_hanami']['len'])
o={}
for l,nm in use.items():
  if not l.startswith('v_u_'):
    q=clean(L[l]['p'])
    if abs(ln(q)-ln(L[l]['p']))>3:print('꼬리',l,L[l]['len'],'→',round(ln(q)));L[l]['p']=q;L[l]['len']=round(ln(q));T.pop(l,None)
  if l.startswith('v_u_') and l=='v_u_gift_takopa':
    q=clean(L[l]['p'])
    if abs(ln(q)-ln(L[l]['p']))>3:print('꼬리',l,L[l]['len'],'→',round(ln(q)));L[l]['p']=q;L[l]['len']=round(ln(q));T.pop(l,None)
  if l in T and abs(T[l][-1][0]-L[l]['len'])<=4:
    t=T[l]
    if nm:t[-1][2]=nm+' 도착'
    o[l]=t;continue
  P=L[l]['p'];z='ky' if P[0][0]>20000 else 'os'
  if z not in M:g=rt3.G(z+'_*');M[z]=(turns.Match(g),g)
  Q,W=M[z][0](P);o[l]=turns.turns(Q,W,M[z][1].W,end=nm)
for k in o:o[k]=[[t[0],t[1],t[2].replace('..','.')]+[int(t[3]),int(t[4])]+t[5:6] for t in o[k]]
json.dump(o,open('/home/claude/osaka-trip/plan/data/turns.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(R,open('/home/claude/osaka-trip/plan/data/routes.json','w'),ensure_ascii=False,separators=(',',':'))
import os;print(len(o),'구간',os.path.getsize('/home/claude/osaka-trip/plan/data/turns.json')//1024,'KB')
for l in('n_okj_castle','hotel_ima','k8_kiyo_kumonocha','k8_kennin_yasui','ima_hotel','n_goza_kyobg','tatsumi_gsj'):
  print(l,L[l]['len']);[print('    ',t[:3]) for t in o.get(l,[])]
