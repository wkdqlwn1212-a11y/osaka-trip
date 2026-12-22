import json,glob,sys,re
D='/home/claude/osaka-trip/plan/data/m2/'
W=[w for w in sys.argv[1:] if not w.startswith('@')];BB=[w for w in sys.argv[1:] if w.startswith('@')]
bb=[float(v) for v in BB[0][1:].split(',')] if BB else None  # @x0,x1,z0,z1
for f in glob.glob(D+'[-0-9]*_*.json'):
  a,b=map(int,f.split('/')[-1][:-5].split('_'));j=json.load(open(f))
  for t,L in(('p',j.get('p',[])),('n',j.get('n',[]))):
    for p in L:
      ja=(p[4] or p[3]) if t=='p' else (p[3] or p[2]);ko=p[3] if t=='p' else p[2];x,z=a*1000+p[0],b*1000+p[1]
      if bb and not(bb[0]<=x<=bb[1] and bb[2]<=z<=bb[3]):continue
      if not W or any(w.lower() in ja.lower() or w in ko for w in W):print(t,ja,'|',ko,'|',p[5] if t=='p' else 'bld %s'%p[4],'|',(p[6][:30] if t=='p' else ''),'|',round(x,1),round(z,1),'|',f'{34.67-z/110950:.5f},{135.5+x/91553:.5f}',p[7:] if t=='p' else '')
