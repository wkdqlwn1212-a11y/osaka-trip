# 색을 누르면 그 권역 · 구역이 열리는지, 뒤로 가면 돌아오는지
import asyncio,json,sys
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  W,H=390,844
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,has_touch=True,is_mobile=True,locale='ko-KR',reduced_motion='reduce',service_workers='block');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append(str(e)[:300]))
    await pg.goto('https://local/plan/map2d.html#z/oo');await asyncio.sleep(3)
    ok=bad=0
    # 1. 전체 지도에서 면마다: 보이는 면의 이름표 자리를 눌러요
    F=await pg.evaluate("atI().F.map(f=>({k:f.k,x:f.l[0],z:f.l[1]}))")
    for f in F:
      await pg.evaluate("rtGo('z/oo')");await asyncio.sleep(.35)
      q=await pg.evaluate("(f)=>{const x=(f.x-V.x)*V.s+W/2,y=(f.z-V.z)*V.s+H/2,h=H-shB(),t=document.querySelector('#hd').getBoundingClientRect().bottom;return[x,y,x>14&&x<W-14&&y>t+14&&y<h-40&&!(x>W-70&&y>h-70)]}",f)
      if not q[2]:continue
      await pg.touchscreen.tap(q[0],q[1]);await asyncio.sleep(.35)
      h=await pg.evaluate("location.hash");g=h.split('/')[1] if '/' in h else h
      if g=='a'+f['k'][0]:ok+=1
      else:bad+=1;print('전체',f['k'],q[:2],h)
      await pg.evaluate("history.back()");await asyncio.sleep(.25);h=await pg.evaluate("location.hash")
      if h!='#z/oo':bad+=1;print('뒤로',f['k'],h)
    print('전체 지도',ok,bad)
    # 2. 권역마다 구역 면
    ok=bad=0
    for k in '123456789':
      S=await pg.evaluate("(k)=>znQ('a'+k).s.map((s,i)=>({i,u:s.u,x:s.lb?s.lb[0]:null,z:s.lb?s.lb[1]:null,xr:s.xr||0})).filter(s=>!s.xr)",k)
      for s in S:
        await pg.evaluate("(k)=>{rtGo('find');rtGo('z/a'+k)}",k);await asyncio.sleep(.4)
        q=await pg.evaluate("(f)=>{const x=(f.x-V.x)*V.s+W/2,y=(f.z-V.z)*V.s+H/2;return[x,y]}",s)
        await pg.touchscreen.tap(q[0],q[1]);await asyncio.sleep(.5)
        r=await pg.evaluate("[location.hash,zs,document.querySelectorAll('#ct .zs.on').length]")
        if r[1]==s['i'] and r[2]==1:ok+=1
        else:bad+=1;print('구역',k,s,q,r)
    print('구역',ok,bad,'오류',L);await b.close()
asyncio.run(main())
