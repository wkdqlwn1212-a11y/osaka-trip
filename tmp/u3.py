# 새 안내 화면 보기: u3.py [w|c] WxH 해시 'js' 'js' ... → /tmp/u3.png
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  a=sys.argv[1:];eng=a[0];W,H=map(int,a[1].split('x'));hs=a[2];J=a[3:]
  async with async_playwright() as p:
    b=await (p.webkit.launch() if eng=='w' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']))
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2 if W<900 else 1,has_touch=True,is_mobile=W<900,locale='ko-KR');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:400]+' '+str(getattr(e,'stack',''))[:400]));pg.on('console',lambda m:m.type in('error',) and 'ERR_FAILED' not in m.text and L.append(m.text[:300]))
    await pg.goto('https://local/plan/map2d.html#'+hs);await asyncio.sleep(3.2);n=0
    await pg.screenshot(path=f'/tmp/u3_{n}.png');n+=1
    for j in J:
      w=2.2
      if j[0].isdigit() and '|' in j[:5]:w,j=j.split('|',1);w=float(w)
      try:
        r=await pg.evaluate(j)
        if r is not None:print(str(r)[:900])
      except Exception as e:L.append('EV '+str(e)[:300])
      await asyncio.sleep(w);await pg.screenshot(path=f'/tmp/u3_{n}.png');n+=1
    print(L[:10])
    from PIL import Image
    im=[Image.open(f'/tmp/u3_{i}.png').convert('RGB') for i in range(n)];o=Image.new('RGB',(sum(x.width for x in im)+10*(len(im)-1),max(x.height for x in im)),'#f0f');x=0
    for q in im:o.paste(q,(x,0));x+=q.width+10
    if o.width>2400:o=o.resize((2400,int(o.height*2400/o.width)),Image.LANCZOS)
    o.save('/tmp/u3.png')
asyncio.run(main())
