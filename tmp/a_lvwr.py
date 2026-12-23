# 반대로 탔을 때 / 지나쳤을 때 알아채는지
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
ll=lambda x,z:(34.67-z/110950,135.5+x/91553)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for name,d,g,j,path in (('반대로',1,'d2_t1',0,[(-690,1690),(300,2300),(1300,2700),(1900,2900),(2300,2600),(2500,2000)]),('지나침',1,'d2_home',1,None),('바로 감',1,'d2_t1',0,None)):
      cx=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,locale='ko-KR',reduced_motion='reduce',permissions=['geolocation'],geolocation={'latitude':34.6536,'longitude':135.4912,'accuracy':15});L=[]
      async def rt(r):
        u=r.request.url.split('?')[0].split('#')[0]
        if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
        elif u.startswith('https://local/plan/'):
          try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else 'application/json')
          except Exception as e:L.append('404 '+u);await r.abort()
        else:await r.abort()
      await cx.route('**/*',rt)
      await cx.add_init_script("window.__auto=1;window.__sy=60;window.__m={d:%d,m:570};window.__t=()=>({d:window.__m.d,m:window.__m.m,ds:''});try{localStorage.setItem('osk-loc','1')}catch(e){}"%d)
      pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]))
      await pg.goto('https://local/plan/map2d.html#x');await asyncio.sleep(1.4)
      S=await pg.evaluate("([g,j])=>{const a=DY[LI.d].L.find(a=>a.gid===g);LI=lvMk(LI.d,g,'go');LI.j=j;LI.b=1;window.__m.m=a.st+3;LI.sv=a.st+3;LI.bt=a.st+3;LI.t0=a.st+3;render();const s=sgs(a)[j];return s.S.map(p=>[p[0],p[1]])}",[g,j])
      if path is None:
        n=len(S);path=[S[int(i*(n-1)/9)] for i in range(10)]
        if name=='지나침':
          e,q=S[-1],S[-6] if n>6 else S[0];dx,dz=e[0]-q[0],e[1]-q[1];l=(dx*dx+dz*dz)**.5;path=path[:-1]+[(e[0]+dx/l*k+0,e[1]+dz/l*k) for k in(0+400,900,1400,1900,2300)]
      for w in path:
        la,lo=ll(*w);await cx.set_geolocation({'latitude':la,'longitude':lo,'accuracy':25});await asyncio.sleep(.15)
      print(name,await pg.evaluate("()=>[LI.g,LI.ph,LI.j,LI.b,Math.round(LI.off),(document.querySelector('#lvAn h2')||{}).innerText||'']"),L)
      await cx.close()
asyncio.run(main())
