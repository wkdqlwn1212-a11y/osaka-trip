# 올라간 앱: 첫날 신사이바시와 볼 것 사진을 실제 누르는 차례대로
import asyncio,os
from playwright.async_api import async_playwright
U='https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/map2d.html'
async def main():
  I=[]
  async with async_playwright() as p:
    px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'],**({'proxy':{'server':px}} if px else {}))
    cx=await b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True,locale='ko-KR',device_scale_factor=1.5);L=[]
    pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]))
    async def sh(w=2.8):
      await asyncio.sleep(w);f=f'/tmp/ls2_{len(I)}.png';await pg.screenshot(path=f);I.append(f)
    await pg.goto(U,timeout=60000);await asyncio.sleep(4)
    await pg.locator('#ph [data-day="0"]').first.tap();await sh(3)
    await pg.locator('#ct .plc[data-rt="p/sns/o"]').tap();await sh(1.2);await sh(3.2)
    await pg.locator('#hd [data-bk]').tap();await asyncio.sleep(1)
    await pg.locator('#ph [data-day="3"]').tap();await asyncio.sleep(1.5)
    await pg.locator('#ct .plc[data-rt="p/kiy/o"]').scroll_into_view_if_needed();await pg.locator('#ct .plc[data-rt="p/kiy/o"]').tap();await sh(4)
    await pg.locator('.tps [data-pt="s"]').tap();await asyncio.sleep(1);await pg.locator('#ct [data-io]').nth(6).tap();await sh(3)
    print(L);await b.close()
  from PIL import Image
  S=Image.new('RGB',(len(I)*398,760),'#888')
  for i,f in enumerate(I):S.paste(Image.open(f).convert('RGB').resize((390,760)),(i*398,0))
  S.save('/tmp/ls2.png');print(S.size)
asyncio.run(main())
