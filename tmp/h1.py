import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  eng=sys.argv[1];W,H=map(int,sys.argv[2].split('x'))
  async with async_playwright() as p:
    b=await(p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']) if eng=='c' else p.webkit.launch())
    for h in sys.argv[3].split():
      kw=dict(viewport={'width':W,'height':H},device_scale_factor=1,locale='ko-KR',reduced_motion='reduce')
      if W<900:kw.update(has_touch=True,is_mobile=True)
      cx=await b.new_context(**kw);L=[]
      async def rt(r):
        u=r.request.url.split('?')[0].split('#')[0]
        if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
        elif u.startswith('https://local/plan/'):
          try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
          except Exception as e:L.append('404 '+u);await r.abort()
        else:await r.abort()
      await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]+str(getattr(e,'stack',''))[:300]))
      print('go',h,flush=True);await pg.goto('https://local/plan/map2d.html#'+h,wait_until='commit');print('committed',flush=True);await asyncio.sleep(1.8)
      s=await pg.evaluate("({r:rtOf(),s:snap,b:($('.bkb')||{}).innerText||'-',t:($('.phr h1')||{}).innerText||'-',nav:($('#tb [aria-pressed=true]')||{}).innerText,L:HSS.map(x=>x.r).join(' > ')})")
      print('  #'+h,'→',s['r'],s['s'],'|',s['t'].replace('\n',' / '),'| ‹',s['b'],'|',s['nav'],'|',s['L'],L or '',flush=True);await cx.close()
    await b.close()
asyncio.run(main())
