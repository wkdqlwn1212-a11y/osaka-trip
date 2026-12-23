# 화면을 오래 껐다가 다른 곳에서 켰을 때: 저절로 맞춰지거나 "지금 어디예요?"에 정답이 있는지  lvgap.py [-g 0|1]
import asyncio,sys,json,random
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
a=sys.argv[1:];GP=1
if a and a[0]=='-g':GP=int(a[1]);a=a[2:]
ll=lambda x,z:(34.67-z/110950,135.5+x/91553)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for d in range(1,4):
      random.seed(d+7)
      cx=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,locale='ko-KR',reduced_motion='reduce',permissions=['geolocation'] if GP else [],geolocation={'latitude':34.6536,'longitude':135.4912,'accuracy':15});L=[]
      async def rt(r):
        u=r.request.url.split('?')[0].split('#')[0]
        if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
        elif u.startswith('https://local/plan/'):
          try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else 'application/json')
          except Exception as e:L.append('404 '+u);await r.abort()
        else:await r.abort()
      await cx.route('**/*',rt)
      await cx.add_init_script("window.__auto=1;window.__sy=60;window.__m={d:%d,m:500};window.__t=()=>({d:window.__m.d,m:window.__m.m,ds:''});%s"%(d,"try{localStorage.setItem('osk-loc','1')}catch(e){}" if GP else ''))
      pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]+' '+str(getattr(e,'stack',''))[:400]))
      await pg.goto('https://local/plan/map2d.html#now');await asyncio.sleep(1.6)
      S=await pg.evaluate("d=>DY[d].L.filter(a=>!a.skip).map(a=>({g:a.gid,w:a.w,dw:a.dw,ar:a.ar,at:atDo(a).length,n:nmL(a)}))",d)
      auto=ask=miss=0;log=[]
      for i in range(0,len(S)-3):
        if not S[i]['at']:continue
        for k in(2,4,7):
          j=i+k
          if j>=len(S) or not S[j]['at'] or not S[j]['w'] or S[j]['dw']<5:continue
          m0=S[i]['ar'];m1=S[j]['ar']+S[j]['dw']*.5
          if m1-m0-S[i]['dw']<30:continue
          await pg.evaluate("([g,m])=>{window.__m.m=m;UN=null;if(JSON.stringify(SKP)!=='{}'){window.__skn=(window.__skn||0)+1;SKP={};build();SGC.clear()}LI=lvMk(window.__m.d,g,'at');for(const q of lvL()){if(q.gid===g)break;LI.dn[q.gid]=1}LI.ar=m;PN=null;ANS='';render()}",[S[i]['g'],m0])
          if GP:
            w=S[i]['w'] or S[j]['w'];la,lo=ll(*w[:2]);await cx.set_geolocation({'latitude':la,'longitude':lo,'accuracy':12});await asyncio.sleep(.05)
          await pg.evaluate("m=>{window.__m.m=m;lvUp(1)}",m1)
          if GP:
            for _ in range(4):
              la,lo=ll(S[j]['w'][0]+random.uniform(-65,65),S[j]['w'][1]+random.uniform(-65,65));await cx.set_geolocation({'latitude':la,'longitude':lo,'accuracy':30});await asyncio.sleep(.1)
          r=await pg.evaluate("()=>{lvUp(1);return[LI.g,LI.ph,[...document.querySelectorAll('.whr [data-lvat]')].map(x=>x.dataset.lvat)]}")
          if r[0]==S[j]['g']:auto+=1
          elif S[j]['g'] in r[2]:ask+=1
          else:miss+=1;log.append(f"{S[i]['g']} → {S[j]['g']} : {r}")
      print(d+1,'일째 저절로',auto,'물어서',ask,'못 맞춤',miss,L[:3]);print('\n'.join(log[:14]));await cx.close()
asyncio.run(main())
