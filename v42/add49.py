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
SAKU=XZ(34.68523,135.5257);OTE=XZ(34.68507,135.52306);TX=[1875.7,-1839.1]
for k,P,e in[('n_cas_ishi',[pt('CASTLE'),pt('ISHI')],'도요토미 석벽관'),('n_ishi_mira',[pt('ISHI'),pt('MIRAIZA')],'미라이자'),('n_mira_ote',[pt('MIRAIZA'),SAKU,OTE,TX],'택시 타는 곳'),
 ('v_poke_dx_arcn',[pt('POKE_DX'),pt('ARCN')],'신사이바시 상점가'),('v_arcn_lv',[pt('ARCN'),(123,-262),(122,-150),pt('LV')],'루이비통 건물'),('v_lv_arcade',[pt('LV'),pt('ARCADE')],'유니클로 앞'),
 ('v_daruma_hozenji',[pt('DARUMA'),pt('HOZENJI')],'호젠지 요코초'),('v_imai_hozenji',[pt('IMAI'),pt('HOZENJI')],'호젠지 요코초')]:
  if k in('v_imai_hozenji',) and k in L:print('있음',k,L[k]['len']);continue
  pp=[];ww=[]
  for a,b in zip(P,P[1:]):
    r=G.path([tuple(a),tuple(b)])
    if pp:pp+=r['p'][1:]
    else:pp=list(r['p'])
    ww+=list(r['w'])
  put(k,pp,turns.turns(pp,ww,G.W,end=e))
r=G.path([tuple(TX),pt('USAMI')],1,{'noend':1});P=smooth(r['p'],1.1,10);n=round(cum(P)[-1]);o={'m':'bus','len':n,'p':P};L['vt_ote_usami']=o;RW['legs']['vt_ote_usami']=o
print('vt_ote_usami',n,'m',round(n/300+5,1),'분',600+100*max(0,-(-(n-1200)//231)),'엔')
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False);json.dump(PL,open('pl3.json','w'),ensure_ascii=False)
