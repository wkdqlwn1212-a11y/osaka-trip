import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode()
R='/home/claude/osaka-trip/plan/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':390,'height':760},reduced_motion='reduce')
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page()
    await pg.goto('https://local/plan/map2d.html#day3');await asyncio.sleep(2)
    await pg.evaluate("rtGo('p/par/b')");await asyncio.sleep(2)
    x0,z0,x1,z1=map(float,sys.argv[1:5])
    print(await pg.evaluate('''([x0,z0,x1,z1])=>{const o=[];for(const [k,t] of TL){if(!t||!t.st)continue;const m=bldQ(t);for(const L of m.values())for(const b of L){const xs=b.P.map(p=>p[0]),zs=b.P.map(p=>p[1]),a=[Math.min(...xs),Math.min(...zs),Math.max(...xs),Math.max(...zs)];if(a[2]>x0&&a[0]<x1&&a[3]>z0&&a[1]<z1)o.push(a.map(Math.round).join(',')+' k'+b.k)}}return o.join('\\n')}''',[x0,z0,x1,z1]))
    await b.close()
asyncio.run(main())
