# 진짜 위치 기능으로 하루 걷기: 아무것도 안 눌러도 단계가 맞게 넘어가는지  lvgps.py [-n 흔들림m] 날(0-4)...
import asyncio,sys,json,random,math
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
a=sys.argv[1:];NZ=8
if a and a[0]=='-n':NZ=float(a[1]);a=a[2:]
days=[int(x) for x in a] or [0,1,2,3,4]
ll=lambda x,z:(34.67-z/110950,135.5+x/91553)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for d in days:
      random.seed(d+1)
      cx=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,locale='ko-KR',reduced_motion='reduce',permissions=['geolocation'],geolocation={'latitude':34.6536,'longitude':135.4912,'accuracy':15});L=[]
      async def rt(r):
        u=r.request.url.split('?')[0].split('#')[0]
        if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
        elif u.startswith('https://local/plan/'):
          try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else 'application/json')
          except Exception as e:L.append('404 '+u);await r.abort()
        else:await r.abort()
      await cx.route('**/*',rt)
      await cx.add_init_script("window.__auto=1;window.__sy=60;window.__m={d:%d,m:0};window.__t=()=>({d:window.__m.d,m:window.__m.m,ds:''});try{localStorage.setItem('osk-loc','1')}catch(e){}"%d)
      pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]+' '+str(getattr(e,'stack',''))[:400]))
      await pg.goto('https://local/plan/map2d.html#x');await asyncio.sleep(1.6)
      S=await pg.evaluate("""d=>DY[d].L.filter(a=>!a.skip).map(a=>({g:a.gid,w:a.w,dw:a.dw,st:a.st,ar:a.ar,at:atDo(a).length,segs:sgs(a).map(s=>({k:s.k,n:s.n,min:s.min,S:s.S}))}))""",d)
      m=S[0]['st']-20;log=[];bad=0
      async def st():return await pg.evaluate("()=>LI?[LI.g,LI.ph,LI.j,LI.b,LI.k,Math.round(LI.off)]:null")
      async def fix(x,z,mm,nz=None,acc=None):
        n=NZ if nz is None else nz
        x+=random.gauss(0,n);z+=random.gauss(0,n);la,lo=ll(x,z)
        await pg.evaluate('m=>{window.__m.m=m}',mm)
        await cx.set_geolocation({'latitude':la,'longitude':lo,'accuracy':acc or max(8,n*1.6)});await asyncio.sleep(.03)
      def at(S_,q):
        for i in range(1,len(S_)):
          if S_[i][2]>=q:
            a_,b_=S_[i-1],S_[i];f=(q-a_[2])/max(.01,b_[2]-a_[2]);return a_[0]+(b_[0]-a_[0])*f,a_[1]+(b_[1]-a_[1])*f
        return S_[-1][0],S_[-1][1]
      # 첫 자리
      f=S[0]['segs'][0]['S'][0] if S[0]['segs'] else (S[0]['w'] or [-808.9,1816.4]);
      for _ in range(3):await fix(f[0],f[1],m)
      for i,s in enumerate(S):
        m=max(m,s['st'])
        for j,q in enumerate(s['segs']):
          step={'walk':18,'bus':160}.get(q['k'],260);n=max(2,int(q['n']/step));
          if q['k'] in('metro',):  # 지하: 위치가 안 잡혀요
            m+=q['min'];
            for _ in range(2):await fix(*at(q['S'],q['n']),m,acc=60)
            continue
          for t in range(n+1):
            await fix(*at(q['S'],q['n']*t/n),m+q['min']*t/n,nz=NZ if q['k']=='walk' else 12)
          m+=q['min']
          for _ in range(2):await fix(*at(q['S'],q['n']),m)
        r=await st();ok=r and (r[0]==s['g'] and r[1]=='at' or not s['at'] and i+1<len(S) and r[0]==S[i+1]['g'] or r[0]==s['g'] and not s['segs'])
        nx=S[i+1]['g'] if i+1<len(S) else ''
        if not ok:
          bad+=1;log.append(f"  도착 안 맞음 {s['g']} → 화면 {r}")
        # 머무는 동안 흔들려도 넘어가면 안 돼요
        w=s['w'] or (S[i]['segs'][-1]['S'][-1] if s['segs'] else None);k0=r
        if w and s['dw']>4:
          for t in range(6):
            await fix(w[0],w[1],m+s['dw']*(t+1)/7,nz=NZ*1.6,acc=22)
          r2=await st()
          if r2 and k0 and (r2[0]!=k0[0]):bad+=1;log.append(f"  머무는데 넘어감 {s['g']} {k0} → {r2}")
        m+=s['dw']
      u=await pg.evaluate("()=>document.querySelector('#ct').innerText.slice(0,160).replace(/\\n+/g,' / ')")
      print(f'{d+1}일째 단계 {len(S)} 틀림 {bad}',L[:4]);print('\n'.join(log));print('  끝 화면:',u);await cx.close()
asyncio.run(main())
