# 아무 데나 누르고 뒤로 가기 섞기: navmonkey.py [c|w] WxH 씨앗 횟수 [여행날 d,m]
import asyncio,sys,json,random
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  eng=sys.argv[1];W,H=map(int,sys.argv[2].split('x'));sd=int(sys.argv[3]);N=int(sys.argv[4]);day=sys.argv[5] if len(sys.argv)>5 else ''
  random.seed(sd);TR=[];bad=[];n=0;seen={};lg=[]
  async with async_playwright() as p:
    b=await (p.webkit.launch() if eng=='w' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']))
    cx=await b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=eng=='c' and W<800,locale='ko-KR',reduced_motion='reduce',service_workers='block');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else 'application/json' if u.endswith('json') else None)
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt)
    if day:d,m=day.split(',');await cx.add_init_script("window.__m={d:%s,m:%s};window.__t=()=>({d:window.__m.d,m:window.__m.m,ds:''})"%(d,m))
    await cx.add_init_script("window.open=()=>null;navigator.share=undefined;try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}")
    pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]+' '+str(getattr(e,'stack',''))[:260]));await pg.goto('https://local/plan/map2d.html');await asyncio.sleep(1.8)
    PICK="""r=>{const vh=innerHeight,B=[...document.querySelectorAll('#ph button,#hd button,#cap button,#ct button,#tb button,#days button,#ar button,#tip button,#nv button,#pk button,#p3 button,#fab button,#cl')].filter(b=>{if(!b.offsetParent||b.disabled||b.dataset.save||b.dataset.off||b.dataset.ins||/^(claude|share|meet|mic|hear|pocket|voice)$/.test(b.dataset.lv||''))return 0;const q=b.getBoundingClientRect();return q.bottom>4&&q.top<vh-4&&q.width>2});if(!B.length)return'없음';const b=B[Math.floor(r*B.length)],t=(b.innerText||b.getAttribute('aria-label')||'').slice(0,18).replace(/\\n/g,' ');b.click();return t}"""
    ST="""()=>{const c=$('#ct'),ph=$('#hd').hidden?$('#ph'):$('#hd');return{h:decodeURIComponent(location.hash),tab,snap,t:ph.hidden?'':(ph.querySelector('h1')||{}).innerText||'',bk:ph.hidden?null:(ph.querySelector('.bkb')||{}).innerText||'',root:!ph.hidden&&!!hdI().root,big:!$('#big').hidden,nav:!!nav,n:HSN,len:HSS.length,sync:HSP?1:HSS.join()===HSB.slice(0,HSN+1).join()&&history.state&&history.state.n===HSN?1:0,of:c.hidden?0:c.scrollWidth-c.clientWidth,bad:c.hidden?'':(c.innerText.match(/.{0,20}(undefined|NaN|\\[object).{0,20}/)||[''])[0],top:c.hidden?0:Math.round(c.getBoundingClientRect().top),pb:$('#ph').hidden?0:Math.round($('#ph').getBoundingClientRect().bottom),nod:document.body.classList.contains('nod'),vok:innerWidth>=820||Math.abs(vh-SN[snap]())<4,hid:c.hidden&&snap!=='peek',dv:!!$('#days').offsetParent}}"""
    for i in range(N):
      r=random.random()
      try:
        if r<.22 and (await pg.evaluate("HSS.length"))>2:
          a=await pg.evaluate(ST);h0=await pg.evaluate('JSON.stringify([HSS.slice(-6),HSN,history.state])');await pg.evaluate("history.back()")
          for _ in range(12):
            await asyncio.sleep(.12);s=await pg.evaluate(ST)
            if s['h']!=a['h'] or a['big'] or a['nav']:break
          lg.append('뒤로')
          if a['h']==s['h'] and not a['big'] and not a['nav']:bad.append(('뒤로 안 움직임',a['h'],a['n'],s['n'],lg[-5:],h0,await pg.evaluate('JSON.stringify([HSS.slice(-6),HSN,history.state])')))
        elif r<.3:await pg.evaluate("$('#ct').scrollTop+=400");lg.append('밀기')
        elif r<.34 and W<820:await pg.evaluate("setSnap(['peek','half','full'][Math.floor(Math.random()*3)]);render();0");lg.append('시트')
        else:lg.append(await pg.evaluate(PICK,random.random()))
        await asyncio.sleep(.03);s=await pg.evaluate(ST);TR.append((lg[-1],s['h'],s['n'],s['snap']));n+=1;seen[s['h']]=1
        if s['of']>2:bad.append(('넘침',s['h'],s['of'],lg[-3:]))
        if not s['sync']:
          await asyncio.sleep(.3);s=await pg.evaluate(ST)
          if not s['sync']:bad.append(('기록 어긋남',s['h'],await pg.evaluate('JSON.stringify([HSS,HSB,HSN,history.state])'),lg[-4:]))
        if not s['vok'] or s['hid']:bad.append(('높이 어긋남',s['h'],s['snap'],s['vok'],s['hid'],lg[-4:]))
        if s['bad']:bad.append(('글',s['bad'],s['h'],lg[-3:]))
        if s['t'] and not s['root'] and not s['bk']:bad.append(('돌아갈 곳 없음',s['h'],s['t'],lg[-4:]))
        if W<820 and s['dv'] and s['nod']:bad.append(('날짜 줄',s['h']))
        if s['pb'] and s['top'] and abs(s['top']-s['pb'])>14 and s['snap']!='peek':bad.append(('머리 줄과 목록 어긋남',s['h'],s['pb'],s['top'],lg[-3:]))
      except Exception as e:bad.append(('예외',str(e)[:160],lg[-6:]));break
      if bad and not getattr(main,'s',0):main.s=1;print('자취',TR[-14:])
      if len(bad)>12:break
    print(eng,W,H,'씨앗',sd,'누름',n,'본 화면',len(seen),'문제',len(bad),L[:4])
    for x in bad[:10]:print('  ',x)
    await b.close()
asyncio.run(main())
