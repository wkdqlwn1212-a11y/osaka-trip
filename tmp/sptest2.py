# 위 지도 · 아래 글: 모든 쪽의 모든 줄에서 그 자리와 길이 지도 칸 안에 들어오는지. sptest.py c|w WxH
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
JS='''async(r)=>{const w=ms=>new Promise(f=>setTimeout(f,ms));rtGo(r);await w(90);const o=[];if(!spO())return{r,e:'나눔 화면이 아님 '+snap,n:0};const R=foRows(),n=R.length;if($('#cap').hidden||$('#hd').hidden)o.push('줄 없음');
 const top=$('#hd').getBoundingClientRect().bottom,bot=$('#cap').getBoundingClientRect().top+20;if(!CUR.length&&!ROUTES.length)o.push('지도에 표시가 없음');let m=0;
 for(let i=0;i<foRows().length;i++){const e=foRows()[i],k=foK(e);if(!k){o.push('열쇠 없음 '+i);continue}const d=foD(k);if(!d){o.push('자료 없음 '+k);continue}foScr(e,1);const p=foPick();if(p!==e&&foK(p)!==k&&$('#ct').scrollTop>1&&$('#ct').scrollTop<$('#ct').scrollHeight-$('#ct').clientHeight-1)o.push('읽는 줄 어긋남 '+k+' → '+foK(p));foSet(e,1);
  const v=innerHeight-visH();const F_=d.F&&d.F.length?d.F[d.F.length-1]:null;for(const q of F_?[...F_.w,...F_.L.flatMap(s=>[s.p[0],s.p[s.p.length-1]])]:[...(d.w&&!d.L.length?[d.w]:[]),...d.L.flatMap(s=>[s.p[0],s.p[s.p.length-1]])]){const x=sx(q[0]),y=sy(q[1]);if(!d.day&&(x<4||x>W-4||y<top-4||y>v-4)){o.push('화면 밖 '+k+' '+Math.round(x)+','+Math.round(y));break}}
  if((d.w||d.L.length)&&!d.day)m++;if(!d.day&&!CUR.some(c=>c.on)&&!ROUTES.some(q=>q.on)&&(d.w||d.L.length))o.push('고른 표시 없음 '+k)}
 return{r,n,m,e:o.slice(0,4).join(' / ')+(o.length>4?` 외 ${o.length-4}`:'')}}'''
async def main():
  eng=sys.argv[1];W,H=map(int,sys.argv[2].split('x'));B=0;T=0
  async with async_playwright() as p:
    b=await(p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']) if eng=='c' else p.webkit.launch())
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,has_touch=True,is_mobile=eng=='c',locale='ko-KR',reduced_motion='reduce');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]+str(getattr(e,'stack',''))[:300]))
    await pg.goto('https://local/plan/map2d.html#all');await asyncio.sleep(2)
    RT=await pg.evaluate("['all',...[1,2,3,4,5].flatMap(d=>['day'+d,'day'+d+'/t']),...plA().flatMap(q=>tbL(q).map(t=>`p/${q.k}/${t}`)),'fam','eat','shop',...G.st.k.map(k=>k.k),...G.in.map(k=>k.k)]")
    for r in RT:
      v=await pg.evaluate(JS,r);T+=v['n']
      if v['e'] or L:B+=1;print(v,L[:2]);L.clear()
    for k in await pg.evaluate("G.st.k.map(k=>k.k)"):
      for z in await pg.evaluate("(k)=>katZ(k).map(z=>z[0])",k):
        v=await pg.evaluate("async([k,z])=>{rtGo(k,{z});return await ("+JS+")(k+'')}",[k,z]) if 0 else await pg.evaluate(JS.replace("rtGo(r);","rtGo(r[0],{z:r[1]});"),[k,z]);T+=v['n']
        if v['e'] or L:B+=1;print(v,L[:2]);L.clear()
    print(eng,W,H,'쪽',len(RT),'줄',T,'문제',B);await b.close()
asyncio.run(main())
