# 움직임: 걸음(devicemotion) · 나침반 · GPS 를 흉내 내서 지도가 따라오는지
import asyncio,sys,json,math
exec(open('/tmp/u3.py').read().split("async def main():")[0])
STEP="""window.stp=(n,hz=1.8)=>new Promise(r=>{let i=0;const dt=20,t0=performance.now();const id=setInterval(()=>{const t=i*dt/1000,a=9.8+2.1*Math.max(0,Math.sin(t*hz*2*Math.PI))**2*1.4-.6;const e=new Event('devicemotion');e.accelerationIncludingGravity={x:0,y:a*.7,z:a*.714};window.dispatchEvent(e);i++;if(t*hz>=n){clearInterval(id);r(SD.n)}},dt)});0"""
CMP="""window.cmpE=h=>{const e=new Event('deviceorientationabsolute');e.absolute=true;e.alpha=(360-h)%360;window.dispatchEvent(e)};0"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);cx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=1,has_touch=True,is_mobile=True,locale='ko-KR',permissions=['geolocation','accelerometer','gyroscope','magnetometer'],geolocation={'latitude':34.6700,'longitude':135.5000,'accuracy':8});L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:400]))
    # 1) 집에서: 연습 + 제자리걸음 + 폰 돌리기
    await pg.goto('https://local/plan/map2d.html#sim3');await asyncio.sleep(2);await pg.evaluate(STEP);await pg.evaluate(CMP)
    await pg.locator('[data-lv=start]').first.click();await asyncio.sleep(2.2);S="()=>[LI.g,LI.ph,Math.round(LI.pr),SD.n,Math.round(N3.cam.h),HD==null?null:Math.round(HD),PP&&PP.key,SIM&&SIM.ft]"
    print('출발',await pg.evaluate(S),await pg.evaluate('()=>[typeof DeviceMotionEvent,typeof DeviceOrientationEvent,typeof (window.DeviceMotionEvent||{}).requestPermission,isSecureContext]'));await pg.locator('[data-n3=foot]').first.click();await asyncio.sleep(.3)
    for h in(90,90,90):await pg.evaluate(f"cmpE({h})");await asyncio.sleep(.1)
    n=await pg.evaluate("stp(12)");await asyncio.sleep(.6);print('12걸음 뒤',await pg.evaluate(S))
    h0=(await pg.evaluate(S))[4]
    for k in range(10):await pg.evaluate(f"cmpE({90+k*8})");await asyncio.sleep(.07)
    await asyncio.sleep(.35);print('폰을 72도 돌린 직후',h0,'→',(await pg.evaluate(S))[4])
    for k in range(40):await pg.evaluate("cmpE(162)");await asyncio.sleep(.1)
    await asyncio.sleep(.5);print('4초 뒤(길 쪽으로 돌아옴)',(await pg.evaluate(S))[4]);await pg.screenshot(path='/tmp/m0.png')
    print('안내가 저절로 넘어갔나',await pg.evaluate("()=>[LI.g,LI.ph,LI.j]"))
    # 2) 여행 날: GPS 로 걷기
    pg2=await cx.new_page();pg2.on('pageerror',lambda e:L.append('ERR2 '+str(e)[:400]));await pg2.add_init_script("window.__t=()=>({d:2,m:window.__m||1082,ds:'2027-01-07'});try{localStorage.setItem('osk-loc','1');localStorage.setItem('osk-live',JSON.stringify({d:2,g:'d3_gli',ph:'go',j:0,b:0,bt:0,k:0,ar:1080,pr:0,off:0,tn:-1,dn:{},sn:{},t0:1081,sv:1082}))}catch(e){}")
    P2=await pg.evaluate("()=>{const s=sgs(DY[2].L.find(a=>a.gid==='d3_gli'))[0],o=[];for(let d=0;d<=s.n;d+=6)o.push(onP(s.S,d));return o}")
    geo=lambda q,a=9:dict(latitude=34.67-q[1]/110950,longitude=135.5+q[0]/91553,accuracy=a)
    await cx.set_geolocation(geo(P2[0]));await pg2.goto('https://local/plan/map2d.html#now');await asyncio.sleep(3);await pg2.evaluate(STEP);await pg2.evaluate(CMP)
    S2="()=>[LI.g,LI.ph,Math.round(LI.pr),Math.round(N3.cam.x),Math.round(N3.cam.z),Math.round(N3.cam.h),PP&&PP.key,document.querySelector('#pl').innerText.replace(/\\n+/g,' ').slice(0,60),document.querySelector('#nt3').innerText]"
    await pg2.touchscreen.tap(200,300);await asyncio.sleep(.4);print('GPS 시작',await pg2.evaluate(S2),'GPS',await pg2.evaluate("()=>!!GPS"))
    for i in range(1,len(P2),4):
      await cx.set_geolocation(geo(P2[i]));await asyncio.sleep(.55)
      if i%12==1:print(i*6,'m',await pg2.evaluate(S2))
    await cx.set_geolocation(geo(P2[-1]));await asyncio.sleep(1.2);print('다리 도착',await pg2.evaluate(S2));await pg2.screenshot(path='/tmp/m1.png')
    for h in(200,200,240,280,320,350):await pg2.evaluate(f"cmpE({h})");await asyncio.sleep(.15)
    await asyncio.sleep(1);print('나침반 350',(await pg2.evaluate(S2))[5]);print(L[:6])
    from PIL import Image
    im=[Image.open(f'/tmp/m{i}.png').convert('RGB') for i in(0,1)];o=Image.new('RGB',(790,760),'#f0f');o.paste(im[0],(0,0));o.paste(im[1],(400,0));o.save('/tmp/u3.png')
asyncio.run(main())
