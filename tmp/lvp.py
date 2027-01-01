# 올라간 앱에서: 보내기 쪽 바로 열기 → 한꺼번에(가짜 share) → 크게 → 인터넷 끊고 다시 열기
import asyncio,os
from playwright.async_api import async_playwright
U='https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/map2d.html'
async def main():
  async with async_playwright() as p:
    px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    b=await p.chromium.launch(args=['--no-sandbox'],proxy={'server':px} if px else None)
    c=await b.new_context(viewport={'width':390,'height':700},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='ko-KR',timezone_id='Asia/Seoul')
    await c.add_init_script("window.SH=[];navigator.canShare=o=>!!(o&&o.files&&o.files.length);navigator.share=async o=>{SH.push(o.files.map(f=>f.name+' '+Math.round(f.size/1024)))}")
    pg=await c.new_page();bad=[];pg.on('pageerror',lambda e:bad.append(str(e)[:160]))
    await pg.goto(U+'#help/pk');await asyncio.sleep(7)
    im="[...document.querySelectorAll('.cpg img')].map(i=>i.complete&&i.naturalWidth)"
    await pg.evaluate("document.querySelectorAll('.cpg img').forEach(i=>i.loading='eager')");await asyncio.sleep(2)
    print('쪽',await pg.evaluate("document.querySelector('#ph').innerText.replace(/\\s+/g,' ')"),await pg.evaluate(im))
    await pg.locator('[data-pks="all"]').tap();await asyncio.sleep(1);print('보낸 것',await pg.evaluate('SH'))
    await pg.locator('[data-pkv="6"]').scroll_into_view_if_needed();await pg.locator('[data-pkv="6"]').tap();await asyncio.sleep(3);await pg.screenshot(path='/tmp/u31/lvp.png')
    print('크게',await pg.evaluate("[document.querySelector('#big').className,document.querySelector('#big img').naturalWidth]"))
    await c.set_offline(True);pg2=await c.new_page();await pg2.goto(U+'#help/pk');await asyncio.sleep(5)
    await pg2.evaluate("document.querySelectorAll('.cpg img').forEach(i=>i.loading='eager')");await asyncio.sleep(1.5)
    print('인터넷 없이',await pg2.evaluate(im),'오류',bad);await b.close()
asyncio.run(main())
