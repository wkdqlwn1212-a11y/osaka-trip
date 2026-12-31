# 올라간 앱: 첫 화면 → 살 것 → 찾기 → 교토 전체 → 권역 → 구역 → 명소 → 뒤로. 저장(서비스 워커)도 확인
import asyncio,os
from playwright.async_api import async_playwright
U='https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/map2d.html'
async def main():
  async with async_playwright() as p:
    px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    b=await p.chromium.launch(args=['--no-sandbox'],proxy={'server':px} if px else None)
    c=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='ko-KR',timezone_id='Asia/Seoul')
    pg=await c.new_page();bad=[];pg.on('pageerror',lambda e:bad.append(str(e)[:160]));out=[];F=[]
    async def st(n,w=1.5):
        await asyncio.sleep(w);out.append((n,await pg.evaluate("location.hash"),(await pg.evaluate("((document.querySelector('#ph')||{}).innerText+' ▸ '+document.querySelector('#ct').innerText).replace(/\\s+/g,' ')"))[:110]));f=f'/tmp/u31/lv_{len(F)}.png';await pg.screenshot(path=f);F.append(f)
    await pg.goto(U);await st('첫 화면',7)
    await pg.locator('[data-rt="prod/C"]').first.tap();await st('살 것',3)
    await pg.locator('[data-tab="place"]').tap();await st('찾기',3)
    await pg.evaluate("rtGo('find')");await st('찾기',2)
    await pg.locator('.atb[data-rt="z/ko"]').tap();await st('교토 전체',4)
    await pg.locator('.atr[data-rt="z/k1"]').tap();await st('히가시야마',3)
    await pg.locator('[data-zh="1"]').tap();await st('기온',3)
    await pg.locator('[data-zi]').nth(2).tap();await st('명소',3)
    await pg.go_back();await st('뒤로 1');await pg.go_back();await st('뒤로 2')
    await pg.evaluate("rtGo('z/k9/1/0')");await st('이네',4)
    sw=await pg.evaluate("(async()=>{const r=await navigator.serviceWorker.getRegistration();const o=[];for(const k of await caches.keys()){const c=await caches.open(k);o.push(k+':'+(await c.keys()).length+((await c.match('data/ak.json'))?' ak':'')+((await c.match('data/m2/bk1.json'))?' bk1':''))}return[!!(r&&r.active),o]})()")
    for x in out:print(x)
    print('저장',sw,'오류',bad)
    await c.set_offline(True);await pg.goto(U+'#z/k1/1');await st('인터넷 없이',5);print(out[-1],'오류',bad);await b.close()
  from PIL import Image
  I=[Image.open(f).convert('RGB') for f in F];S=Image.new('RGB',(sum(i.width for i in I)+8*len(I),I[0].height),'#777');x=0
  for i in I:S.paste(i,(x,0));x+=i.width+8
  S.resize((S.width//2,S.height//2)).save('/tmp/u31/lv.png')
asyncio.run(main())
