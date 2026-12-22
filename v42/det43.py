# 우리가 걷는 길에서 몇 분 돌아가나 (70m = 1분)
import json,rt3,sys
G=rt3.G('os_*');st=json.load(open('plans43.json'))['N']['A']['places']
R=json.load(open('/home/claude/osaka-trip/plan/data/routes.json'))
def L(a,b):
  r=G.path([tuple(a),tuple(b)]);return r['len'] if isinstance(r,dict) else r[0]
if __name__=='__main__':
  print(type(R),list(R.keys())[:6]);LG=R.get('legs') or R
  for k in ('v_sns_nishiya','v_nishiya_naga_tx','v_lodge_parco','v_orange_arcade','v_arcade_dot','v_dot_cruise','v_cruise_hozenji','v_hozenji_hidezo','v_hidezo_mega_n','v_nmb_fuku','v_fuku_taka','v_sankaku_orange','v_poke_dx_bigstep'):
    q=LG.get(k)
    if q is None:print(k,'없음');continue
    p=q.get('p') if isinstance(q,dict) else q
    print(k,(q.get('len') if isinstance(q,dict) else ''),[round(c) for c in p[0][:2]],[round(c) for c in p[-1][:2]],len(p))
def det(a,b,c):
  x=L(a,c);y=L(c,b);z=L(a,b);return round(x),round(y),round(z),round(x+y-z)
