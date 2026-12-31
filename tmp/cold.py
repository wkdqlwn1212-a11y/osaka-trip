import asyncio
from playwright.async_api import async_playwright
R='/home/claude/osaka-trip/plan/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']);F=[];bad=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:bad.append('404 '+u[19:]);await r.abort()
      else:await r.abort()
    for i,(h,W,H,js) in enumerate([('z/ko',390,844,None),('z/k9/1',390,844,None),('z/ko',390,844,"V.x=22000;V.z=-66000;V.s=.0034;settle();req()"),('z/ko',390,844,"setSnap('peek',1);V.x=20000;V.z=-60000;V.s=.0036;settle();req()"),('z/k1',1280,844,None)]):
      cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1.4,has_touch=W<900,is_mobile=W<900,locale='ko-KR',timezone_id='Asia/Seoul',service_workers='block')
      await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:bad.append(str(e)[:200]))
      await pg.goto('https://local/plan/map2d.html#'+h);await asyncio.sleep(3.6)
      if js:await pg.evaluate(js);await asyncio.sleep(1.6)
      print(h,await pg.evaluate("[location.hash,tab,seg,zk,!!G.ak,(BASE.xs||[]).length,V.s.toFixed(4)]"));f=f'/tmp/u31/cd_{i}.png';await pg.screenshot(path=f);F.append(f);await cx.close()
    print('오류',bad);await b.close()
  from PIL import Image
  I=[Image.open(f).convert('RGB') for f in F];S=Image.new('RGB',(sum(i.width for i in I)+10*len(I),max(i.height for i in I)),'#888');x=0
  for i in I:S.paste(i,(x,0));x+=i.width+10
  S.save('/tmp/u31/cd.png')
asyncio.run(main())
