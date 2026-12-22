import asyncio,sys
from playwright.async_api import async_playwright
R='/home/claude/osaka-trip/plan/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader'])
    for w,h in((390,844),(1180,820)):
      cx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1,is_mobile=w<500,has_touch=True,locale='ko-KR');er=[]
      async def rt(r):
        u=r.request.url.split('?')[0].split('#')[0]
        if u.startswith('http://local/plan/'):await r.fulfill(path=R+u[18:],content_type='text/html' if u.endswith('html') else 'application/json')
        else:await r.abort()
      await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:er.append(str(e)[:200]))
      await pg.goto('http://local/plan/map2d.html#shop');await asyncio.sleep(2.5)
      r=await pg.evaluate("""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),o={k:0,z:0,p:0,noxz:0,nb:0,wide:[],bad:[]};const chk=n=>{const c=document.querySelector('#ct');if(c.scrollWidth>c.clientWidth+2)o.wide.push(n+' '+c.scrollWidth+'>'+c.clientWidth);const m=c.innerText.match(/.{0,20}(undefined|NaN|null|\\[object).{0,20}/);if(m)o.bad.push(n+' '+m[0])};
       for(const k of G.st.k){openKat(k.k,'');await w(40);chk(k.k);o.k++;for(const z of [...document.querySelectorAll('[data-zon]')].map(e=>e.dataset.zon)){document.querySelector('[data-zon="'+z+'"]').click();await w(25);chk(k.k+z);o.z++}
        document.querySelector('[data-zon=""]').click();for(const e of [...document.querySelectorAll('[data-p^="t-"]')].map(e=>e.dataset.p)){const q=document.querySelector('[data-p="'+e+'"]');q.click();o.p++;if(!G.st.p[+e.slice(2)].xz)o.noxz++;await w(4)}chk(k.k+'끝');document.querySelector('[data-kat="plan"]').click();await w(10)}
       for(let d=0;d<5;d++){toDay(d,{now:1});await w(20);for(let i=0;i<DY[d].L.length;i++){sel=i;open=i;render();const L=[...document.querySelectorAll('[data-nb]')].map(e=>e.dataset.nb);chk('일정'+d+'-'+i);for(const n of L){sel=i;open=i;tab='day';render();const q=document.querySelector('[data-nb="'+n+'"]');if(!q){o.bad.push('단추 없음 '+d+i);continue}q.click();o.nb++;await w(3);if(tab!=='place'||seg!=='shop')o.bad.push('안 열림');tab='day'}}}
       return o}""")
      print(w,r,er);await cx.close()
    await b.close()
asyncio.run(main())
