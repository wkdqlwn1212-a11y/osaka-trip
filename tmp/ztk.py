# 동네 안내 전부: 권역 · 구역 · 명소마다 넘침, 오류, 지도에서 고른 곳이 보이는지
import asyncio,sys,json,re
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
CH=re.search(r"CH='''(.*?)'''",open('/tmp/allp.py').read(),re.S)[1]
MP='''()=>{const h=H-(MOB2()&&!spO()?shB():0),top=(document.querySelector('#hd')||{getBoundingClientRect:()=>({bottom:0})}).getBoundingClientRect().bottom;const on=CUR.filter(c=>c.on),o=[];
 const S=on[0]||null;if(S){const x=(S.x-V.x)*V.s+W/2,y=(S.z-V.z)*V.s+H/2;if(x<10||x>W-10||y<top+8||y>h-8)o.push(['지도 밖',S.t,Math.round(x),Math.round(y),Math.round(top),Math.round(h)])}
 return{o,n:CUR.length,s:+V.s.toFixed(4)}}'''
async def main():
  eng=sys.argv[1];W,H=map(int,sys.argv[2].split('x'));only=sys.argv[3] if len(sys.argv)>3 else ''
  async with async_playwright() as p:
    b=await(p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']) if eng=='c' else p.webkit.launch())
    kw=dict(viewport={'width':W,'height':H},device_scale_factor=1,locale='ko-KR',reduced_motion='reduce')
    if W<900:kw.update(has_touch=True,is_mobile=True)
    cx=await b.new_context(**kw);L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]))
    await pg.goto('https://local/plan/map2d.html#find',wait_until='commit');await asyncio.sleep(2.2);await pg.evaluate("akLd()");await asyncio.sleep(.6)
    RT=await pg.evaluate("G.zn.flatMap(q=>['z/'+q.k,...q.s.flatMap((s,i)=>['z/'+q.k+'/'+i,...s.v.map((x,b)=>'z/'+q.k+'/'+i+'/'+b)])])")
    RT=[r for r in RT if r.startswith('z/'+only)]
    bad=0
    for r in RT:
      await pg.evaluate("(r)=>{rtGo(r)}",r);await asyncio.sleep(.04)
      q=await pg.evaluate(CH,0);m=await pg.evaluate(MP)
      if q['n'] or m['o'] or L:bad+=1;print(r,q['n'],q['o'][:3],m,L[:2]);L.clear()
    print(eng,W,H,len(RT),'곳 문제',bad);await b.close()
asyncio.run(main())
