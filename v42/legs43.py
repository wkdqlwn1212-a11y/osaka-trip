# v43: 바뀐 저녁 식당(니시야·히데조)과 새 저녁 동선의 길
import json,math,sys
import rt3,turns
F='/home/claude/osaka-trip/plan/data/routes.json';R=json.load(open(F));L=R['legs'];S=R['S']
PL={k:tuple(v) for k,v in json.load(open('pl3.json')).items()}
PL.update({'NISHIYA':(225,-415,'니시야 본점(우동 전골)'),'HIDEZO':(366,675,'스시 히데조'),'SANGOKU':(621,88,'삼국정(중식)'),'MEGA_N':(291,604,'메가 돈키호테 난바 센니치마에점')})
pt=lambda k:tuple(PL[k][:2]) if k in PL else tuple(S[k][:2])
G=rt3.G('os_*')
TU=json.load(open('tu_new.json'))
WK=[('SNS','NISHIYA',{'ug':9,'st':90}),('NISHIYA','NAGA_TX',{'ug':9,'st':90}),('DOT','CRUISE',{}),('HOZENJI','HIDEZO',{'ug':9}),('HIDEZO','MEGA_N',{}),('HOZENJI','MEGA_N',{'ug':9}),('CRUISE','SANGOKU',{}),('SANGOKU','HOZENJI',{})]
for a,b,o in WK:
  r=G.path([pt(a),pt(b)],0,o);k=f'v_{a}_{b}'.lower();d=math.dist(pt(a),pt(b))
  if not r:print('!! 길 없음',k);continue
  L[k]={'m':'walk','len':r['len'],'p':r['p']};TU[k]=turns.turns(r['p'],r['w'],G.W,end=PL.get(b,('','',''))[2]);print(k,r['len'],round(d),'⚠' if r['len']>d*1.7+80 else '')
  print('    ',' / '.join(t[2] for t in TU[k]))
r=G.path([pt('POKE_DX'),pt('BIGSTEP')]);L['v_poke_dx_bigstep']={'m':'walk','len':r['len'],'p':r['p']};TU['v_poke_dx_bigstep']=turns.turns(r['p'],r['w'],G.W,end='빅스텝');print('v_poke_dx_bigstep',r['len'],' / '.join(t[2] for t in TU['v_poke_dx_bigstep']))
for a,b in[('MEGA_N','HOTEL')]:
  r=G.path([pt(a),pt(b)],1,{'noend':1});k=f'vt_{a}_{b}'.lower();L[k]={'m':'bus','len':r['len'],'p':r['p']};print(k,r['len'],r['p'][0],r['p'][-1])
json.dump(R,open(F,'w'),ensure_ascii=False,separators=(',',':'));json.dump(TU,open('tu_new.json','w'),ensure_ascii=False)
json.dump({k:[round(v[0],1),round(v[1],1),v[2]] for k,v in PL.items()},open('pl3.json','w'),ensure_ascii=False)
