# 1/8 (12/27): 교바시에서 게이한 → 기온시조 → 택시, 이시베코지 → 야스이 → 겐닌지 → 에비스 → 하나미코지 → 야사카 신사 → 시라카와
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
ISH=e('k8_ishibe_ysk',0);YAS=e('k8_kennin_yasui',-1);KEN=e('k8_kennin_yasui',0);EBI=e('k8_hanami_ebisu_k',-1);HAN=e('k8_ysk_hanami',-1);YSK=e('k8_ysk_hanami',0);TAT=e('tatsumi_gsj',0);NIN=e('k8_ninen_kbis',0)
ITO=(25757,-36302);KUM=e('k8_kumo_tower',0);TOW=e('k8_kumo_tower',-1)
for k,P,en in[('k8_kumo_ito',[KUM,ITO],'이토큐에몬 찻집'),('k8_ito_tower',[ITO,TOW],'야사카탑'),('k8_ninen_ishibe',[NIN,ISH],'이시베코지'),('k8_ishibe_yasui',[ISH,YAS],'야스이 곤피라구'),('k8_yasui_kennin',[YAS,KEN],'겐닌지'),('k8_kennin_ebisu',[KEN,EBI],'교토 에비스 신사'),
 ('k8_ebisu_hanami',[EBI,HAN],'하나미코지'),('k8_hanami_ysk',[HAN,YSK],'야사카 신사'),('k8_ysk_tatsumi',[YSK,TAT],'다쓰미바시')]:
  r=G.path(P);put(k,r['p'],turns.turns(r['p'],r['w'],G.W,end=en))
for k,o,m in[('loop_ima_kyb','loop_kyb_ima',20),('keihan_kyb_gsj','keihan_gsj_kyb',41)]:
  q=dict(RW['legs'][o]);q['p']=[list(p) for p in q['p'][::-1]];q['min']=m;L[k]=q;RW['legs'][k]=q
# 기온시조역 위 큰길에서 청수사 아래까지 택시
r=G.path([pt('GSJ'),e('taxi_kyo_gojo',-1)],1,{'noend':1});P=smooth(r['p'],1.1,10);n=round(cum(P)[-1]);o={'m':'bus','len':n,'p':P,'min':10};L['vt_gsj_gojo']=o;RW['legs']['vt_gsj_gojo']=o
print('택시',n,'m',P[0],pt('GSJ'),P[-1],e('taxi_kyo_gojo',-1),[ (G.W[w][1]) for w in dict.fromkeys(x for x in r['w'] if x is not None)])
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False)
