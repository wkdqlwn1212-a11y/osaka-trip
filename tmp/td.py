# 준비할 것: 고친 항목들을 펼쳐서 사진 찍기
import asyncio
from playwright.async_api import async_playwright
R='/home/claude/osaka-trip/plan/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:await r.abort()
      else:await r.abort()
    cx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='ko-KR',timezone_id='Asia/Seoul',service_workers='block')
    await cx.add_init_script("const D=Date,T0=new D('2027-01-01T19:00:00+09:00').getTime(),S0=D.now();Date=class extends D{constructor(...a){a.length?super(...a):super(T0+D.now()-S0)}static now(){return T0+D.now()-S0}}")
    await cx.route('**/*',rt);pg=await cx.new_page();await pg.goto('https://local/plan/map2d.html#help/todo');await asyncio.sleep(2.5)
    print((await pg.evaluate("document.querySelector('#ct').innerHTML"))[:1500])
    await pg.evaluate("document.querySelectorAll('#ct details').forEach(d=>d.open=true)")
    t=await pg.evaluate("document.querySelector('#ct').innerText");print(len(t));open('/tmp/u31/td.txt','w').write(t)
    await b.close()
asyncio.run(main())
