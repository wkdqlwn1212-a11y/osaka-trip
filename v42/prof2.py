import asyncio
from playwright.async_api import async_playwright
R='/home/claude/osaka-trip/plan/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader'])
    cx=await b.new_context(viewport={'width':390,'height':800},device_scale_factor=2,has_touch=True,is_mobile=True)
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if u.startswith('http://local/plan/'):await r.fulfill(path=R+u[18:],content_type='text/html' if u.endswith('html') else 'application/json')
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page()
    await pg.goto('http://local/plan/map2d.html#day3');await asyncio.sleep(2.5)
    print(await pg.evaluate("""async()=>{const T=(n,f)=>{const t=performance.now();for(let i=0;i<n;i++)f();return +((performance.now()-t)/n).toFixed(3)};const o={};o.clus=T(500,()=>clus());o.over=T(100,()=>over(0));o.lay=T(30,()=>lay());
      at(-7,-673,60,{now:1,max:2.6});await new Promise(r=>setTimeout(r,1800));o.clus2=T(500,()=>clus());o.over2=T(100,()=>over(0));o.lay2=T(30,()=>lay());o.LB=LB.length;o.R=ROUTES.length;
      const L=[];for(let i=0;i<120;i++){const t=performance.now();V.x+=3/V.s;tick(performance.now());L.push(performance.now()-t);await new Promise(r=>setTimeout(r,4))}L.sort((a,b)=>a-b);o.tick=[L[60],L[108],L[119]].map(v=>+v.toFixed(1));return JSON.stringify(o)}"""))
asyncio.run(main())
