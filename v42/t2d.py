import asyncio,json,sys
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader'])
    cx=await b.new_context(viewport={'width':390,'height':800},device_scale_factor=2,has_touch=True,is_mobile=True,locale='ko-KR');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('http://local/plan/'):await r.fulfill(path=R+u[18:],content_type='text/html' if u.endswith('html') else 'application/json')
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]))
    c=await cx.new_cdp_session(pg);await c.send('Emulation.setCPUThrottlingRate',{'rate':4})
    await pg.goto('http://local/plan/map2d.html#day3');await asyncio.sleep(3)
    async def drag(x0,y0,x1,y1,n=14,dt=.016):
      await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x0,'y':y0}]})
      for i in range(1,n+1):
        await c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x0+(x1-x0)*i/n,'y':y0+(y1-y0)*i/n}]});await asyncio.sleep(dt)
      await c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    S=lambda:pg.evaluate("({x:Math.round(V.x),z:Math.round(V.z),s:+V.s.toFixed(3),follow,sel,snap,tab,back:!$('#back').hidden,tip:!$('#tip').hidden,scr:scrollY})")
    print('처음',await S())
    await pg.evaluate("window.__f=[];(function k(t){__f.push(t);requestAnimationFrame(k)})(performance.now())")
    await drag(200,300,80,380);await asyncio.sleep(1.2);print('밀기',await S())
    # 두 손가락 확대
    await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':170,'y':300,'id':1},{'x':230,'y':300,'id':2}]})
    for i in range(1,16):
      await c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':170-i*7,'y':300,'id':1},{'x':230+i*7,'y':300,'id':2}]});await asyncio.sleep(.016)
    await c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});await asyncio.sleep(1.2);print('벌리기',await S())
    await pg.evaluate("window.__t0=performance.now();at(120,-250,60,{now:1,max:3.2})")
    for k in range(60):
      await asyncio.sleep(.1)
      if await pg.evaluate("!job&&!dt&&!LAY&&bk.s===V.s&&LB.some(l=>l.ref)"):break
    print('다 그리는 데',await pg.evaluate("Math.round(performance.now()-__t0)"),'ms');print('이름표 계산',await pg.evaluate("(()=>{const t=performance.now();lay();return Math.round(performance.now()-t)+'ms '+LB.length})()"))
    q=await pg.evaluate("(()=>{const l=LB.filter(l=>l.ref&&l.s&&sx(l.x)>40&&sx(l.x)<260&&sy(l.z)>120&&sy(l.z)<480)[0];return [sx(l.x),sy(l.z),l.ref.n]})()");a=await S();print(q);await pg.touchscreen.tap(q[0],q[1]);await asyncio.sleep(.6);print('가게 누름',a,await S(),await pg.evaluate("$('#tip').innerText.slice(0,80)"))
    await drag(200,300,120,220);await asyncio.sleep(.8);print('누른 뒤 밀기',await S())
    # 카드 넘기기
    await drag(330,650,60,650,10);await asyncio.sleep(1.2);print('카드 넘김',await S())
    await pg.evaluate("$('#back').click()");await asyncio.sleep(1.2);print('일정 위치로',await S())
    await drag(330,650,60,650,10);await asyncio.sleep(1.4);print('카드 넘김(따라가기)',await S())
    # 판 올리기
    await drag(195,612,195,250,12);await asyncio.sleep(.8);print('판 올림',await S())
    await drag(195,200 if False else 395,195,700,12);await asyncio.sleep(.8);print('판 내림',await S())
    f=await pg.evaluate("(()=>{const d=[];for(let i=1;i<__f.length;i++)d.push(__f[i]-__f[i-1]);d.sort((a,b)=>a-b);return{n:d.length,mid:Math.round(d[d.length>>1]),p95:Math.round(d[Math.floor(d.length*.95)]),max:Math.round(d[d.length-1]),slow:d.filter(v=>v>100).length}})()")
    print('프레임(4배 느린 CPU)',f)
    # 연속 이동 중 프레임
    await pg.evaluate("at(120,-250,60,{now:1,max:2.6});1");await asyncio.sleep(2.5);await pg.evaluate("__f.length=0")
    for k in range(4):await drag(300,300,60,300,16);await drag(200,450,200,180,16)
    await asyncio.sleep(.6)
    print('계속 밀 때',await pg.evaluate("(()=>{const d=[];for(let i=1;i<__f.length;i++)d.push(__f[i]-__f[i-1]);d.sort((a,b)=>a-b);return{n:d.length,mid:Math.round(d[d.length>>1]),p95:Math.round(d[Math.floor(d.length*.95)]),max:Math.round(d[d.length-1]),slow:d.filter(v=>v>100).length}})()"),await S())
    await pg.screenshot(path='/tmp/t2d.png');print(L)
asyncio.run(main())
