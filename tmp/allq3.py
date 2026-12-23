# 새 화면: 모든 단계 길 안내 · 지도 덩어리 · 거르기 · 물건 쪽 확인: allq3.py [c|w] WxH
import asyncio,json,sys
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
JS="""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),o={steps:0,nav:0,wide:[],bad:[]};
 const chk=n=>{const c=document.querySelector('#ct');if(c&&!c.hidden){if(c.scrollWidth>c.clientWidth+2)o.wide.push(n+' '+c.scrollWidth+'>'+c.clientWidth);if(/undefined|NaN|null|\\[object/.test(c.innerText))o.bad.push(n+' '+(c.innerText.match(/.{0,20}(undefined|NaN|null|\\[object).{0,20}/)||[''])[0])}};
 for(let d=0;d<5;d++){rtGo('day'+(d+1));await w(40);chk('하루'+d);rtGo('day'+(d+1)+'/t');await w(40);chk('시간표'+d);
  for(const a of DY[d].L){const p=a.P;if(!p){o.bad.push('장소 없음 '+a.gid);continue}rtGo('p/'+p.k+'/o');await w(12);chk('순서 '+a.gid);const r=document.querySelector('#ct').innerText;o.steps++;
   if(turnsOf(a).length){startNav(a.i);for(let k=0;k<nav.T.length;k++){if(/undefined|NaN/.test(document.querySelector('#nv').innerText))o.bad.push('길'+a.gid);nav.k=k;navGo();o.nav++}navStop();await w(4)}}}
 return o}"""
async def main():
  async with async_playwright() as p:
    b=await (p.webkit.launch() if sys.argv[1]=='w' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']))
    W,H=map(int,sys.argv[2].split('x'));cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,has_touch=True,is_mobile=W<800 and sys.argv[1]=='c',locale='ko-KR',reduced_motion='reduce',service_workers='block');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('http://local/plan/'):
        try:await r.fulfill(path=R+u[18:],content_type='text/html' if u.endswith('html') else 'application/json')
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]+str(e.stack)[:300]));pg.on('console',lambda m:m.type=='error' and 'ERR_FAILED' not in m.text and L.append(m.text[:200]))
    await pg.goto('http://local/plan/map2d.html#day1');await asyncio.sleep(2)
    r=await pg.evaluate(JS);print(W,json.dumps(r,ensure_ascii=False)[:1500],L[:8]);await b.close()
asyncio.run(main())
