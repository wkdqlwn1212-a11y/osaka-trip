# 인터넷 없이 다시 열기 (진짜 서비스 워커)
import asyncio,sys,subprocess,time
from playwright.async_api import async_playwright
async def main():
  sv=subprocess.Popen(['python3','-m','http.server','8123','--directory','/home/claude/osaka-trip'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
  try:
    async with async_playwright() as p:
      b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader'])
      cx=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,locale='ko-KR',reduced_motion='reduce');L=[]
      pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]))
      await pg.goto('http://localhost:8123/plan/map2d.html#sim4');await pg.evaluate("navigator.serviceWorker.ready.then(()=>1)");await asyncio.sleep(3)
      await pg.reload();await asyncio.sleep(2.5)
      await cx.set_offline(True);sv.terminate();time.sleep(.5)
      await pg.reload();await asyncio.sleep(3)
      print(await pg.evaluate("()=>[document.title,tab,location.href,document.querySelector('#ct').innerText.slice(0,200)]"),L);await pg.evaluate('simStart(3);0');await asyncio.sleep(1);print(await pg.evaluate("()=>[LI&&LI.g,document.querySelector('.lc h1').innerText,!!BASE,TL.size]"))
      await pg.evaluate("window.__sx=.02;lvFrom(3,'d4_kiyo');0");await asyncio.sleep(1.5)
      print(await pg.evaluate("()=>[LI.g,document.querySelector('.lc h1').innerText]"));await pg.evaluate("lvAsk('한국 돈으로');0");await asyncio.sleep(1);print(await pg.evaluate("()=>document.querySelector('#lvAn').innerText.replace(/\\n+/g,' / ')"));await pg.evaluate("lvAsk('화장실');0");await asyncio.sleep(5);print((await pg.evaluate("()=>document.querySelector('#lvAn').innerText.replace(/\\n+/g,' / ')"))[:200],L[:3]);await pg.screenshot(path='/tmp/off.png')
  finally:
    sv.terminate()
asyncio.run(main())
