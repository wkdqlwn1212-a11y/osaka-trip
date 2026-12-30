# 올라간 앱에서 권역 지도를 실제로 눌러 보기: 찾기 → 오사카 전체 → 권역 → 구역 → 명소 → 뒤로, 하루 화면도 그대로인지
import asyncio,os
from playwright.async_api import async_playwright
U='https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/map2d.html'
async def main():
  async with async_playwright() as p:
    px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    b=await p.chromium.launch(args=['--no-sandbox'],proxy={'server':px} if px else None)
    c=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True,service_workers='block')
    pg=await c.new_page();bad=[];pg.on('pageerror',lambda e:bad.append(str(e)[:160]));out=[];F=[]
    async def st(n,w=1.5):
        await asyncio.sleep(w);out.append((n,await pg.evaluate("location.hash"),(await pg.evaluate("((document.querySelector('#ph')||{}).innerText+' ▸ '+document.querySelector('#ct').innerText).replace(/\\s+/g,' ')"))[:100]));f=f'/tmp/ph/N{len(F)}.png';await pg.screenshot(path=f);F.append(f)
    await pg.goto(U+'#find');await st('찾기',7)
    await pg.locator('.atb').tap();await st('오사카 전체',4)
    await pg.locator('.atr[data-rt="z/a3"]').tap();await st('미나미',3)
    await pg.locator('[data-zh="2"]').tap();await st('도톤보리',3)
    await pg.locator('[data-zi]').nth(1).tap();await st('명소',3)
    await pg.go_back();await st('뒤로 1');await pg.go_back();await st('뒤로 2')
    await pg.goto(U+'#day2');await st('7일',4)
    for x in out:print(x)
    print('오류',bad);await b.close()
  from PIL import Image
  I=[Image.open(f).convert('RGB') for f in F];S=Image.new('RGB',(sum(i.width for i in I)+8*len(I),I[0].height),'#777');x=0
  for i in I:S.paste(i,(x,0));x+=i.width+8
  S.resize((S.width//2,S.height//2)).save('/tmp/ph/N.png')
asyncio.run(main())
