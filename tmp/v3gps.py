# 진짜 위치로 하루 걷기(손으로 넘기기): 저절로 넘어가면 안 되고, 도착 · 출발을 맞게 알려 주는지. v3gps.py [-n 흔들림] 날...
import asyncio,sys,json,random,math
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
a=sys.argv[1:];NZ=8
if a and a[0]=='-n':NZ=float(a[1]);a=a[2:]
days=[int(x) for x in a] or [0,1,2,3,4]
ll=lambda x,z:(34.67-z/110950,135.5+x/91553)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    for d in days:
      random.seed(d+1);cx=await b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True,locale='ko-KR',reduced_motion='reduce',permissions=['geolocation'],geolocation={'latitude':34.6536,'longitude':135.4912,'accuracy':15});L=[]
      async def rt(r):
        u=r.request.url.split('?')[0].split('#')[0]
        if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
        elif u.startswith('https://local/plan/'):
          try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else 'application/json')
          except Exception as e:L.append('404 '+u);await r.abort()
        else:await r.abort()
      await cx.route('**/*',rt);await cx.add_init_script("window.__sy=60;window.__m={d:%d,m:0};window.__t=()=>({d:window.__m.d,m:window.__m.m,ds:''});try{localStorage.setItem('osk-loc','1')}catch(e){}"%d)
      pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]+' '+str(getattr(e,'stack',''))[:300]))
      await pg.goto('https://local/plan/map2d.html#now');await asyncio.sleep(1.6)
      S=await pg.evaluate("""d=>DY[d].L.filter(a=>!a.skip).map(a=>({g:a.gid,w:a.w,dw:a.dw,st:a.st,ar:a.ar,at:atDo(a).length,segs:sgs(a).map(s=>({k:s.k,n:s.n,min:s.min,S:s.S}))}))""",d)
      m=S[0]['st']-20;log=[];bad=0;auto=0;miss=0;fals=0;ok=0
      async def st():return await pg.evaluate("()=>LI?[LI.g,LI.ph,LI.j,LI.b,PP&&PP.key||PPT&&PPT.key||'',LI.end]:null")
      async def fix(x,z,mm,nz=None,acc=None):
        n=NZ if nz is None else nz
        x+=random.gauss(0,n);z+=random.gauss(0,n);la,lo=ll(x,z);await pg.evaluate('m=>{window.__m.m=m}',mm)
        await cx.set_geolocation({'latitude':la,'longitude':lo,'accuracy':acc or max(8,n*1.6)});await asyncio.sleep(.03)
      def at(S_,q):
        for i in range(1,len(S_)):
          if S_[i][2]>=q:
            a_,b_=S_[i-1],S_[i];f=(q-a_[2])/max(.01,b_[2]-a_[2]);return a_[0]+(b_[0]-a_[0])*f,a_[1]+(b_[1]-a_[1])*f
        return S_[-1][0],S_[-1][1]
      f=S[0]['segs'][0]['S'][0] if S[0]['segs'] else (S[0]['w'] or [-808.9,1816.4])
      for _ in range(3):await fix(f[0],f[1],m)
      r=await st()
      if r[1]=='pre':await pg.evaluate("lvDo('start');0")
      for i,s in enumerate(S):
        m=max(m,s['st'])
        # 앞 자리에서 단추를 안 누르고 걷기 시작 → "출발한 것 같아요" 가 떠야 해요
        for j,q in enumerate(s['segs']):
          step={'walk':18,'bus':160}.get(q['k'],260);n=max(2,int(q['n']/step));asked=0
          for t in range(n+1):
            await fix(*at(q['S'],q['n']*t/n),m+q['min']*t/n,nz=NZ if q['k']=='walk' else 12,acc=60 if q['k']=='metro' else None);r=await st()
            if r[0]!=s['g'] or r[1]!='go' or r[2]!=j:
              if r[4] and not asked and (t>=2 or n<4):
                k=r[4];await pg.evaluate("ppGo();0");r2=await st();asked=1
                if r2[0]==s['g']:ok+=1
                else:fals+=1;log.append(f"  엉뚱한 제안 {s['g']}{j} {t}/{n} {k} → {r2[:3]}");await pg.evaluate("g=>{const L=cdL();cdGo(L.findIndex(c=>c.a.gid===g[0]&&c.t==='go'&&c.j===g[1]))}",[s['g'],j])
          r=await st()
          if r[0]!=s['g'] or r[2]!=j or r[1]!='go':miss+=1;log.append(f"  출발을 못 알아챔 {s['g']}{j} ({round(q['n'])}m) 화면 {r}");await pg.evaluate("g=>{const L=cdL();cdGo(L.findIndex(c=>c.a.gid===g[0]&&c.t==='go'&&c.j===g[1]))}",[s['g'],j])
          m+=q['min']
          for _ in range(3):await fix(*at(q['S'],q['n']),m,acc=60 if q['k']=='metro' else None)
          r=await st()
          if r[0]!=s['g'] or r[2]!=j or r[1]!='go':auto+=1;log.append(f"  저절로 넘어감 {s['g']}{j} → {r}")
          elif not r[4].startswith('seg'):miss+=1;log.append(f"  도착을 못 알아챔 {s['g']}{j} {r}")
          else:ok+=1
          if r[0]==s['g'] and r[1]=='go':await pg.evaluate("lvDo(LI.b?'off':'arr');0")
        r=await st()
        if s['at'] and (r[0]!=s['g'] or r[1]!='at'):log.append(f"  자리 카드가 아님 {s['g']} {r}");bad+=1;await pg.evaluate("g=>{const L=cdL();cdGo(L.findIndex(c=>c.a.gid===g&&c.t==='at'))}",s['g'])
        w=s['w'] or (s['segs'][-1]['S'][-1] if s['segs'] else None);k0=(await st())[:3]
        if w and s['dw']>4 and s['at']:
          for t in range(6):
            await fix(w[0]+random.gauss(0,14),w[1]+random.gauss(0,14),m+s['dw']*t/7);r=await st()
            if r[:3]!=k0:auto+=1;log.append(f"  머무는데 넘어감 {s['g']} {k0}→{r}");break
            if r[4] and not r[4].startswith('t'):fals+=1;log.append(f"  머무는데 제안 {s['g']} {r[4]}");break
        m+=s['dw']
        if s['at'] and i+1<len(S) and not S[i+1]['segs']:await pg.evaluate("lvDo('next');0")
      print(f"{d+1}일째 맞음 {ok} 저절로 {auto} 못 알아챔 {miss} 엉뚱 {fals} 자리 {bad} {L[:3]}");print('\n'.join(log[:16]));await cx.close()
asyncio.run(main())
