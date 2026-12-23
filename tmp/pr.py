# 물건 고르기 화면: pr.py [c|w] WxH
import asyncio,sys,json,os
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
OV="""()=>{const vw=innerWidth,o=[];for(const e of document.querySelectorAll('#ct *')){const r=e.getBoundingClientRect();if(!r.width||e.closest('svg'))continue;if(r.right>vw+1&&!e.closest('.chs')&&!e.closest('.kc')&&!e.closest('.h3p')&&!e.closest('.tz'))o.push('밖 '+(e.className||e.tagName)+' '+(e.textContent||'').slice(0,30))}
for(const e of document.querySelectorAll('#ct button,#ct .pgp u'))if(e.scrollWidth>e.clientWidth+2&&e.clientWidth&&getComputedStyle(e).overflowX!=='auto')o.push('넘침 '+(e.textContent||'').slice(0,40));return o.slice(0,8)}"""
async def main():
  eng=sys.argv[1];W,H=map(int,sys.argv[2].split('x'));os.makedirs('/tmp/pr',exist_ok=True)
  async with async_playwright() as p:
    b=await (p.webkit.launch() if eng=='w' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']))
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2 if W<900 else 1,has_touch=W<900,is_mobile=W<900 and eng!='w',locale='ko-KR',reduced_motion='reduce');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]+str(getattr(e,'stack',''))[:300]))
    await pg.goto('https://local/plan/map2d.html#prod');await asyncio.sleep(2)
    n=0
    async def sh(nm,sc=None):
      nonlocal n
      if sc is not None:await pg.evaluate(f"document.querySelector('#ct').scrollTop={sc}")
      await asyncio.sleep(.25);await pg.screenshot(path=f'/tmp/pr/{eng}{W}_{n:02d}_{nm}.png');o=await pg.evaluate(OV);print(nm,o,L);L.clear();n+=1
    await pg.evaluate("setSnap('full')");await sh('L')
    await sh('L2',700)
    for k in 'SFDA':
      await pg.evaluate(f"goProd('{k}');setSnap('full')");await sh(k)
    # 담기
    await pg.evaluate("goProd('S');setSnap('full')")
    for i in (0,3,6):await pg.locator('[data-pgp]').nth(i).click()
    await pg.evaluate("goProd('D')")
    for i in (0,1):await pg.locator('[data-pgp]').nth(i).click()
    await sh('picked');await pg.locator('.pgb').click();await sh('mine')
    await pg.locator('.pgb').click();await pg.locator('#pq').fill('푸딩');await sh('find');await pg.locator('#pq').fill('없는것');await sh('none');await pg.locator('#pq').fill('');await sh('clr')
    await pg.locator('[data-pf="k"]').click();await sh('kansai')
    await pg.locator('.pgn').first.click();await asyncio.sleep(.3);await sh('big');await pg.get_by_text('닫기',exact=True).last.click();await asyncio.sleep(.2)
    await pg.evaluate("location.hash='day3'");await asyncio.sleep(.8)
    i=await pg.evaluate("DY[2].L.findIndex(a=>a.gid==='d3_sev')");await pg.evaluate(f"setSnap('full');pick({i},1)");await asyncio.sleep(.5);await sh('sev')
    await pg.evaluate("document.querySelector('#ct').scrollTop+=520");await sh('sev2')
    await pg.evaluate("setTab('place','shop');kat='plan';render();setSnap('full')");await sh('shop')
    await pg.evaluate("openKat('ar');setSnap('full')");await sh('ar');await pg.evaluate("setSnap('half')");await sh('arh')
    await pg.evaluate("location.hash='buy'");await asyncio.sleep(.8);await sh('buy')
    await b.close()
asyncio.run(main())
