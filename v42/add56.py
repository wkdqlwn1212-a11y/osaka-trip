# 1/5 나카고 별저, 1/7 다이마루 10층 후키누키(장어), 1/7 뉴베이브(돈까스 선택)
import json,sys,rt3,turns
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));G=rt3.G('os_*');PL=json.load(open('pl3.json'))
PL['NAKAGO']=[208,-452,'나카고 별저(초밥)'];PL['DAI10']=[70.5,-336,'다이마루 10층 후키누키(장어)'];PL['NEWB']=[205,-800,'뉴베이브(돈까스)']
def put(k,P,t):
  P=smooth(P,1.1,8);C=cum(P);s0=0;n=round(C[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,C,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',round(n/70,1),'분');[print('    ',q[0],q[1],q[2]) for q in t]
e=lambda k,i:tuple(L[k]['p'][i][:2]);xy=lambda k:tuple(PL[k][:2])
for k,q,en in[('v_sns_nakago',[e('v_sns_imaiya',0),xy('NAKAGO')],'나카고 별저'),('v_nakago_naga_tx',[xy('NAKAGO'),e('vt_naga_tx_hotel',0)],'나가호리도리(택시)'),
 ('v_cdg_dai10',[e('v_norin_cdg',-1),xy('DAI10')],'다이마루 본관(10층)'),('v_dai10_parco',[xy('DAI10'),e('v_cdg_parco',-1)],'신사이바시 파르코'),
 ('v_norin_newb',[e('v_norin_cdg',0),xy('NEWB')],'뉴베이브(2층)'),('v_newb_cdg',[xy('NEWB'),e('v_norin_cdg',-1)],'꼼데가르송')]:
  r=G.path(q);put(k,r['p'],turns.turns(r['p'],r['w'],G.W,end=en))
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False);json.dump(PL,open('pl3.json','w'),ensure_ascii=False)
