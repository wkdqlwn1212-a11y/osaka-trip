# 안내 → 장소 쪽 → 뒤로: 진짜로 눌러서 확인. lvback.py [c|w] WxH
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  eng=sys.argv[1];W,H=map(int,sys.argv[2].split('x'));bad=0
  async with async_playwright() as p:
    b=await (p.webkit.launch() if eng=='w' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']))
    cx=await b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=eng=='c' and W<800,locale='ko-KR',reduced_motion='reduce',service_workers='block');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else 'application/json' if u.endswith('json') else None)
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);await cx.add_init_script("window.__m={d:2,m:1130};window.__t=()=>({d:window.__m.d,m:window.__m.m,ds:''})")
    pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]));await pg.goto('https://local/plan/map2d.html');await asyncio.sleep(2)
    st="()=>({h:location.hash,snap,y:Math.round($('#ct').scrollTop),tab,nod:document.body.classList.contains('nod')})"
    async def ck(n,c):
      nonlocal bad;s=await pg.evaluate(st);ok=eval(c,{},s);bad+=not ok;print('OK ' if ok else 'NO ',n,s)
    await ck('처음',"tab=='now' and snap=='peek'" if W<820 else "tab=='now'")
    if W<820:
      await pg.locator('#p3 .cd.cur button[data-n3="up"], #p3 [data-n3="up"]').first.tap() if await pg.locator('#p3 [data-n3="up"]').count() else await pg.evaluate('up3s()');await asyncio.sleep(.6);await ck('펼침',"tab=='now' and snap=='full'")
    await pg.locator('.ltb button').nth(1).scroll_into_view_if_needed();await asyncio.sleep(.2);y0=(await pg.evaluate(st))['y']
    await pg.locator('.ltb button').nth(1).tap();await asyncio.sleep(.6);await ck('먹을 것',"h=='#p/dot/e' and tab=='day'")
    await pg.go_back();await asyncio.sleep(.7);await ck('뒤로 = 안내 그 자리',f"tab=='now' and abs(y-{y0})<6"+(" and snap=='full'" if W<820 else ''))
    await pg.locator('.ltb button').nth(0).tap();await asyncio.sleep(.6);await ck('볼 것',"h=='#p/dot/s'")
    await pg.locator('.bkb').first.tap();await asyncio.sleep(.7);await ck('화살표 = 안내 그 자리',f"tab=='now' and abs(y-{y0})<6"+(" and snap=='full'" if W<820 else ''))
    await pg.locator('#tb [data-tab="day"]').tap();await asyncio.sleep(.6);await ck('일정',"tab=='day'")
    await pg.locator('#tb [data-tab="now"]').tap();await asyncio.sleep(.6);await ck('다시 안내',"tab=='now'")
    print('문제',bad,L[:4]);await b.close()
asyncio.run(main())
