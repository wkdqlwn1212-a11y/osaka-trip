import json,math,sys
import rt3,turns
F='/home/claude/osaka-trip/plan/data/routes.json';R=json.load(open(F));L=R['legs'];S=R['S']
g=lambda la,lo:(round((lo-135.5)*91553,1),round(-(la-34.67)*110950,1))
_P=json.loads(json.loads(open('/tmp/syncwt/state.json').read())['plans']);A={**_P['C']['places'],**_P['B']['places'],**_P['A']['places']}
PL={ # 새 장소 [x,z,이름]
'IMAIYA':(238,-388,'이마이야 본점(신사이바시)'),'NAGA_TX':(205,-528,'나가호리도리 택시 타는 곳'),
'AJINOYA':(94.2,212.9,'아지노야 본점(도톤보리)'),'HIZONO':(-330,-668,'히조노(돈카츠·샤브)'),'HIZ_TX':(-300,-560,'나가호리도리(택시)'),
'U_4D':(*g(34.66613,135.43514),'시네마 4-D 극장'),'U_FLY':(*g(34.66345,135.43054),'플라잉 다이너소어'),'U_NIN':(*g(34.66775,135.43075),'슈퍼 닌텐도 월드 입구'),
'TAKOPA':(-5718,162,'타코파(시티워크 4층 타코야키 층)'),
'LODGE':(-18,-699,'미도스지 롯지(양식)'),'PARCO':(58,-429,'신사이바시 파르코'),'LV':(60.5,-142.4,'루이비통 메종 오사카 미도스지'),
'BIGSTEP':(-102.8,-243.2,'빅스텝'),'ARCADE':(134.6,-133.1,'신사이바시스지 상점가(유니클로 앞)'),
'IMAI':(248,150,'도톤보리 이마이 본점'),'CRUISE':(247.7,95.8,'톤보리 리버크루즈 매표소'),'MEGA_D':(-17.8,80.5,'메가 돈키호테 미도스지점'),
'KYOBG':(2128.6,-2146.9,'교바시구치(택시)'),'KASAGI':(25715,-36409,'가사기야(팥죽·오하기)'),'CALB':(116.7,-295.7,'가루비플러스'),'FUKU':(414.3,487.1,'후쿠타로 본점(오코노미야키)')}
pt=lambda k:tuple(PL[k][:2]) if k in PL else tuple(A[k][:2]) if k in A else tuple(S[k][:2])
G={'os':rt3.G('os_*'),'ky':rt3.G('ky_*')}
WK=[('os','SNS','IMAIYA',{'ug':9,'st':90}),('os','IMAIYA','NAGA_TX',{'ug':9,'st':90}),('os','DOT_TX','AJINOYA',{}),('os','AJINOYA','DOT',{}),
('os','U_GIFT','TAKOPA',{}),('os','TAKOPA','UCI',{}),
('os','LODGE','PARCO',{}),('os','PARCO','POKE_DX',{}),('os','POKE_DX','LV',{}),('os','LV','BIGSTEP',{}),('os','BIGSTEP','SANKAKU',{}),('os','SANKAKU','ORANGE',{}),('os','ORANGE','ARCADE',{}),('os','ARCADE','DOT',{'like':{'心斎橋筋':.7}}),
('os','DOT','IMAI',{'like':{'道頓堀':.7}}),('os','IMAI','CRUISE',{}),('os','CRUISE','HOZENJI',{}),('os','HOZENJI','MEGA_D',{}),('os','NMB','FUKU',{'ug':1.3}),('os','FUKU','TAKA',{}),('os','AJINOYA','DOT',{}),('os','HIZONO','HIZ_TX',{}),('os','DOT','DOT_TX',{}),('ky','TATSUMI','POKE_KYO',{}),('ky','POKE_KYO','GSJ',{}),
('ky','KUMONOCHA','AKOYA',{}),('ky','AKOYA','KASAGI',{}),('ky','KASAGI','NINEN',{}),('ky','GOJO_TX','KIYO',{})]

USJ=[('U_GATE','U_4D'),('U_4D','U_HD'),('U_HD','U_SAIDO'),('U_SAIDO','U_VC'),('U_VC','U_FLY'),('U_FLY','U_NIN'),('U_NIN','U_MK'),('U_MK','U_DK'),('U_DK','U_HP'),('U_HP','U_GRA'),('U_GRA','U_JAWS'),('U_JAWS','U_HP'),('U_HP','U_GIFT'),('UCI','U_GATE')]
TX=[('NAGA_TX','HOTEL'),('KYOBG','LODGE'),('MEGA_D','HOTEL'),('HOTEL','HIZONO'),('HIZ_TX','HOTEL'),('HOTEL','DOT_TX'),('DOT_TX','HOTEL'),('KYB','CALB'),('CALB','HOTEL')]
NM={k:v[2] for k,v in PL.items()}
def fare(m,ky=0):
  a,b,c,d=(900,500,255,100) if ky else (1200,600,231,100)
  return b+max(0,math.ceil((m-a)/c))*d
if __name__=='__main__':
  import usjnav
  TU={}
  for z,a,b,o in WK:
    r=G[z].path([pt(a),pt(b)],0,o);d=math.dist(pt(a),pt(b));k=f'v_{a}_{b}'.lower()
    if not r:print('!! 길 없음',k);continue
    L[k]={'m':'walk','len':r['len'],'p':r['p']};TU[k]=turns.turns(r['p'],r['w'],G[z].W,end=NM.get(b,''));print(k,r['len'],round(d),'⚠' if r['len']>d*1.7+80 else '')
  FIX=[('hotel_ima','os',[pt('HOTEL'),pt('IMA')]),('ima_hotel','os',[pt('IMA'),pt('HOTEL')]),('k8_ysk_hanami','ky',[pt('YSK'),g(35.00374,135.77753),pt('HANAMI')])]
  for k,z,P in FIX:
    r=G[z].path(P);L[k]={'m':'walk','len':r['len'],'p':r['p']};TU[k]=turns.turns(r['p'],r['w'],G[z].W,end='');print('다시',k,r['len'])
  for a,b in USJ:
    if a=='UCI':
      r=G['os'].path([pt(a),pt(b)]);k='v_uci_u_gate';L[k]={'m':'walk','len':r['len'],'p':r['p']};TU[k]=turns.turns(r['p'],r['w'],G['os'].W,end='USJ 정문');print(k,r['len']);continue
    r=usjnav.path(pt(a),pt(b));k=f'v_{a}_{b}'.lower();L[k]=r
    TU[k]=turns.turns(r['p'],[None]*(len(r['p'])-1),[],end=NM.get(b,A.get(b,['','',''])[2]));print(k,r['len'])
  for a,b in TX:
    r=G['os'].path([pt(a),pt(b)],1,{'noend':1});k=f'vt_{a}_{b}'.lower()
    if not r:print('!! 택시',k);continue
    L[k]={'m':'bus','len':r['len'],'p':r['p']};print(k,r['len'],'약',fare(r['len']),'엔')
  R['S']['KIXT']=[-23405.0,26100.0]
  json.dump(R,open(F,'w'),ensure_ascii=False,separators=(',',':'));json.dump(TU,open('tu_new.json','w'),ensure_ascii=False)
  json.dump({k:[round(v[0],1),round(v[1],1),v[2]] for k,v in PL.items()},open('pl3.json','w'),ensure_ascii=False)
