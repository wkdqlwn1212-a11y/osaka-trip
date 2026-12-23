# 아무 단추나 마구 누르기: lvmonkey.py [씨앗] [횟수]
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
sd=int(sys.argv[1]) if len(sys.argv)>1 else 1;N=int(sys.argv[2]) if len(sys.argv)>2 else 700
JS=r"""async([sd,N])=>{let x=sd*7919+13;const R=()=>(x=(x*1103515245+12345)&0x7fffffff)/0x7fffffff,w=ms=>new Promise(r=>setTimeout(r,ms)),o={n:0,bad:[],h:{}},lg=[];
window.open=()=>null;navigator.share=undefined;
for(let i=0;i<N;i++){const r=R();
 if(r<.08){window.__m.m=Math.min(1435,window.__m.m+R()*25);lg.push('t'+Math.round(window.__m.m))}
 else if(r<.2&&LI&&!SIM){const L=lvL(),b=L[Math.floor(R()*L.length)],S=sgs(b),q=S.length&&R()<.5?onP(S[0].S,R()*S[0].n):b.w;if(q){const g={x:q[0]+(R()-.5)*60,z:q[1]+(R()-.5)*60};GPS={x:g.x,z:g.z,fx:g.x,fz:g.z,tx:g.x,tz:g.z,t1:0,a:20,h:null,at:Date.now()};lvPos();lg.push('gps '+b.gid)}}
 else if(r<.23){const d=Math.floor(R()*5);window.__m.d=d;window.__m.m=480+R()*840;if(SIM)simStop();LI=null;setTab('now');lg.push('day'+d)}
 else if(r<.26){simStart(Math.floor(R()*5));lg.push('sim')}
 else if(r<.265&&on3()){VI=Math.floor(R()*cdL().length);if(VI===cdI())VI=null;render();lg.push('넘김'+VI)}
 else if(r<.275&&SIM){w3To(R()*(sg3()||{n:1}).n);lg.push('밀기')}
 else if(r<.29){lvAsk(['화장실','늦었어','아무거나','순서 바꾸기','빼고 싶어','단계가 틀렸어','몇 시에 끝나','여기 아니에요'][Math.floor(R()*8)]);lg.push('ask')}
 else{const B=[...document.querySelectorAll('#ct button,#tb button,#top button,#tip button,#nv button,#pk button,#p3 button,#b3 button,#w3 button,#nt3 button,#dm button,#ln button')].filter(b=>b.offsetParent&&!/^(claude|share|meet|mic|hear)$/.test(b.dataset.lv||'')&&!b.dataset.save&&!b.dataset.off);if(!B.length){setTab('now');continue}const b=B[Math.floor(R()*B.length)];lg.push((b.dataset.lv||b.dataset.lvq||b.innerText||'').slice(0,16));const k=Object.keys(b.dataset).join();o.h[k]=(o.h[k]||0)+1;b.click()}
 o.n++;if(i%4===0)await w(8);if(R()<.35&&tab!=='now'){setTab('now')}
 const c=document.querySelector('#ct'),e=tab==='now'&&LI&&!c.hidden;if(e){const t=c.innerText.match(/.{0,30}(undefined|NaN|null|\[object|Infinity).{0,30}/);if(t&&o.bad.length<12)o.bad.push(['글',t[0],LI.g,LI.ph,lg.slice(-5)]);if(!ASK3&&!document.querySelector('.lvb button')&&!PV&&o.bad.length<12)o.bad.push(['단추 없음',LI.g,LI.ph,LI.end,lg.slice(-5)]);if(c.scrollWidth>c.clientWidth+1&&o.bad.length<12)o.bad.push(['넘침',c.scrollWidth,LI.g,LI.ph,lg.slice(-5)]);const a=lvA();if(LI.ph==='go'&&!sgs(a)[LI.j]&&!LI.tg&&o.bad.length<12)o.bad.push(['길 없음',LI.g,LI.j,lg.slice(-5)])}
 if(window.__err&&window.__err.length&&!o.e){o.e=[window.__err.slice(0,3),lg.slice(-6)]}}
return o}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,locale='ko-KR',reduced_motion='reduce');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else 'application/json')
        except Exception as e:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt)
    await cx.add_init_script("window.__err=[];addEventListener('error',e=>__err.push(e.message+' '+((e.error&&e.error.stack)||'').slice(0,300)));addEventListener('unhandledrejection',e=>__err.push('P '+(e.reason&&(e.reason.stack||e.reason.message)||'').slice(0,300)));window.__sy=60;window.__sx=30;window.__m={d:1,m:570};window.__t=()=>({d:window.__m.d,m:window.__m.m,ds:''})")
    pg=await cx.new_page();await pg.goto('https://local/plan/map2d.html#now');await asyncio.sleep(1.8)
    o=await pg.evaluate(JS,[sd,N]);print(sd,o['n'],'오류',json.dumps(o.get('e'),ensure_ascii=False)[:1500]);[print('  ',json.dumps(x,ensure_ascii=False)[:400]) for x in o['bad']];print('  ',json.dumps(sorted(o['h'].items(),key=lambda x:-x[1])[:30],ensure_ascii=False))
asyncio.run(main())
