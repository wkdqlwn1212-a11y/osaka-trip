# 다섯 날을 재생 한 번으로 끝까지: 멈추는 카드가 없는지. aptest.py WxH 날번호...
import asyncio,sys,json,time
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  W,H=map(int,sys.argv[1].split('x'));B=0
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    for d in map(int,sys.argv[2:]):
      cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,has_touch=True,is_mobile=True,locale='ko-KR');L=[]
      async def rt(r):
        u=r.request.url.split('?')[0].split('#')[0]
        if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
        elif u.startswith('https://local/plan/'):
          try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
          except Exception as e:await r.abort()
        else:await r.abort()
      await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]))
      await pg.goto(f'https://local/plan/map2d.html#sim{d+1}');await asyncio.sleep(2)
      n=await pg.evaluate("window.__sx=60;cdL().length");t0=time.time();await pg.tap('[data-n3=play]');last=None;tl=time.time();seen=set()
      while time.time()-t0<100:
        v=await pg.evaluate("[cdI(),LI.end?1:0,!!AP,LI.k,!$('#w3').hidden,LI.ph]");seen.add(v[0])
        k=(v[0],v[3])
        if k!=last:last=k;tl=time.time()
        if v[1]:break
        if not v[2]:B+=1;print('X 멈춤',d,v,L);break
        if not v[4]:B+=1;print('X 재생 줄 없음',d,v);break
        if time.time()-tl>14:B+=1;print('X 안 넘어감',d,v,L);break
        await asyncio.sleep(.12)
      print('날',d+1,'카드',n,'본 카드',len(seen),'끝',v[1],round(time.time()-t0),'초',L)
      if L:B+=1
      await cx.close()
    await b.close()
  print('재생 문제',B)
asyncio.run(main())
