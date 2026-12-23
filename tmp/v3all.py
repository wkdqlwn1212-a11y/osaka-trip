# 닷새 모든 카드를 펼치고 접어 보며 넘친 글자 · 잘린 글자 · 오류 찾기: v3all.py [w|c] WxH [-s] 날...
import asyncio,sys,json,os
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
CK="""()=>{const o=[],q=(s,r=document)=>[...r.querySelectorAll(s)].filter(e=>e.offsetParent);const vw=innerWidth;
 for(const e of q('#pl *,#nt3 *,#w3 *')){const r=e.getBoundingClientRect();if(r.width&&(r.right>vw+1||r.left<-1)&&!e.closest('svg'))o.push('밖 '+(e.className||e.tagName)+' '+(e.textContent||'').slice(0,24))}
 for(const e of q('#pl b,#pl p,#pl small,#pl span'))if(e.scrollWidth>e.clientWidth+2&&e.clientWidth&&getComputedStyle(e).overflow!=='visible')o.push('넘침 '+e.textContent.slice(0,30));
 for(const e of q('#pl .rs>div>small'))if(e.scrollHeight>e.clientHeight+3)o.push('잘림(표지판) '+e.textContent.slice(0,60));
 const c=document.querySelectorAll('.k3')[VI??cdI()];if(c&&c.offsetParent){for(const e of c.querySelectorAll('h2'))if(e.scrollHeight>e.clientHeight+3)o.push('잘림(카드) '+e.textContent.slice(0,70));for(const e of c.querySelectorAll('.tm'))if(e.scrollWidth>e.clientWidth+1)o.push('잘림(시각) '+e.textContent);const r=c.getBoundingClientRect(),t=document.querySelector('#tb').getBoundingClientRect();if(r.bottom>t.top+2)o.push('카드가 탭에 가림 '+Math.round(r.bottom-t.top));for(const b of c.querySelectorAll('.b3 button')){const k=b.getBoundingClientRect();if(k.right>vw-8||b.scrollWidth>b.clientWidth+1)o.push('단추 넘침 '+b.textContent)}}
 const pl=document.querySelector('#pl').getBoundingClientRect(),sh=document.querySelector('#sh').getBoundingClientRect();return{o,pl:Math.round(pl.height),map:Math.round(sh.top-pl.bottom),t:document.querySelector('#pl').innerText.replace(/\\n+/g,' ').slice(0,70),c:c?c.innerText.replace(/\\n+/g,' ').slice(0,90):''}}"""
CD="""()=>{const c=document.querySelector('#ct'),o=[];const vw=innerWidth;for(const e of c.querySelectorAll('*')){const r=e.getBoundingClientRect();if(r.width&&r.right>vw+1&&!e.closest('.h3p')&&!e.closest('.tz')&&!e.closest('svg')&&!e.closest('.qs'))o.push('밖 '+(e.className||e.tagName)+' '+(e.textContent||'').slice(0,20))}const t=c.innerText;if(/undefined|NaN|\\[object|null/.test(t))o.push('이상한 글자 '+/.{0,20}(undefined|NaN|\\[object|null).{0,20}/.exec(t)[0]);const b=c.querySelector('.lvb');if(!b)o.push('단추 없음');return{o,h:c.scrollHeight}}"""
async def main():
  a=sys.argv[1:];eng=a[0];W,H=map(int,a[1].split('x'));a=a[2:];sh=0
  if a and a[0]=='-s':sh=1;a=a[1:]
  days=[int(x) for x in a] or [0,1,2,3,4];os.makedirs('/tmp/v3a',exist_ok=True)
  async with async_playwright() as p:
    b=await (p.webkit.launch() if eng=='w' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']))
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,has_touch=True,is_mobile=W<900,locale='ko-KR',reduced_motion='reduce');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]+str(getattr(e,'stack',''))[:300]))
    await pg.goto('https://local/plan/map2d.html#now');await asyncio.sleep(1.8);bad=0;mn=9999;n=0
    for d in days:
      await pg.evaluate(f'simStart({d});0');await asyncio.sleep(.3);N=await pg.evaluate('cdL().length')
      for i in range(N):
        await pg.evaluate(f"setSnap('peek');cdGo({i});0")
        S=[None]
        k=await pg.evaluate("()=>{const c=vc3(),s=seg_(c);return[c.t,c.a.gid,s?s.k:'',s?s.n:0,c.t==='at'?atDo(c.a).length:0]}")
        if k[0]=='go' and k[2]=='walk':S=[None,'w3To(sg3().n*.45)','w3To(sg3().n)']
        elif k[0]=='go':S=[None,"lvDo('on')",'w3To(sg3().n*.5)','w3To(sg3().n)']
        elif k[0]=='at':S=[None]+["lvDo('ok')"]*k[4]
        for j,q in enumerate(S):
          if q:await pg.evaluate(q+';0')
          await asyncio.sleep(.05);r=await pg.evaluate(CK);n+=1;mn=min(mn,r['map'])
          if r['o']:bad+=1;print(f"{d+1}-{i:02d}.{j} {k[1]} {k[0]}",r['o'][:4],'|',r['t'])
          if sh and j<2:await asyncio.sleep(.8);await pg.screenshot(path=f'/tmp/v3a/{d}_{i:02d}_{j}.png')
        await pg.evaluate("up3s();0");await asyncio.sleep(.03);r=await pg.evaluate(CD)
        if r['o']:bad+=1;print(f"{d+1}-{i:02d} 펼침 {k[1]} {k[0]}",r['o'][:4])
      print('--',d+1,'일째',N,'장')
    print('본 화면',n,'문제',bad,'지도 최소 높이',mn,L[:6])
asyncio.run(main())
