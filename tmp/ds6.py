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
      elif 'open-meteo' in u:
        D=['2026-12-%02d'%i for i in range(25,32)]+['2027-01-%02d'%i for i in range(1,10)];n=len(D);mk=lambda a:dict(daily=dict(time=D,temperature_2m_max=[a+0.4]*n,temperature_2m_min=[a-6.2]*n,precipitation_probability_max=[80 if t.endswith('01-06') else 30 for t in D],precipitation_sum=[5 if t.endswith('01-06') else 0 for t in D],snowfall_sum=[0]*n,wind_gusts_10m_max=[60 if t.endswith('01-05') else 20]*n if 0 else [60 if t.endswith('01-05') else 20 for t in D]));await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},content_type='application/json',body=json.dumps([mk(9),mk(7),mk(1)]))
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:bad.append('ERR '+str(e)[:200]))
    await pg.goto('https://local/plan/map2d.html#day3');await asyncio.sleep(2);await pg.evaluate('WD={"t":1798179698325,"d":{"2027-01-05":{"o":[9.1,1.7,20,0.4,0,43.6],"k":[9.4,-0.6,17,0,0,34.6],"c":[3.2,-5.4,21,1.2,0.84,46.8]},"2027-01-06":{"o":[8.7,-0.7,20,0,0,32],"k":[9.1,-1.6,22,0,0,26.6]},"2027-01-07":{"o":[9.1,-0.3,7,13,0,21.2],"k":[9.1,-1.1,10,11.4,0,16.6]},"2027-01-08":{"o":[10.7,3.8,11,4.4,0,40],"k":[11.7,2.4,11,4.8,0,38.5]},"2027-01-09":{"o":[6,2.5,39,0.3,0,42.1],"k":[5.2,1.4,26,0.9,0,45.7]}}};wxF=()=>{};render()');print('\n'.join(await pg.evaluate('[0,1,2,3,4].map(d=>wxS(d)+" | "+wxT(d)+" | "+wxA(d))')));await asyncio.sleep(.6)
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
