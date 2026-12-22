import asyncio,json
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
    await pg.goto('http://local/plan/map2d.html#day3');await asyncio.sleep(2)
    r=await pg.evaluate("""async()=>{const o={};const j=await (await fetch('data/m2/0_0.json')).text();let t=performance.now();const J=JSON.parse(j);o.json=performance.now()-t;t=performance.now();const q={k:'0_0'};parse(q,J);o.parse=performance.now()-t;
      const run=(x,z,s)=>{const B=mkc();const it=paint(B,x,z,s,Math.ceil(W*MG),Math.ceil(H*MG));const L=[];let r;do{const t=performance.now();r=it.next();L.push(performance.now()-t)}while(!r.done);const t1=performance.now();B.g.getImageData(0,0,1,1);L.push(performance.now()-t1);return{n:L.length,sum:Math.round(L.reduce((a,b)=>a+b)),max:Math.round(Math.max(...L)),flush:Math.round(L[L.length-1]),at:L.indexOf(Math.max(...L))}};
      for(const[k,a]of Object.entries({z26:[120,-250,2.6],z13:[120,-250,1.3],z5:[120,-250,.5],z1:[900,-900,.1],z02:[900,-900,.02]})){run(...a);await new Promise(r=>setTimeout(r,1500));o[k]=run(...a)}
      const t2=performance.now();for(let i=0;i<20;i++){V.x+=1;tick(performance.now())}cv.getContext('2d').getImageData(0,0,1,1);o.frame=(performance.now()-t2)/20;return o}""")
    for k,v in r.items():print(k,v)
asyncio.run(main())
