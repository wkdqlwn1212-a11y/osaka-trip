# 걷다가 택시로 바꿨을 때: 저절로 도착이 되는지 + 열차가 멈춰 택시로 갈 때
import asyncio,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
ll=lambda x,z:(34.67-z/110950,135.5+x/91553)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader'])
    for d,g,how in((3,'d4_kiyo','택시'),(3,'d4_chi','택시'),(2,'d3_foot','택시'),(1,'d2_t1','no'),(2,'d3_t1','no'),(1,'d2_home','no')):
      cx=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,locale='ko-KR',reduced_motion='reduce',permissions=['geolocation'],geolocation={'latitude':34.6536,'longitude':135.4912,'accuracy':15});L=[]
      async def rt(r):
        u=r.request.url.split('?')[0].split('#')[0]
        if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
        elif u.startswith('https://local/plan/'):
          try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else 'application/json')
          except Exception as e:await r.abort()
        else:await r.abort()
      await cx.route('**/*',rt)
      await cx.add_init_script("window.__sy=60;window.__m={d:%d,m:570};window.__t=()=>({d:window.__m.d,m:window.__m.m,ds:''});try{localStorage.setItem('osk-loc','1')}catch(e){}"%d)
      pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]))
      await pg.goto('https://local/plan/map2d.html#x');await asyncio.sleep(1.3)
      s0=await pg.evaluate("g=>{const a=DY[LI.d].L.find(a=>a.gid===g);LI=lvMk(LI.d,g,'go');for(const q of lvL()){if(q===a)break;LI.dn[q.gid]=1}window.__m.m=a.st+1;LI.sv=a.st+1;render();return sgs(a)[0].S[0].slice(0,2)}",g)
      la,lo=ll(*s0);await cx.set_geolocation({'latitude':la,'longitude':lo,'accuracy':12});await asyncio.sleep(.15)
      await pg.evaluate("h=>{if(h==='no')lvDo('no');else lvAsk('택시');0}",how);await asyncio.sleep(.1)
      ok=await pg.evaluate("()=>{const e=document.querySelector('#lvAn [data-lvt]');if(!e)return 'X';e.click();return JSON.stringify([LI.tg.n,LI.tg.ja,LI.tg.gid,LI.tg.tx,LI.tg.x,LI.tg.z])}");
      if(ok=='X'):print(g,'단추 없음',L);await cx.close();continue
      t=json.loads(ok);log=[]
      for k in range(1,11):
        x=s0[0]+(t[4]-s0[0])*k/10+(40 if k<10 else 55);z=s0[1]+(t[5]-s0[1])*k/10;la,lo=ll(x,z);await cx.set_geolocation({'latitude':la,'longitude':lo,'accuracy':15});await asyncio.sleep(.12)
        if k in(3,):log.append(await pg.evaluate("()=>document.querySelector('.lc').innerText.slice(0,120).replace(/\\n+/g,' / ')"))
      print(g,t[:4],'→',await pg.evaluate("()=>[LI.g,LI.ph,!!LI.tg]"),log,L);await cx.close()
asyncio.run(main())
