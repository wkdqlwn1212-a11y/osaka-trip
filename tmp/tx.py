import asyncio,json,sys
from playwright.async_api import async_playwright
R='/home/claude/osaka-trip/plan/'
async def main(hs):
  F=[];bad=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.4,has_touch=True,is_mobile=True,locale='ko-KR',timezone_id='Asia/Seoul',service_workers='block')
    await cx.add_init_script("""(()=>{const D=Date,T=D.parse('2027-01-01T12:00:00+09:00')-D.now();class N extends D{constructor(...a){a.length?super(...a):super(D.now()+T)}static now(){return D.now()+T}}window.Date=N})()""")
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:bad.append(str(e)[:200]))
    await pg.goto('https://local/plan/map2d.html');await asyncio.sleep(4)
    for i,h in enumerate(hs):
      if h!='-':await pg.evaluate(f"rtGo('{h}')");await asyncio.sleep(1.6)
      f=f'/tmp/u31/tx_{i}.png';await pg.screenshot(path=f);F.append(f);print(h,await pg.evaluate("(document.querySelector('#ct')||document.body).innerText.replace(/\\s+/g,' ').slice(0,900)"))
    print('오류',bad);await b.close()
  from PIL import Image
  I=[Image.open(f).convert('RGB') for f in F];S=Image.new('RGB',(sum(i.width for i in I)+10*len(I),I[0].height),'#888');x=0
  for i in I:S.paste(i,(x,0));x+=i.width+10
  S.save('/tmp/u31/tx.png')
asyncio.run(main(sys.argv[1:]))
