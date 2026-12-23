# 손가락으로 넘기고 끌기: 카드 넘기기 · 위로 펼치기 · 아래로 당겨 닫기 · 지도 밀기
import asyncio
exec(open('/tmp/u3.py').read().split("async def main():")[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);cx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=1,has_touch=True,is_mobile=True,locale='ko-KR');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:400]));c=await cx.new_cdp_session(pg)
    await pg.goto('https://local/plan/map2d.html#sim3');await asyncio.sleep(2.5);S="()=>[LI.g,LI.ph,VI,cdI(),snap,document.querySelector('#pl').innerText.replace(/\\n+/g,' ').slice(0,40),Math.round(N3.cam.x),Math.round(N3.cam.z),document.querySelector('#b3').className]"
    async def G(x,y,xDistance=0,yDistance=0,n=12):
      await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
      for k in range(1,n+1):
        await c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+xDistance*k/n,'y':y+yDistance*k/n}]});await asyncio.sleep(.016)
      await c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    print('처음',await pg.evaluate(S));await G(x=300,y=600,xDistance=-260,yDistance=0);await asyncio.sleep(1.2);print('한 장 넘김',await pg.evaluate(S))
    await G(x=300,y=600,xDistance=-260,yDistance=0);await asyncio.sleep(1.2);print('두 장 넘김',await pg.evaluate(S));await pg.screenshot(path='/tmp/s1.png')
    await pg.locator('.nowb').click();await asyncio.sleep(1);print('지금 카드로',await pg.evaluate(S))
    await G(x=200,y=640,xDistance=0,yDistance=-160);await asyncio.sleep(1);print('위로 밀기',await pg.evaluate(S));
    await G(x=200,y=300,xDistance=0,yDistance=240);await asyncio.sleep(1);print('아래로 당기기',await pg.evaluate(S))
    await pg.evaluate("lvDo('start');0");await asyncio.sleep(2.5);print('출발',await pg.evaluate(S));await G(x=200,y=380,xDistance=80,yDistance=90);await asyncio.sleep(.8);print('지도 밀기',await pg.evaluate(S));await pg.locator('#b3 .me').click();await asyncio.sleep(1.2);print('내 자리',await pg.evaluate(S))
    await pg.touchscreen.tap(200,250);await asyncio.sleep(.4);print('지도 누르기',await pg.evaluate(S),L)
asyncio.run(main())
