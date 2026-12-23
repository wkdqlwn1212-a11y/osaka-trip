# 장소 쪽: 날짜 → 장소 → 순서 · 볼 것 · 먹을 것 · 살 것 · 알아둘 것   (G.pl)
# 한 줄 = dict(n 이름, d 한 줄 설명, v 오른쪽 값, r 1이면 꼭, x 펼치면 나오는 글, j 일본어, w 자리, h 시간·값·층, p 사진, m 시킬 것, l 안에 든 것)
import json
PL=[];I_={};H_={};M_=[];S_=[];G_={};E_={}
LL=lambda la,lo:[round((lo-135.5)*91553,1),round(-(la-34.67)*110950,1)]
def T(n,d='',v='',r=1,x=(),j='',w=None,h='',p='',m=None,l=None,g=''):
  o=dict(n=n)
  for k,q in dict(d=d,v=v,x=[x] if isinstance(x,str) else list(x),j=j,w=w,h=h,p=p,m=m,l=l,g=g).items():
    if q:o[k]=q
  if r:o['r']=1
  return o
def gr(h,i,t='',f=0):return dict({k:v for k,v in dict(h=h,t=t,f=f).items() if v},i=[x for x in i if x])
def ln(h,L,t=''):return dict({k:v for k,v in dict(h=h,t=t).items() if v},l=[list(x) for x in L if x and x[1]])
def sy(L,h='직원에게 보여 줄 말'):return dict(h=h,s=[list(x) for x in L])
def bk(k,h='장보기 목록'):return dict(h=h,b=k)
def lk(*L):return dict(g=[list(x) for x in L])       # [이름, 한 줄, 갈 곳]
def ur(*L):return dict(u=[list(x) for x in L])       # [이름, 주소]
MN=lambda m:f'{m}분' if m else ''
def A(k,name):
  L=[v for v in I_[k]['v'] if v['n'].startswith(name)];assert L,(k,name);return L[0]
def IN(k,name,**kw):
  v=A(k,name);o=dict(n=v['n'],d=v['d'],v=MN(v.get('m')),r=v['r'],x=[v['x2']] if v.get('x2') else [],j=v.get('ja',''),w=[v['x'],v['z']])
  o.update(kw);return T(**o)
def INS(k,t,r=None,skip=()):return[IN(k,v['n']) for v in I_[k]['v'] if v['t'] in t and (r is None or v['r']==r) and not any(v['n'].startswith(s) for s in skip)]
def FL(k,name,**kw):                                  # 층별 줄: 가게 이름 목록을 안에 든 것으로
  v=A(k,name);o=dict(n=v['n'],d=v['d'],v=MN(v.get('m')),r=v['r'],l=[[t.rstrip('*'),1 if t.endswith('*') else 0] for t in v['tn'].split('|')] if v.get('tn') else None);o.update(kw);return T(**o)
def SH(k,must=None,skip=(),only=()):
  s=H_[k];o=[]
  for r in s['b']:
    if must is not None and bool(r[3])!=bool(must) or r[1] in skip or only and r[1] not in only:continue
    o.append(T(r[1],r[2],r[4],r=1 if r[3] else 0,h=r[0],j=r[7] if len(r)>7 and r[7] else '',w=r[6] if len(r)>6 else None))
  return o
def SK(g,skip=(),must=None):
  L=sorted([v for v in S_ if v['c']=='sk' and g in v['g'].split()],key=lambda v:-(v.get('v') or 0))
  return[T(v['n'],v.get('s',''),v.get('y',''),r=1 if v.get('v') else 0,x=v.get('t',''),j=v.get('ja',''),w=v.get('xz'),h=v.get('w','')) for v in L if v['n'] not in skip and (must is None or bool(v.get('v'))==must)]
def ML(g,q_='',skip=(),**kw):
  for m in M_:
    if m['g']!=g or m['n'] in skip or q_ and not m['n'].startswith(q_):continue
    q=G_.get(g,{});e=q.get('eat') if q.get('y')=='eat' or kw.get('menu') else None;kw.pop('menu',0)
    o=dict(n=m['n'],d=m['w'],v=m['y'],r=1,h=f"타베로그 {m['r']:.2f}점" if m['r'] else '',m=e);o.update(kw);return T(**o)
  raise SystemExit(f'밥 없음 {g} {q_}')
def ET(z,name,**kw):
  for v in E_[z]['v']:
    if v['n'].startswith(name):
      o=dict(n=v['n'],d=' · '.join(x for x in(v['c'],v.get('dt')) if x),v=v.get('y',''),r=0,h=' · '.join(x for x in(f"타베로그 {v['r']:.2f}점" if v.get('r') else '',v.get('t','')) if x),x=[x for x in((v['o']+'.') if v.get('o') else '',v.get('why','')) if x],j=v.get('ja',''),w=v.get('xz'));o.update(kw);return T(**o)
  raise SystemExit(f'식당 없음 {z} {name}')
def pl(k,d,n,st,s='',ph='',c='',see=(),eat=(),buy=(),tip=()):
  PL.append(dict({a:b for a,b in dict(s=s,ph=ph,c=c).items() if b},k=k,d=d,n=n,st=st.split(),T=dict(s=list(see),e=list(eat),b=list(buy),t=list(tip))))
HO=[]
def G_HOTEL():return HO[0]['n']+' · '+HO[0]['a'].split('（')[0]+'.'
def out(G,o):
  HO.append(o['hotel'])
  I_.update({q['k']:q for q in o['in']});H_.update({s['k']:s for s in o['shop']});M_.extend(o['meal']);S_.extend(o['st']['p']);G_.update(G);E_.update({a['z']:a for a in o['eat']})
  import pl1,pl2,pl3_,pl4
  for m in(pl1,pl2,pl3_,pl4):m.go()
  for p in PL:
    for t,L in p['T'].items():p['T'][t]=[g for g in L if g and any(g.get(q) for q in('i','l','s','b','g','u'))]
  o['pl']=PL
