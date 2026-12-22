# 안내 시험: lv1.py [WxH] 해시  js...  (각 js 뒤 1초), 마지막에 /tmp/lv.png
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  a=sys.argv[1:];W,H=390,844
  if 'x' in a[0] and a[0][0].isdigit():W,H=map(int,a[0].split('x'));a=a[1:]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader'])
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1.5 if W<900 else 1,has_touch=True,is_mobile=W<900,locale='ko-KR');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('http://local/plan/'):
        try:await r.fulfill(path=R+u[18:],content_type='text/html' if u.endswith('html') else 'application/json')
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt)
    pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]+' '+str(getattr(e,'stack',''))[:600]));pg.on('console',lambda m:m.type=='error' and L.append(m.text[:200]))
    await pg.goto('http://local/plan/map2d.html#'+a[0]);await asyncio.sleep(2)
    ims=[];n=0
    await pg.screenshot(path=f'/tmp/lv{n}.png');n+=1
    for j in a[1:]:
      try:
        r=await pg.evaluate(j)
        if r is not None:print(str(r)[:1500])
      except Exception as e:L.append('EV '+str(e)[:300])
      await asyncio.sleep(1.1);await pg.screenshot(path=f'/tmp/lv{n}.png');n+=1
    print(L[:12])
    from PIL import Image
    im=[Image.open(f'/tmp/lv{i}.png') for i in range(n)];o=Image.new('RGB',(sum(x.width for x in im)+8*(len(im)-1),max(x.height for x in im)),'#f0f');x=0
    for q in im:o.paste(q,(x,0));x+=q.width+8
    if o.width>2600:o=o.resize((2600,int(o.height*2600/o.width)))
    o.save('/tmp/lv.png')
asyncio.run(main())
