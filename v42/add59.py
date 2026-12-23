# 1/8: 지온인 삼문 위층(2027-01-08~28 특별공개, 15:30 접수 끝)을 낮에 넣는 길
import json,sys,rt3,turns
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs'];S=R['S']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));GK=rt3.G('ky_*');PL=json.load(open('pl3.json'));A=json.load(open('plans43.json'))['N']['A']['places']
pt=lambda k:tuple((PL.get(k) or A.get(k) or S[k])[:2])
def put(k,P,t):
  P=smooth(P,1.1,8);C=cum(P);s0=0;n=round(C[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,C,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',round(n/70,1),'분');[print('    ',q[0],q[1],q[2]) for q in t]
for k in('YASAKA_T','KODAI','CHION','YSK','HANAMI','KENNIN','ISHIBE','TATSUMI','GSJ','EBISU_K'):print(k,pt(k))
for k,P,e in[('k8_kumo_tower',[pt('KUMONOCHA'),pt('YASAKA_T')],'야사카탑'),('k8_tower_ninen',[pt('YASAKA_T'),pt('NINEN')],'니넨자카'),
 ('k8_kbis_chion',[pt('KBIS'),pt('CHION')],'지온인 삼문'),('k8_chion_kennin',[pt('CHION'),pt('KENNIN')],'겐닌지'),
 ('k8_ishibe_ysk',[pt('ISHIBE'),pt('YSK')],'야사카 신사')]:
  r=GK.path(P);put(k,r['p'],turns.turns(r['p'],r['w'],GK.W,end=e))
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False)
