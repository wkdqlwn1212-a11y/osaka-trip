import asyncio,json,sys
exec(open('/tmp/ds.py').read().split("async def main():")[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True,locale='ko-KR')
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();await pg.goto('https://local/plan/map2d.html#day3');await asyncio.sleep(2)
    cdp=await cx.new_cdp_session(pg);await cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    for r in['p/arc/b','p/dot/e','p/dot/e~','p/arc/b~','eat','fam','day3','day4~']:
      await pg.evaluate(f"rtGo({json.dumps(r)})");await asyncio.sleep(2.5)
      print(r,await pg.evaluate("(()=>{const T=[];for(let i=0;i<6;i++){const t=performance.now();gmLay();T.push(performance.now()-t)}const O=[];for(let i=0;i<8;i++){const t=performance.now();over(t);O.push(performance.now()-t)}return[CUR.length,GL.N.length,GL.N.filter(n=>n.C).length,'놓기 '+Math.round(T.slice(1).reduce((a,b)=>a+b)/5)+'ms (처음 '+Math.round(T[0])+')','그리기 '+(O.slice(1).reduce((a,b)=>a+b)/7).toFixed(1)+'ms']})()"))
    await b.close()
asyncio.run(main())
