# 올라간 앱에서 실제로 눌러 보기: 첫 화면 → 하루 → 장소 한 장 → 전부 → 뒤로, 브리핑, 도움, 찾기
import asyncio,os
from playwright.async_api import async_playwright
U='https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/map2d.html'
async def main():
  async with async_playwright() as p:
    px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    b=await p.chromium.launch(args=['--no-sandbox'],proxy={'server':px} if px else None)
    c=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True,service_workers='block')
    pg=await c.new_page();bad=[];pg.on('pageerror',lambda e:bad.append(str(e)[:160]))
    out=[]
    async def st(n,w=.9):
        await asyncio.sleep(w);out.append((n,await pg.evaluate("location.hash"),await pg.evaluate("(document.querySelector('#big')&&!document.querySelector('#big').hidden?document.querySelector('#big'):document.querySelector('#rt')||document.body).innerText.replace(/\\s+/g,' ').slice(0,90)")))
    await pg.goto(U);await st('첫 화면',7);await pg.screenshot(path='/tmp/ph/M1.png')
    await pg.locator('.dyx[data-day="3"]').first.tap();await st('8일',2.5);await pg.screenshot(path='/tmp/ph/M2.png')
    await pg.locator('.plc[data-rt="p/san/o"]').first.scroll_into_view_if_needed();await asyncio.sleep(.6);await pg.locator('.plc[data-rt="p/san/o"]').first.tap();await st('산넨자카',2);await pg.screenshot(path='/tmp/ph/M3.png')
    await pg.go_back();await st('뒤로 1');await pg.go_back();await st('뒤로 2')
    await pg.goto(U+'#p/san/e');await st('먹을 것 전부',4);await pg.screenshot(path='/tmp/ph/M4.png')
    await pg.goto(U+'#brief/3');await st('브리핑',4);await pg.screenshot(path='/tmp/ph/M5.png')
    for x in out:print(x)
    print('오류',bad);await b.close()
  from PIL import Image
  I=[Image.open(f'/tmp/ph/M{i}.png') for i in(1,2,3,4,5)];S=Image.new('RGB',(sum(i.width for i in I)+32,I[0].height),'#777');x=0
  for i in I:S.paste(i,(x,0));x+=i.width+8
  S.resize((S.width//2,S.height//2)).save('/tmp/ph/M.png')
asyncio.run(main())
