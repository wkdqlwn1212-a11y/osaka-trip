# 살 것 화면: 눌러 보기 (사람 고르기, 체크, 하루에서 오기, 뒤로, 더 고르기)
import asyncio,json
from playwright.async_api import async_playwright
R='/home/claude/osaka-trip/plan/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']);E=[]
    for W,H in((390,760),(360,640),(1280,800)):
      cx=await b.new_context(viewport={'width':W,'height':H},has_touch=W<500,is_mobile=W<500,locale='ko-KR',timezone_id='Asia/Seoul',service_workers='block')
      async def rt(r):
        u=r.request.url.split('?')[0].split('#')[0]
        if u.startswith('https://local/plan/'):
          try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
          except Exception:await r.abort()
        else:await r.abort()
      await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:E.append(str(e)[:200]))
      await pg.goto('https://local/plan/map2d.html');await asyncio.sleep(3)
      ov="(()=>{const c=document.querySelector('#ct'),w=c.clientWidth;return [...c.querySelectorAll('.bur,.bus>summary,.bum,.cats,.lkb,.ckw,.txs>summary')].filter(e=>e.scrollWidth>e.clientWidth+1||e.getBoundingClientRect().right>c.getBoundingClientRect().right+1).length+' 넘침 / 글자 '+c.innerText.length})()"
      await pg.evaluate("rtGo('day3')");await asyncio.sleep(.5);await pg.evaluate("document.querySelector('[data-bu]').click()");await asyncio.sleep(.6)
      print(W,'하루에서',await pg.evaluate("rtOf()+' '+Math.round(document.querySelector('#bu2').getBoundingClientRect().top-document.querySelector('#ct').getBoundingClientRect().top)"),await pg.evaluate(ov))
      await pg.evaluate("document.querySelector('[data-buw=\"엄마\"]').click()");await asyncio.sleep(.3);print('  엄마',await pg.evaluate("document.querySelectorAll('.bur').length+' '+document.querySelector('.bum').innerText.replace(/\\s+/g,' ')"))
      await pg.evaluate("document.querySelector('[data-buw=\"\"]').click()");await asyncio.sleep(.3)
      n=await pg.evaluate("document.querySelectorAll('.bur .ck').length");await pg.evaluate("document.querySelector('.bur .ck').click()");await asyncio.sleep(.4)
      print('  체크',n,await pg.evaluate("document.querySelector('.bur .ck').getAttribute('aria-pressed')+' '+document.querySelector('.bur').closest('.bus').querySelector('small').innerText"))
      await pg.evaluate("document.querySelector('.bur .jb').click()");await asyncio.sleep(.4);print('  크게',await pg.evaluate("document.querySelector('#big').hidden+' '+document.querySelector('#big').innerText.slice(0,60).replace(/\\n/g,' ')"))
      await pg.evaluate("history.back()");await asyncio.sleep(.5);print('  뒤로',await pg.evaluate("rtOf()+' '+document.querySelector('#big').hidden"))
      for h in('prod/V','prod/H','help/tax','help/todo','prod/C','p/don/b'):
        await pg.evaluate(f"rtGo('{h}')");await asyncio.sleep(.4);print('  ',h,await pg.evaluate("rtOf()"),await pg.evaluate(ov))
      if W==360:await pg.evaluate("rtGo('prod/C')");await asyncio.sleep(.5);await pg.screenshot(path='/tmp/u31/bu360.png')
      if W==1280:await pg.evaluate("rtGo('prod/C')");await asyncio.sleep(.8);await pg.screenshot(path='/tmp/u31/bu1280.png')
      await cx.close()
    print('오류',E);await b.close()
asyncio.run(main())
