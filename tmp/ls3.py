# 올라간 앱에서 손가락으로 누르는 차례 그대로: 찾기 → 동네 안내 → 도톤보리 → 구역 → 한 곳 → 갈래 → 일정으로 돌아오기
import asyncio,os
from playwright.async_api import async_playwright
U='https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/map2d.html'
async def main():
  I=[]
  async with async_playwright() as p:
    px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'],**({'proxy':{'server':px}} if px else {}))
    cx=await b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True,locale='ko-KR',device_scale_factor=2);L=[]
    pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]))
    async def sh(w=2.2):
      await asyncio.sleep(w);f=f'/tmp/ls3_{len(I)}.png';await pg.screenshot(path=f);I.append(f)
    await pg.goto(U,timeout=60000);await asyncio.sleep(4)
    await pg.locator('nav button:has-text("찾기"), #tb button:has-text("찾기"), button:has-text("찾기")').last.tap();await sh()
    await pg.locator('#ct [data-rt="z/dot"]').first.tap();await sh(5)
    await pg.locator('#ct [data-zh="2"]').first.tap();await sh(3)
    await pg.locator('#ct [data-zi^="2-"]').nth(1).tap();await sh(3)
    await pg.locator('#ph [data-zf="e"]').tap();await sh(3)
    await pg.locator('button:has-text("일정")').last.tap();await sh(3)
    print(L);await b.close()
  from PIL import Image
  M=[Image.open(f).convert('RGB') for f in I];w,h=M[0].size
  S=Image.new('RGB',(len(I)*(w+6),h),'#666')
  for i,m in enumerate(M):S.paste(m,(i*(w+6),0))
  S.save('/tmp/ph/ls3.png');print(S.size)
asyncio.run(main())
