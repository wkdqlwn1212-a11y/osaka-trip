# 날씨 알림 시험: 가짜 날씨로  lvwx.py [WxH]
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
W,H=(map(int,sys.argv[1].split('x')) if len(sys.argv)>1 else (390,844))
WX=json.dumps(dict(hourly=dict(precipitation_probability=[10]*12+[75,80,40]+[20]*9,precipitation=[0]*24,temperature_2m=[2+i*.3 for i in range(24)])))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader'])
    cx=await b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=True,locale='ko-KR',reduced_motion='reduce');L=[];U=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif 'open-meteo' in u:U.append(r.request.url);await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},content_type='application/json',body=WX)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else 'application/json')
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt)
    await cx.add_init_script("window.__m={d:3,m:725};window.__t=()=>({d:window.__m.d,m:window.__m.m,ds:''})")
    pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]))
    await pg.goto('https://local/plan/map2d.html#x');await asyncio.sleep(2.2)
    print(await pg.evaluate("()=>[LI&&LI.g,LI&&LI.ph,(document.querySelector('#lvAl')||{}).innerText]"))
    await pg.evaluate("lvAsk('날씨 어때');0");await asyncio.sleep(.4);print(await pg.evaluate("()=>document.querySelector('#lvAn').innerText"));print(U,L)
    await pg.screenshot(path='/tmp/wx.png')
asyncio.run(main())
