# 1/8 저녁 아지노야(난바역 14번 출구) · 1/5 다른 선택 이마이 길 추가. 새 길만 다듬어서 넣어요
import json,math,rt3,turns
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));G=rt3.G('os_*')
GATE=(28,335);E14=(48,231);AJ=(94.2,212.9);TX=(46,166);IM=(248,150);DOT=(123.6,138.7)
m=L['k8_mido_ydb_nmb'];p=m['p'];i=next((i for i,q in enumerate(p) if q[1]>336 and abs(q[0]-28)<8),None)
if i:
  cut=cum(p)[-1];p=p[:i]+[list(GATE)];m['p']=p;m['len']=round(m['len']-(cut-cum(p)[-1]))
  RW['legs']['k8_mido_ydb_nmb']=dict(m)
def put(k,P,t):
  P=smooth(P,1.1,8);S=cum(P);s0=0;n=round(S[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,S,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',' / '.join(q[2] for q in t))
r=G.path([E14,AJ]);t=turns.turns(r['p'],r['w'],G.W,end='아지노야 본점(도톤보리)')
head=[[0,'s','북쪽 개찰구로 나와요 → 지하로 14번 출구까지 100m',28,335,'14番出口'],[106,'k','14번 출구 계단으로 올라가요',48,231,'14番出口']]
put('v_nmb_ajinoya',[GATE,(30,262),E14]+[tuple(q[:2]) for q in r['p'][1:]],head+t[1:])
for k,a,b,e in[('v_ajinoya_dot_tx',AJ,TX,'도톤보리바시 큰길(택시)'),('v_dot_tx_imai',TX,IM,'도톤보리 이마이'),('v_imai_dot',IM,DOT,'에비스바시 다리')]:
  r=G.path([a,b]);put(k,r['p'],turns.turns(r['p'],r['w'],G.W,end=e))
json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False)
