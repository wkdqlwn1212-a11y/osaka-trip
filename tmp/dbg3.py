import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  W,H=map(int,sys.argv[1].split('x'));init=sys.argv[2]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']);cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,has_touch=W<800,is_mobile=W<800,locale='ko-KR',reduced_motion='reduce',service_workers='block')
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt)
    if init!='-':await cx.add_init_script(init)
    pg=await cx.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:300],str(getattr(e,'stack',''))[:400]))
    await pg.goto('https://local/plan/map2d.html');await asyncio.sleep(2)
    for js in sys.argv[3:]:
      await pg.evaluate(js+';0');await asyncio.sleep(.6);print(js[:60],'|',await pg.evaluate("JSON.stringify([location.hash,history.state&&history.state.n,HSN,HSS.join(' > '),tab,snap,!!SIM])"))
    await b.close()
asyncio.run(main())
