import asyncio,os,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  W,H=map(int,sys.argv[1].split('x'))
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':W,'height':H},has_touch=True,locale='ko-KR',device_scale_factor=1);L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]));os.makedirs('/tmp/wd',exist_ok=True)
    for f in os.listdir('/tmp/wd'):os.remove('/tmp/wd/'+f)
    await pg.goto('https://local/plan/map2d.html#day4');await asyncio.sleep(2.5);n=0
    for a in sys.argv[2:]:
      if a.startswith('tap:'):await pg.locator(a[4:]).first.tap()
      else:await pg.evaluate(a+';0')
      await asyncio.sleep(float(os.environ.get('WT','2.2')));await pg.screenshot(path=f'/tmp/wd/{n}.png');print(n,a[:60],await pg.evaluate("[rtOf(),ROUTES.filter(r=>r.on).length+'/'+ROUTES.length,!!WR,!!WK,V.s.toFixed(2)].join(' ')"),L);L.clear();n+=1
    await b.close()
  from PIL import Image
  F=sorted(os.listdir('/tmp/wd'));w,h=W*3//5,H*3//5;S=Image.new('RGB',(3*(w+8),((len(F)+2)//3)*(h+8)),'#888')
  for i,f in enumerate(F):S.paste(Image.open('/tmp/wd/'+f).convert('RGB').resize((w,h)),((i%3)*(w+8),(i//3)*(h+8)))
  S.save('/tmp/wd_sheet.png')
asyncio.run(main())
