# 올라간 앱에서 실제로 눌러 보기: 브리핑 열고 넘기기, 안내에서 가족에게 할 말, 변수
import asyncio,os
from playwright.async_api import async_playwright
U='https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/map2d.html'
async def main():
  async with async_playwright() as p:
    px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    b=await p.chromium.launch(args=['--no-sandbox'],proxy={'server':px} if px else None)
    c=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True,ignore_https_errors=False,service_workers='block')
    pg=await c.new_page();bad=[];pg.on('pageerror',lambda e:bad.append(str(e)[:160]))
    await pg.goto(U+'#now');await asyncio.sleep(6)
    out=[]
    await pg.locator('.b3[data-rt="brief/0"]').tap();await asyncio.sleep(.8);await pg.screenshot(path='/tmp/ph/L1.png')
    for i in range(3):await pg.locator('#big [data-bf="n"]').tap();await asyncio.sleep(.5)
    out.append(await pg.evaluate("[BF.d,BF.i,document.querySelector('#big h2').textContent]"))
    await pg.locator('#big [data-bigx]').tap();await asyncio.sleep(.6)
    out.append(await pg.evaluate("[$('#big').hidden,location.hash]"))
    await pg.goto(U+'#day2');await asyncio.sleep(4)
    await pg.locator('#cpb').tap();await asyncio.sleep(.8);await pg.screenshot(path='/tmp/ph/L2.png')
    await pg.go_back();await asyncio.sleep(.6)
    await pg.locator('[data-vw="v"]').tap();await asyncio.sleep(.8);await pg.screenshot(path='/tmp/ph/L3.png')
    await pg.evaluate("rtGo('sim2')");await asyncio.sleep(2);await pg.locator('#b3 [data-fmo]').tap();await asyncio.sleep(.8);await pg.screenshot(path='/tmp/ph/L4.png')
    out.append(await pg.evaluate("document.querySelector('#big').innerText.slice(0,160)"));out.append(await pg.evaluate("WD?Object.keys(WD.d).length:'예보 없음'"))
    print(out);print('오류',bad);await b.close()
  from PIL import Image
  I=[Image.open(f'/tmp/ph/L{i}.png') for i in(1,2,3,4)];S=Image.new('RGB',(sum(i.width for i in I)+24,I[0].height),'#777');x=0
  for i in I:S.paste(i,(x,0));x+=i.width+8
  S.save('/tmp/ph/L.png')
asyncio.run(main())
