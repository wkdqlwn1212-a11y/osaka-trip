# ev.py WxH "js" ... : 각 js 를 실행하고 값과 오류를 찍는다 (움직임 켠 채로)
import asyncio,sys,json,os
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  W,H=map(int,sys.argv[1].split('x'));A=sys.argv[2:]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2 if W<900 else 1,has_touch=W<900,is_mobile=W<900,locale='ko-KR',reduced_motion=os.environ.get('RMO','no-preference'));L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]+str(getattr(e,'stack',''))[:500]))
    await pg.goto('https://local/plan/map2d.html#'+os.environ.get('HS','day3'));await asyncio.sleep(2)
    for n,js in enumerate(A):
      v=await pg.evaluate(js);await asyncio.sleep(float(os.environ.get('WT','0.6')));print(n,js[:70],'→',json.dumps(v,ensure_ascii=False)[:600] if v is not None else '',L);L.clear()
    await b.close()
asyncio.run(main())
