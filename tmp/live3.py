# 올라간 주소를 휴대폰처럼 열어 부탁한 다섯 가지를 진짜로 눌러 보기
import asyncio,os,json
from playwright.async_api import async_playwright
U='https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/map2d.html'
async def main():
  async with async_playwright() as p:
    px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'],**({'proxy':{'server':px}} if px else {}))
    cx=await b.new_context(viewport={'width':360,'height':660},has_touch=True,is_mobile=True,locale='ko-KR',device_scale_factor=2);L=[]
    pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]));V=lambda j:pg.evaluate(j)
    await pg.goto(U,timeout=60000);await asyncio.sleep(5);print('처음',await V("[rtOf(),snap,spO()]"))
    await pg.locator('#ph [data-day="2"]').tap();await asyncio.sleep(1.5);x0=await V("[V.x,V.z].map(Math.round)");await V("$('#ct').scrollTop=150");await asyncio.sleep(2.2);print('1/7 글을 내림',x0,'→',await V("[V.x,V.z].map(Math.round)"),await V("$('#ct .fo').innerText.split('\\n')[0]"),await V("$('#cpt').innerText"))
    await pg.locator('#cpp').tap();await asyncio.sleep(1);print('재생',await V("!!FO.au"));await pg.locator('#cpp').tap()
    await pg.locator('#tb [data-tab=place]').tap();await asyncio.sleep(.8);await pg.locator('#sq').tap();await pg.set_viewport_size({'width':360,'height':360});await asyncio.sleep(.4);await pg.keyboard.insert_text('쟈지');await asyncio.sleep(1);print('찾기',await V("[document.activeElement.id,$('#sq').value,[...document.querySelectorAll('.sr b')].map(e=>e.innerText).slice(0,3)]"))
    await pg.set_viewport_size({'width':360,'height':660});await asyncio.sleep(.4);await V("$('#sq').blur()");await V("rtGo('prod/D')");await asyncio.sleep(.6)
    a=await pg.locator('#ph [data-pkd="화장품"]').bounding_box();await pg.locator('#ph [data-pkd="화장품"]').tap();await asyncio.sleep(.6);c=await pg.locator('#ph [data-pkd="화장품"]').bounding_box();print('돈키 화장품 단추 자리',[round(a['x']),round(a['y'])],'→',[round(c['x']),round(c['y'])],await V("$('#prl h3').innerText"))
    await V("rtGo('sim4')");await asyncio.sleep(2.5);await pg.locator('[data-n3=play]').tap();await asyncio.sleep(4);print('안내 재생',await V("[cdI(),LI.ph,!!AP]"))
    print('오류',L[:4]);await b.close()
asyncio.run(main())
