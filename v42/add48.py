# 1/7 점심 우사미테이(고르기: 고시로), 1/5 밤 히데조 들러 예약
import json,math,sys,rt3,turns
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs'];S=R['S']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));G=rt3.G('os_*');PL=json.load(open('pl3.json'));A=json.load(open('plans42.json'))['N']['A']['places']
PL['USAMI']=[212,-884,'우사미테이 마쓰바야(우동)'];PL['KOSHI']=[417.7,-696.5,'돈카츠 고시로'];PL['DARUMA']=[279,130,'다루마 도톤보리점(꼬치튀김)']
pt=lambda k:tuple((PL.get(k) or A.get(k) or S[k])[:2])
def put(k,P,t):
  P=smooth(P,1.1,8);C=cum(P);s0=0;n=round(C[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,C,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',round(n/70,1),'분',' / '.join(q[2] for q in t))
for a,b,e in[('USAMI','PARCO','신사이바시 파르코'),('KOSHI','PARCO','신사이바시 파르코'),('FUKU','HIDEZO','스시 히데조'),('DOT','DARUMA','다루마 도톤보리점'),('DARUMA','CRUISE','톤보리 리버크루즈')]:
  r=G.path([pt(a),pt(b)]);put(f'v_{a}_{b}'.lower(),r['p'],turns.turns(r['p'],r['w'],G.W,end=e))
K0=tuple(L['vt_kyobg_lodge']['p'][0][:2])
for k,a,b in[('vt_kyobg_usami',K0,pt('USAMI')),('vt_kyobg_koshi',K0,pt('KOSHI')),('vt_hidezo_law',pt('HIDEZO'),pt('LAW'))]:
  r=G.path([a,b],1,{'noend':1});P=smooth(r['p'],1.1,10);n=round(cum(P)[-1]);o={'m':'bus','len':n,'p':P};L[k]=o;RW['legs'][k]=o
  print(k,n,'m',round(n/300+5,1),'분',600+100*max(0,-(-(n-1200)//231)),'엔 / 시작에서',round(math.dist(P[0],a)),'끝에서',round(math.dist(P[-1],b)))
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False);json.dump(PL,open('pl3.json','w'),ensure_ascii=False)
