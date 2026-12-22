# 누른 줄이 제자리에 있는지, 판 높이가 그대로인지: 전체 · 날짜 다섯 · 거르기 둘 × 판 두 높이
import asyncio,json,sys
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode()
R='/home/claude/osaka-trip/plan/'
JS='''async(q)=>{const c=document.querySelector('#ct'),W=ms=>new Promise(r=>setTimeout(r,ms)),bad=[];let n=0;const keyOf=e=>e.dataset.oc?`[data-oc="${e.dataset.oc}"]`:e.dataset.fd?`[data-fd="${e.dataset.fd}"]`:e.dataset.bo?`[data-bo="${e.dataset.bo}"]`:e.dataset.gg?`[data-k="${e.dataset.gg}"] .hd,[data-gk="${e.dataset.gg}"] .hd`:e.dataset.s!=null?`[data-k="${e.dataset.sd}-${e.dataset.s}"] .hd`:'';
 const L=[...c.querySelectorAll(q)].map(keyOf).filter(Boolean);
 for(const k of [...new Set(L)]){let e=c.querySelector(k);if(!e)continue;e.scrollIntoView({block:'center'});await W(15);const y=e.getBoundingClientRect().top,h=document.querySelector('#sh').getBoundingClientRect().top,s=snap;e.click();await W(20);e=c.querySelector(k);n++;if(!e){bad.push(k+' 사라짐');continue}const y2=e.getBoundingClientRect().top,h2=document.querySelector('#sh').getBoundingClientRect().top;if((e.matches('.fx,[data-bo]')&&Math.abs(y2-y)>8)||y2<h||y2>innerHeight-90||s!==snap||Math.abs(h2-h)>1)bad.push(k+' '+Math.round(y2-y)+' '+s+'>'+snap)}
 return[n,bad]}'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader']);cx=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,locale='ko-KR',reduced_motion='reduce');E=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('http://local/plan/'):
        try:await r.fulfill(path=R+u[18:],content_type='text/html' if u.endswith('html') else 'application/json')
        except Exception:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:E.append(str(e)[:300]));await pg.goto('http://local/plan/map2d.html#all');await asyncio.sleep(1.8);T=0
    for sn in('full','half'):
      for v in('all','day1','day2','day3','day4','day5','food','buy'):
        await pg.evaluate(f"(()=>{{const v='{v}';vf=v==='food'?'e':v==='buy'?'s':'';if(/^day/.test(v)){{vf='';toDay(+v[3]-1,{{now:1}})}}else toAll({{now:1}});setSnap('{sn}');render()}})()");await asyncio.sleep(.4)
        for q in('.oc','.hd','.fx.f','[data-bo]'):
          n,bad=await pg.evaluate(JS,q);T+=n
          if bad:print(sn,v,q,n,bad[:6])
          if q=='.oc' and v=='all':
            for k in('0-0','1-1','2-2','3-0','3-1','4-0'):
              await pg.evaluate(f"(()=>{{oc='';const e=document.querySelector('[data-oc=\"{k}\"]');if(e)e.click()}})()");await asyncio.sleep(.05)
              for q2 in('.oo .hd','.oo .fx.f'):
                n,bad=await pg.evaluate(JS,q2);T+=n
                if bad:print(sn,v,k,q2,n,bad[:6])
    print('누른 횟수',T,'오류',E[:5])
asyncio.run(main())
