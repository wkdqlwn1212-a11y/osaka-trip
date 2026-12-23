import asyncio,os,json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy');print('proxy',bool(px))
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'],**({'proxy':{'server':px}} if px else {}))
    cx=await b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True,locale='ko-KR',device_scale_factor=2,ignore_https_errors=False);L=[]
    pg=await cx.new_page();pg.on('pageerror',lambda e:L.append(str(e)[:200]));pg.on('requestfailed',lambda r:L.append('X '+r.url[:120]))
    try:
      await pg.goto('https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/map2d.html',timeout=40000);await asyncio.sleep(5)
      print(await pg.evaluate("JSON.stringify([location.hash,PS.ts,DY.map(d=>d.P.length),G.pl.length,HSS])"));await pg.screenshot(path='/tmp/dn/live.png')
      await pg.evaluate("rtGo('p/chi/s')");await asyncio.sleep(1);await pg.screenshot(path='/tmp/dn/live2.png');print(await pg.evaluate("$('#ph').innerText"))
    except Exception as e:print('ERR',str(e)[:300])
    print(L[:6]);await b.close()
asyncio.run(main())
