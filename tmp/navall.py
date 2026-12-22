# 전체 화면에서 다른 날 단계의 길 안내 · 지도 단추가 그 날 것으로 뜨는지
import asyncio,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
JS=r"""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),o={nav:0,show:0,bad:[]};
for(let d=0;d<5;d++)for(const a of DY[d].L){if(a.skip)continue;
 for(const kind of ['nav','show']){toAll({now:1,snap:'full'});day=(d+2)%5;OC={};OP={};const ck=ckOf(d,a.i);if(ck)OC[ck]=true;OP[d+'-'+a.i]=1;GG[d+'-'+a.i]=1;render();
  const el=[...document.querySelectorAll(`#ct [data-k="${d}-${a.i}"] [data-${kind}]`)][0];if(!el)continue;el.click();await w(5);o[kind]++;
  if(kind==='nav'){if(!nav||nav.a!==a)o.bad.push([kind,a.gid,nav&&nav.a.gid]);navStop()}else if(DY[day].L[sel]!==a)o.bad.push([kind,a.gid,day,sel])}}
return o}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader'])
    for W,H in((390,844),(1180,820)):
      cx=await b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=W<900,locale='ko-KR',reduced_motion='reduce');L=[]
      async def rt(r):
        u=r.request.url.split('?')[0].split('#')[0]
        if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
        elif u.startswith('https://local/plan/'):
          try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else 'application/json')
          except Exception as e:await r.abort()
        else:await r.abort()
      await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]))
      await pg.goto('https://local/plan/map2d.html#all');await asyncio.sleep(1.8)
      o=await pg.evaluate(JS);print(W,o['nav'],o['show'],o['bad'][:12],len(o['bad']),L[:3]);await cx.close()
asyncio.run(main())
