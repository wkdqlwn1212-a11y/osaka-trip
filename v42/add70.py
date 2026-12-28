# 1/7 다시 짜기(12/28): 택시 → 다이마루, 상점가 → 돈키 미도스지점 → 에비스바시, 호젠지 → 하리주 그릴 → 패밀리마트 → 택시 타는 곳
import json,sys,rt3,turns
exec(open('add61.py').read().split("A=json.load(open('plans43.json'))")[0].replace("rt3.G('ky_*')","rt3.G('os_*')"))
PL=json.load(open('pl3.json'))
PL['DONK']=[-18,80,'돈키호테 도톤보리 미도스지점'];PL.pop('DAIKI',0);PL.pop('FAM_D',0);PL['HARI']=[45,165,'하리주 그릴'];PL['FAM_E']=[109,152,'패밀리마트 (에비스바시 옆)']
json.dump(PL,open('pl3.json','w'),ensure_ascii=False)
e=lambda k,i:tuple(RW['legs'][k]['p'][i][:2]);q=lambda k:tuple(PL[k][:2])
for k,P,en in[('v_arcade_donk',[e('v_lv_arcade',-1),q('DONK')],'돈키호테 미도스지점'),('v_donk_dot',[q('DONK'),e('v_dot_daruma',0)],'에비스바시 다리'),('v_hozenji_hari',[e('v_daruma_hozenji',-1),q('HARI')],'하리주 그릴'),('v_hari_fame',[q('HARI'),q('FAM_E')],'패밀리마트'),('v_fame_tx',[q('FAM_E'),e('vt_dot_tx_hotel',0)],'택시 타는 곳')]:
  r=G.path(P);put(k,r['p'],turns.turns(r['p'],r['w'],G.W,end=en))
r=G.path([e('vt_ote_norin',0),(44,-330)],1,{'noend':1});P=smooth(r['p'],1.1,10);n=round(cum(P)[-1]);o={'m':'bus','len':n,'p':P,'min':15};L['vt_ote_dai']=o;RW['legs']['vt_ote_dai']=o;print('택시',n,P[0],P[-1])
if '-w' in sys.argv:
  json.dump(R,open(D+'routes.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(T,open(D+'turns.json','w'),ensure_ascii=False,separators=(',',':'))
  json.dump(RW,open('routes_raw.json','w'),ensure_ascii=False);json.dump(TN,open('tu_new.json','w'),ensure_ascii=False)
