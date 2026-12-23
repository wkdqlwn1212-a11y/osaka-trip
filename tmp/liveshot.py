# 올라간 주소를 그대로 열어 진짜로 누르며 찍기
import asyncio,os,sys
from playwright.async_api import async_playwright
U='https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/map2d.html'
async def main():
  async with async_playwright() as p:
    px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'],**({'proxy':{'server':px}} if px else {}))
    cx=await b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True,locale='ko-KR',device_scale_factor=1.5);L=[]
    pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]));pg.on('requestfailed',lambda r:L.append('X '+r.url[-60:]));os.makedirs('/tmp/ls',exist_ok=True)
    for f in os.listdir('/tmp/ls'):os.remove('/tmp/ls/'+f)
    n=0
    async def sh(t,w=2.6):
      nonlocal n
      await asyncio.sleep(w);await pg.screenshot(path=f'/tmp/ls/{n:02d}.png');print(n,t,await pg.evaluate("[rtOf(),ROUTES.length,ROUTES.filter(r=>r.on).length,!!WR,!!WK,V.s.toFixed(2)].join(' ')"),L[:3]);L.clear();n+=1
    await pg.goto(U,timeout=60000);await sh('처음',5)
    await pg.locator('#ct .dyg button[data-rt="p/san/o"]').tap();await sh('전체에서 산넨자카')
    await pg.locator('#hd [data-bk]').tap();await sh('뒤로')
    await pg.locator('#ph [data-day="3"]').tap();await sh('1/8')
    await pg.locator('#ct .plc[data-rt="p/ken/o"]').scroll_into_view_if_needed();await sh('겐닌지까지 내림');await pg.locator('#ct .plc[data-rt="p/ken/o"]').tap();await sh('겐닌지 누름')
    await pg.locator('#hd [data-mp]').tap();await sh('지도 크게');await pg.go_back();await sh('뒤로')
    await pg.locator('#hd [data-bk]').tap();await sh('뒤로')
    await pg.locator('#hd [data-mp]').tap();await sh('하루 지도 크게')
    await b.close()
  from PIL import Image
  F=sorted(os.listdir('/tmp/ls'));S=Image.new('RGB',(5*398,2*768),'#888')
  for i,f in enumerate(F[:10]):S.paste(Image.open('/tmp/ls/'+f).convert('RGB').resize((390,760)),((i%5)*398,(i//5)*768))
  S.save('/tmp/ls_sheet.png')
asyncio.run(main())
