import asyncio,json,sys
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  async with async_playwright() as p:
    b=await (p.webkit.launch() if sys.argv[1]=='w' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']))
    for W,H in[tuple(map(int,sys.argv[2].split('x')))]:
      cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,has_touch=True,is_mobile=W<800,locale='ko-KR',reduced_motion='reduce');L=[]
      async def rt(r):
        u=r.request.url.split('?')[0].split('#')[0]
        if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
        elif u.startswith('http://local/plan/'):
          try:await r.fulfill(path=R+u[18:],content_type='text/html' if u.endswith('html') else 'application/json')
          except Exception as e:L.append('404 '+u);await r.abort()
        else:await r.abort()
      await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]+str(e.stack)[:300]));pg.on('console',lambda m:m.type=='error' and L.append(m.text[:200]))
      await pg.goto('http://local/plan/map2d.html#day1');await asyncio.sleep(2)
      r=await pg.evaluate("""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),o={steps:0,nav:0,ins:0,wide:[],empty:[]};const chk=n=>{const c=document.querySelector('#ct');if(c&&!c.hidden){if(c.scrollWidth>c.clientWidth+2)o.wide.push(n+' '+c.scrollWidth+'>'+c.clientWidth);if(/undefined|NaN|null|\\[object/.test(c.innerText))o.empty.push(n+' '+(c.innerText.match(/.{0,20}(undefined|NaN|null|\\[object).{0,20}/)||[''])[0])}};
       for(let d=0;d<5;d++){toDay(d);setSnap('half');render();await w(60);chk('일정'+d);for(const a of DY[d].L){let b=document.querySelector('[data-k="'+d+'-'+a.i+'"] .hd');if(!b){for(const x of[...document.querySelectorAll('[data-gg]')]){document.querySelector('[data-gg="'+x.dataset.gg+'"]')?.click();await w(5)}b=document.querySelector('[data-k="'+d+'-'+a.i+'"] .hd')}b.click();await w(25);chk('단계'+d+'-'+a.i);o.steps++}
        for(let k=0;k<DY[d].seg.length;k++){document.querySelector('#as [data-ar="'+k+'"]').click();await w(30)}document.querySelector('#ar [data-ar="-1"]').click();await w(20);
        for(const a of DY[d].L)if(turnsOf(a).length){startNav(a.i);for(let k=0;k<nav.T.length;k++){if(/undefined|NaN/.test(document.querySelector('#nv').innerText))o.empty.push('길'+a.i);nav.k=k;navGo();o.nav++}navStop();await w(5)}}
       vf='';toAll();setSnap('half');render();chk('전체');for(const q of DY)for(const c of q.C){document.querySelector('[data-oc="'+c.d+'-'+c.k+'"]').click();await w(10);chk('덩어리'+c.d+c.k);for(const a of c.L){let b=document.querySelector('[data-k="'+c.d+'-'+a.i+'"] .hd');if(!b){document.querySelectorAll('[data-gg]').forEach(x=>x.click());b=document.querySelector('[data-k="'+c.d+'-'+a.i+'"] .hd')}if(b.getAttribute('aria-expanded')!=='true')b.click();await w(8);chk('전체단계'+c.d+'-'+a.i);o.all=(o.all||0)+1}}document.querySelector('[data-fold]').click();if(document.querySelector('.oo'))o.empty.push('안 접힘');
       for(const v of['e','s']){for(let d=-1;d<5;d++){vf=v;d<0?toAll():toDay(d);setSnap('half');render();chk('거르기'+v+d);for(const x of[...document.querySelectorAll('[data-fd]')].map(x=>x.dataset.fd)){document.querySelector('[data-fd="'+x+'"]').click();chk('먹'+x);o.fd=(o.fd||0)+1}for(const x of[...document.querySelectorAll('[data-bo]')].map(x=>x.dataset.bo)){document.querySelector('[data-bo="'+x+'"]').click();chk('담'+x);o.bo=(o.bo||0)+1}for(const x of[...document.querySelectorAll('[data-sp]')].map(x=>x.dataset.sp)){document.querySelector('[data-sp="'+x+'"]').click();o.sp=(o.sp||0)+1}if(/undefined|NaN|null/.test(document.querySelector('#ct').innerText+document.querySelector('#tip').innerText))o.empty.push('글자'+v+d);await w(10)}}vf='';fk='';
       for(const q of G.in){openIn(q.k);await w(30);chk(q.k);for(let i=0;i<q.v.length;i++){pickIn(i);await w(8);chk(q.k+i);o.ins++}}
       for(const q of G.pr){goProd(q.k);chk('물건'+q.k);for(const k of q.g){pgK=k.n;render();chk('물건'+q.k+k.n)}pgK=''}for(const s of['eat','shop','prod','in','find']){setTab('place',s);await w(60);chk(s)}for(const x of['나','동생','부모님','선물']){setTab('place','shop');who=x;render();chk('쇼핑'+x)}who='';
       for(const e of document.querySelectorAll('x'));setTab('place','eat');for(const a of G.eat)for(const v of a.v)if(v.xz){pickP(v);await w(5)}
       setTab('help');document.querySelectorAll('details').forEach(x=>x.open=true);await w(50);chk('도움');for(const k of G.st.k){setTab('place','shop');openKat(k.k);chk('종류'+k.k);for(const z of G.st.z){zon=z[0];render();chk(k.k+z[0])}zon='';kat='plan'}setTab('help');for(let i=0;i<G.tx.length;i++){txi=i;render();await w(10)}txi=-1;
       for(let d=0;d<5;d++)for(const m of[430,560,700,840,980,1120,1260]){PV={d,m};setTab('now');await w(20);chk('지금'+d+m);for(const h of['late','line','rain','tired','lost','talk']){HP=h;render();chk('지금'+d+m+h)}HP=''}PV=null;return o}""")
      print(W,json.dumps(r,ensure_ascii=False)[:1500],L[:8]);await cx.close()
asyncio.run(main())
