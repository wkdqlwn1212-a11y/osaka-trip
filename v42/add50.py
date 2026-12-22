# 1/7 다시: 석벽관 · 미라이자 · 오테몬 택시, 상점가 위/아래, 루이비통, 도톤보리 간식 → 호젠지 (배 · 오렌지스트리트 · 아메리카무라 빼기)
import json,math,sys,rt3,turns
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs'];S=R['S']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));G=rt3.G('os_*');PL=json.load(open('pl3.json'));A=json.load(open('plans43.json'))['N']['A']['places']
XZ=lambda la,lo:[round((lo-135.5)*91553,1),round(-(la-34.67)*110950,1)]
PL['ISHI']=XZ(34.68655,135.52678)+['도요토미 석벽관'];PL['MIRAIZA']=XZ(34.68589,135.52648)+['미라이자(기념품 건물)']
PL['ARCN']=[126,-368,'상점가 위쪽(오니츠카 타이거 앞)'];PL['LV']=[66,-142,'루이비통 건물(미도스지)']
pt=lambda k:tuple((PL.get(k) or A.get(k) or S[k])[:2])
def put(k,P,t):
  P=smooth(P,1.1,8);C=cum(P);s0=0;n=round(C[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,C,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',round(n/70,1),'분');[print('    ',q[0],q[1],q[2]) for q in t]
PL['NORIN']=[289,-771,'오사카 농림회관(디자이너 편집숍)'];PL['CDG']=[14,-622,'꼼데가르송 오사카(베이프)']
for k,P,e in[('v_usami_norin',[pt('USAMI'),pt('NORIN')],'오사카 농림회관'),('v_norin_cdg',[pt('NORIN'),pt('CDG')],'꼼데가르송 오사카'),('v_cdg_parco',[pt('CDG'),pt('PARCO')],'신사이바시 파르코')]:
  r=G.path([tuple(q) for q in P]);put(k,r['p'],turns.turns(r['p'],r['w'],G.W,end=e))
PL['FOOT']=[-102.8,-243.2,'빅스텝(키시스포 축구점 3층)']
for k in('v_poke_dx_foot','v_foot_arcn'):
  for q in(L,T,RW['legs'],TN):q.pop(k,None)
for k,P,e in[('v_arcn_foot',[pt('ARCN'),(125,-225),pt('FOOT')],'빅스텝'),('v_foot_lv',[pt('FOOT'),pt('LV')],'루이비통 건물')]:
  r=G.path([tuple(q) for q in P]);put(k,r['p'],turns.turns(r['p'],r['w'],G.W,end=e))
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False);json.dump(PL,open('pl3.json','w'),ensure_ascii=False)
