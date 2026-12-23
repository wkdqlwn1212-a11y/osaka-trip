# 진짜 날짜 · 위치인 것처럼 열어 보기: real.py WxH "d,m,x,z[,g]" js... (g=gps 0/1)
import asyncio,sys,json,os
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
ll=lambda x,z:(34.67-z/110950,135.5+x/91553)
async def main():
  W,H=map(int,sys.argv[1].split('x'));A=sys.argv[2:];os.makedirs('/tmp/dn',exist_ok=True);os.system('rm -f /tmp/dn/*.png')
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']);n=0
    while A:
      d,m,x,z,*g=A.pop(0).split(',');la,lo=ll(float(x),float(z));J=[]
      while A and not (A[0][0].isdigit() and A[0].count(",")>=3):J.append(A.pop(0))
      cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,has_touch=True,is_mobile=True,locale='ko-KR',reduced_motion='reduce',permissions=['geolocation'],geolocation={'latitude':la,'longitude':lo,'accuracy':12},service_workers='block');L=[]
      async def rt(r):
        u=r.request.url.split('?')[0].split('#')[0]
        if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
        elif u.startswith('https://local/plan/'):
          if os.environ.get('SLOW') and '/m2/' in u:await asyncio.sleep(float(os.environ['SLOW']))
          try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
          except Exception as e:L.append('404 '+u);await r.abort()
        else:await r.abort()
      await cx.route('**/*',rt);await cx.add_init_script("window.__m={d:%s,m:%s};window.__t=()=>({d:window.__m.d,m:window.__m.m,ds:''});try{localStorage.setItem('osk-loc','%s')}catch(e){}"%(d,m,g[0] if g else '1'))
      pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]+str(getattr(e,'stack',''))[:300]))
      await pg.goto('https://local/plan/map2d.html');await asyncio.sleep(2.2)
      for js in (J or ['0']):
        await pg.evaluate(js+';0');await asyncio.sleep(1.2);await pg.screenshot(path=f'/tmp/dn/{n:02d}.png');print(n,d,m,js[:50],await pg.evaluate("location.hash"),L);L.clear();n+=1
      await cx.close()
    await b.close()
asyncio.run(main())
