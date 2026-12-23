# 모든 쪽에서 지도를 크게 했다 줄이고, 누르고, 뒤로: 지도 숫자가 깨지지 않는지
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
JS='''async(r)=>{const w=ms=>new Promise(f=>setTimeout(f,ms)),o=[],ok=t=>{if(!isFinite(V.x+V.z+V.s)){o.push(t+' 숫자 깨짐');V.x=0;V.z=0;V.s=.2}else if(!ROUTES.length&&!CUR.length)o.push(t+' 지도에 아무것도 없음');else if(CUR.length){const n=CUR.filter(c=>{const x=sx(c.x),y=sy(c.z);return x>-5&&x<W+5&&y>-5&&y<H+5}).length;if(!n)o.push(t+' 번호가 화면 밖')}};
 rtGo(r);await w(110);ok('엶');const m=document.querySelector('#hd [data-mp],#ph [data-mp]');if(m){m.click();await w(60);ok('크게');for(let i=0;i<3;i++){const c=clus().filter(c=>!c.dot&&c.x>20&&c.x<W-20&&c.y>90&&c.y<H-visH()-20)[i];if(c){tap(c.x,c.y);await w(50);ok('크게 '+i)}}rtGo(r);await w(80);ok('다시')}
 for(const e of [...document.querySelectorAll('#ct [data-io],#ct [data-sx]')].slice(0,40)){if(!e.isConnected)continue;e.click();await w(15);ok('줄');}
 return{r,e:[...new Set(o)].slice(0,4)}}'''
async def main():
  W,H=map(int,sys.argv[1].split('x'));RM=sys.argv[2] if len(sys.argv)>2 else 'reduce'
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,has_touch=True,is_mobile=W<900,locale='ko-KR',reduced_motion=RM);L=[];B=0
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
      v=await pg.evaluate(JS,r)
      if v['e'] or L:B+=1;print(v,L[:2]);L.clear()
    print(W,H,RM,'쪽',len(RT),'문제',B);await b.close()
asyncio.run(main())
