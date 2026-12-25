# 상품 쪽: 넘침, 잘린 글자, 깨진 사진
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
JS='''()=>{const W=innerWidth,o=[];const ct=document.querySelector('#ct');
for(const e of ct.querySelectorAll('button,a,b,small,em,u,i,span,p,h2,h3')){const r=e.getBoundingClientRect();if(!r.width||!r.height)continue;if(r.right>W+1||r.left<-1)o.push(['밖',e.className||e.tagName,(e.textContent||'').slice(0,30),Math.round(r.right)]);if(e.children.length===0&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflow!=='visible')o.push(['잘림',e.className||e.tagName,(e.textContent||'').slice(0,30)]);if(parseFloat(getComputedStyle(e).fontSize)<11.4&&e.children.length===0&&e.textContent.trim())o.push(['작음',e.className,e.textContent.slice(0,20),getComputedStyle(e).fontSize])}
const cats=[...ct.querySelectorAll('.cats b')].filter(b=>b.scrollWidth>b.clientWidth+1).map(b=>b.textContent);if(cats.length)o.push(['칸 잘림',cats.join('|')]);
return{h:ct.scrollHeight,n:ct.querySelectorAll('.pgr').length,o:o.slice(0,8)}}'''
async def main():
  W,H=map(int,sys.argv[1].split('x'));bad=[];n=0
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=W<800,locale='ko-KR',reduced_motion='reduce')
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:bad.append('404 '+u[-40:]);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:bad.append('ERR '+str(e)[:200]))
    await pg.goto('https://local/plan/map2d.html#day3');await asyncio.sleep(2)
    ks=await pg.evaluate("G.pr.map(s=>s.k)");pl=await pg.evaluate("[...new Set(Object.values(G.px).flatMap(x=>(x[4]||'').split(' ')).filter(Boolean))]")
    miss=await pg.evaluate("[...new Set(Object.values(G.px).flatMap(x=>(x[4]||'').split(' ')).filter(Boolean))].filter(k=>!plG(k))")
    for r in ['prod/'+k for k in ks]+['prod/@'+k for k in pl]:
      await pg.evaluate(f"rtGo({json.dumps(r)})");await asyncio.sleep(.35);q=await pg.evaluate(JS);n+=1
      if q['o']:print(r,q)
      if r.startswith('prod/') and '@' not in r:
        g=await pg.evaluate("[...document.querySelectorAll('[data-pkd]')].length")
        for i in range(1,g):
          await pg.evaluate(f"[...document.querySelectorAll('[data-pkd]')][{i}].click()");await asyncio.sleep(.12);q=await pg.evaluate(JS);n+=1
          if q['o'] or not q['n']:print(r,i,q)
    print('본 쪽',n,'없는 장소',miss,'오류',bad[:5]);await b.close()
asyncio.run(main())
