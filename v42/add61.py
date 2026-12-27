# 1/8 확정안(12/27): 다이코쿠초 → 요도야바시 → 기온시조, 겐닌지 → 점심 → 택시 → 청수사, 저녁은 교토
import json,sys,rt3,turns,math
from smoothlib import *
D='/home/claude/osaka-trip/plan/data/';R=json.load(open(D+'routes.json'));T=json.load(open(D+'turns.json'));L=R['legs'];S=R['S']
RW=json.load(open('routes_raw.json'));TN=json.load(open('tu_new.json'));G=rt3.G('ky_*')
def put(k,P,t):
  P=smooth(P,1.1,8);C=cum(P);s0=0;n=round(C[-1])
  for i,q in enumerate(t):
    if i==0:q[0]=0;q[3],q[4]=round(P[0][0],1),round(P[0][1],1);continue
    if i==len(t)-1:q[0]=n;q[3],q[4]=round(P[-1][0],1),round(P[-1][1],1);continue
    B=project(P,C,q[3],q[4],s0);s0=B[1];q[0]=round(B[1]);q[3],q[4]=round(B[2][0],1),round(B[2][1],1)
  o={'m':'walk','len':n,'p':P};L[k]=o;RW['legs'][k]=o;T[k]=t;TN[k]=t;print(k,n,'m',round(n/70,1),'분');[print('    ',q[0],q[1],q[2]) for q in t]
A=json.load(open('plans43.json'))['N']['A']['places'];e=lambda k,i:tuple(RW['legs'][k]['p'][i][:2]);pt=lambda k:tuple((A.get(k) or S[k])[:2])
PL=json.load(open('pl3.json'));PL['SHIGURE']=[25574.4,-37147,'점심 후보: 교료리 시구레'];PL['SHI_TX']=[25420,-37085,'히가시오지 큰길(택시)'];PL['KAMO']=[24868,-37024,'가모강 (시조오하시)'];PL['KAWA']=[24945,-37095,'저녁 후보: 교노 가와바타']
json.dump(PL,open('pl3.json','w'),ensure_ascii=False)
KEN=e('k8_kennin_yasui',0);HAN=e('k8_ysk_hanami',-1);TAT=e('tatsumi_gsj',0);TSU=e('k8_ysk_tsu',-1);GS=pt('GSJ');q=lambda k:tuple(PL[k][:2])
for k,P,en in[('k9_gsj_kennin',[GS,KEN],'겐닌지'),('k9_kennin_shigure',[KEN,q('SHIGURE')],'시구레'),('k9_shigure_tx',[q('SHIGURE'),q('SHI_TX')],'택시 타는 큰길'),('k9_hanami_tsu',[HAN,TSU],'쓰지리'),('k9_tsu_tatsumi',[TSU,TAT],'다쓰미바시'),
 ('k9_tatsumi_kamo',[TAT,q('KAMO')],'시조오하시'),('k9_kamo_kawa',[q('KAMO'),q('KAWA')],'저녁 먹을 집'),('k9_kawa_gsj',[q('KAWA'),GS],'기온시조역')]:
  r=G.path(P);put(k,r['p'],turns.turns(r['p'],r['w'],G.W,end=en))
def rev(k,os,m,dst):
  P=[];n=0
  for o in os:
    w=RW['legs'][o];P+=[list(p) for p in w['p'][::-1]];n+=w['len']
  x=dict(RW['legs'][os[0]]);x['p']=P;x['len']=n;x['min']=m;L[k]=x;RW['legs'][k]=x;print(k,n,P[0],P[-1])
rev('keihan_ydb_gsj',['keihan_gsj_ydb'],48,0)
rev('mido_dai_ydb',['mido_nmb_dai','k8_mido_ydb_nmb'],8,0)
r=G.path([q('SHI_TX'),e('taxi_kyo_gojo',-1)],1,{'noend':1});P=smooth(r['p'],1.1,10);n=round(cum(P)[-1]);o={'m':'bus','len':n,'p':P,'min':8};L['vt_shi_gojo']=o;RW['legs']['vt_shi_gojo']=o;print('택시',n,P[0],P[-1])
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False)
