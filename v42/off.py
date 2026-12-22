import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader'])
    cx=await b.new_context(viewport={'width':400,'height':840},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='ko-KR');L=[]
    pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]));pg.on('console',lambda m:m.type=='error' and L.append(m.text[:200]))
    await pg.goto('http://localhost:8099/plan/map2d.html#help');await asyncio.sleep(3)
    await pg.screenshot(path='/tmp/o0.png')
    print(await pg.evaluate("(async()=>{const r=await navigator.serviceWorker.getRegistrations();return r.map(q=>q.scope+' '+(q.active&&q.active.state))})()"))
    await pg.evaluate("document.querySelector('[data-off]').click()");await asyncio.sleep(1.2);await pg.screenshot(path='/tmp/o1.png')
    for _ in range(40):
      await asyncio.sleep(1);r=await pg.evaluate("[OFF.n,OFF.all,OFF.run,OFF.err]")
      if not r[2]:break
    print('저장',r);await pg.screenshot(path='/tmp/o2.png')
    await cx.set_offline(True);await pg.close();pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR2 '+str(e)[:300]))
    await pg.goto('http://localhost:8099/plan/map2d.html#day4');await asyncio.sleep(3);await pg.screenshot(path='/tmp/o3.png')
    print('오프라인',await pg.evaluate("[DY.length,TL.size,[...TL.values()].filter(t=>t.st).length,!!BASE]"))
    await pg.evaluate("setTab('place','find')");await pg.evaluate("doFind('이마이')");await asyncio.sleep(1.5);print(await pg.evaluate("document.querySelector('#fr').innerText.slice(0,120)"))
    print(L[:10])
    from PIL import Image
    im=[Image.open(f'/tmp/o{i}.png') for i in range(4)];o=Image.new('RGB',(sum(x.width for x in im)+24,im[0].height),'#f0f');x=0
    for q in im:o.paste(q,(x,0));x+=q.width+8
    o.save('/tmp/o.png')
asyncio.run(main())
