import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
# 쓰는 법: shot.py out.jpg WxH "route[|click css][|scroll n]" ...
async def main():
  out=sys.argv[1];W,H=map(int,sys.argv[2].split('x'));F=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=W<800,locale='ko-KR',reduced_motion='reduce')
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:200]))
    await pg.goto('https://local/plan/map2d.html#day3');await asyncio.sleep(2)
    for i,a in enumerate(sys.argv[3:]):
      q=a.split('|');await pg.evaluate(f"rtGo({json.dumps(q[0])})");await asyncio.sleep(.6)
      for x in q[1:]:
        if x.startswith('scroll '):await pg.evaluate(f"document.querySelector('#ct').scrollTop={x[7:]}")
        elif x.startswith('js '):await pg.evaluate(x[3:])
        else:await pg.click(x)
        await asyncio.sleep(.5)
      f=f'/tmp/e/_s{i}.png';await pg.screenshot(path=f);F.append(f)
    await b.close()
  from PIL import Image
  I=[Image.open(f).convert('RGB') for f in F];S=Image.new('RGB',(sum(i.width for i in I)+10*(len(I)-1),max(i.height for i in I)),'#888');x=0
  for i in I:S.paste(i,(x,0));x+=i.width+10
  S.save(out,quality=88);print(S.size)
asyncio.run(main())
