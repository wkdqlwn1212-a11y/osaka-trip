# 크게 찍기: one.py out.png WxH dpr "route[|js ...|scroll n|wait n]" ...  여러 장이면 옆으로 이어요
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
out,wh,dpr=sys.argv[1:4];W,H=map(int,wh.split('x'))
async def main():
  F=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=float(dpr),has_touch=W<800,is_mobile=W<800,locale='ko-KR',service_workers='block')
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();bad=[];pg.on('pageerror',lambda e:bad.append(str(e)[:300]))
    first=1
    for i,a in enumerate(sys.argv[4:]):
      q=a.split('|')
      if first:await pg.goto('https://local/plan/map2d.html#'+q[0]);await asyncio.sleep(3.5);first=0
      else:await pg.evaluate(f"rtGo({json.dumps(q[0])})");await asyncio.sleep(2.6)
      for x in q[1:]:
        if x.startswith('scroll '):await pg.evaluate(f"document.querySelector('#ct').scrollTop={x[7:]}")
        elif x.startswith('js '):
          v=await pg.evaluate(x[3:])
          if v is not None:print(v)
        elif x.startswith('wait '):await asyncio.sleep(float(x[5:]))
        else:await pg.tap(x) if W<800 else await pg.click(x)
        await asyncio.sleep(1.5)
      f=f'/tmp/e/_o{i}.png';await pg.screenshot(path=f);F.append(f)
    print('오류',bad);await b.close()
  from PIL import Image
  I=[Image.open(f).convert('RGB') for f in F];S=Image.new('RGB',(sum(i.width for i in I)+12*(len(I)-1),max(i.height for i in I)),'#888');x=0
  for i in I:S.paste(i,(x,0));x+=i.width+12
  S.save(out);print(S.size)
asyncio.run(main())
