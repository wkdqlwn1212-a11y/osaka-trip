# 모든 장소 · 칸 · 찾기 · 도움 쪽: 넘침, 오류, 길이
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
CH='''(open)=>{const c=$('#ct'),W=innerWidth,o=[],r0=c.getBoundingClientRect();const vis=e=>{const s=getComputedStyle(e);return s.visibility!=='hidden'&&s.display!=='none'};
 if(open){for(const b of c.querySelectorAll('.fg[aria-expanded=false]')){}}
 for(const e of [...c.querySelectorAll('*'),...document.querySelectorAll('#ph *,#hd *,#cap *')]){if(!vis(e))continue;const r=e.getBoundingClientRect();if(!r.width||!r.height)continue;const inS=e.closest('.chs,.qs,.cm,canvas,svg');if(inS)continue;if(r.right>r0.right+1||r.left<r0.left-1)o.push(['넘침',e.tagName+'.'+(e.className.baseVal??e.className),(e.textContent||'').trim().slice(0,30),Math.round(r.right-r0.right)]);
  if(e.scrollWidth>e.clientWidth+2&&e.clientWidth&&getComputedStyle(e).overflowX!=='visible'&&!/ell|chs/.test(e.className)&&!e.closest('.bkb'))o.push(['잘림',e.tagName+'.'+e.className,(e.textContent||'').trim().slice(0,40),e.scrollWidth-e.clientWidth])}
 for(const e of c.querySelectorAll('button,a')){const r=e.getBoundingClientRect();if(r.height&&r.height<36&&vis(e))o.push(['작은 단추',e.className,(e.textContent||'').trim().slice(0,24),Math.round(r.height)])}
 const t=c.innerText;for(const w of['undefined','NaN','[object','null'])if(t.includes(w))o.push(['글자',w]);if(c.innerText.trim().length<8)o.push(['비었음']);
 return{o:o.slice(0,6),n:o.length,k:+(c.scrollHeight/c.clientHeight).toFixed(1)}}'''
async def main():
  eng=sys.argv[1];W,H=map(int,sys.argv[2].split('x'))
  async with async_playwright() as p:
    b=await(p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']) if eng=='c' else p.webkit.launch())
    kw=dict(viewport={'width':W,'height':H},device_scale_factor=1,locale='ko-KR',reduced_motion='reduce')
    if W<900:kw.update(has_touch=True,is_mobile=True)
    cx=await b.new_context(**kw);L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]+str(getattr(e,'stack',''))[:300]))
    await pg.goto('https://local/plan/map2d.html#all',wait_until='commit');await asyncio.sleep(1.8)
    RT=await pg.evaluate("[...plA().flatMap(q=>tbL(q).map(t=>`p/${q.k}/${t}`)),'all',...[1,2,3,4,5].flatMap(d=>['day'+d,'day'+d+'/t']),'food','buy','find','eat','shop',...G.pr.map(s=>'prod/'+s.k),'fam','in','near',...G.st.k.map(k=>k.k),...G.in.map(k=>k.k),'help',...HPL.map(h=>'help/'+h[0])]")
    bad=0;long=[]
    for r in RT:
      for op in (0,1):
        if op and not r.startswith('p/'):continue
        # op=1: 묶음을 다 펼치고 줄을 하나씩 다 펼친 채로
        await pg.evaluate("(a)=>{const[r,op]=a;pgI='';rtGo(r);if(op){const q=plG(pgP);(q.p.T[pgT]||[]).forEach((g,i)=>{if(g.f||g.b)GOF[pgP+pgT+i]=1});render()}}",[r,op])
        q=await pg.evaluate(CH,op)
        if op==0 and r.startswith('p/'):long.append((q['k'],r))
        if q['n'] or L:bad+=1;print(r,'펼침' if op else '',q['n'],q['o'],L[:2]);L.clear()
        if op:
          n=await pg.evaluate("itL(plG(pgP).p,pgT).length")
          for i in range(n):
            await pg.evaluate("(i)=>{const x=itL(plG(pgP).p,pgT)[i];pgI=x[0];render()}",i)
            q=await pg.evaluate(CH,op)
            if q['n'] or L:bad+=1;print(r,'줄',i,q['n'],q['o'],L[:2]);L.clear()
          await pg.evaluate("for(const k in GOF)delete GOF[k];pgI=''")
    for r in await pg.evaluate("[...G.pr.map(s=>'prod/'+s.k),...G.st.k.map(k=>k.k)]"):
      n=await pg.evaluate("(r)=>{rtGo(r);return document.querySelectorAll('#ph .cats button').length}",r)
      for i in range(n):
        await pg.evaluate("(i)=>{const b=document.querySelectorAll('#ph .cats button')[i];b.click()}",i)
        q=await pg.evaluate(CH,0);k=await pg.evaluate("[document.querySelectorAll('#ph .cats button[aria-pressed=true]').length,$('#ct').scrollTop]")
        if q['n'] or L or k!=[1,0]:bad+=1;print(r,'칸',i,q['n'],q['o'],k,L[:2]);L.clear()
    print(eng,W,H,len(RT),'쪽 문제',bad);long.sort(reverse=True);print('긴 쪽',long[:14]);import collections;print('한 화면 안',sum(1 for k,_ in long if k<=1.05),'/',len(long),'두 화면 안',sum(1 for k,_ in long if k<=2))
    await b.close()
asyncio.run(main())
