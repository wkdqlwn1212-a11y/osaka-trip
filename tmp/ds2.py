# 여러 쪽을 한 장에: ds.py WxH 낼파일 길 길...
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  W,H=map(int,sys.argv[1].split('x'));I=[];bad=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,has_touch=True,is_mobile=W<800,locale='ko-KR',reduced_motion='reduce')
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:bad.append('404 '+u[-40:]);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:bad.append('ERR '+str(e)[:200]))
    await pg.goto('https://local/plan/map2d.html#day3');await asyncio.sleep(2)
    for i,k in enumerate(sys.argv[3:]):
      r,_,js=k.partition('::');await pg.evaluate(f"rtGo({json.dumps(r)})");await asyncio.sleep(1)
      if js:await pg.evaluate(js+';0');await asyncio.sleep(.7)
      f=f'/tmp/ph/e{i}.png';await pg.screenshot(path=f);I.append(f)
    await b.close()
  from PIL import Image
  M=[Image.open(f).convert('RGB') for f in I];CH=int(__import__('os').environ.get('CH','0'))*2 or M[0].height;M=[m.crop((0,0,m.width,CH)) for m in M];n=int(__import__('os').environ.get('NC','9'));rw=(len(M)+n-1)//n;S=Image.new('RGB',(min(n,len(M))*(M[0].width+6),rw*(CH+6)),'#777');x=0
  for i,m in enumerate(M):S.paste(m,(i%n*(m.width+6),i//n*(CH+6)))
  S.save(sys.argv[2]);print(S.size,bad[:9])
asyncio.run(main())
