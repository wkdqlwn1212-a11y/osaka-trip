# 동네 안내 시험: zt.py c 390x760
import sys
exec(open('/tmp/ds.py').read().split("async def main():")[0])
JS='''async()=>{const w=ms=>new Promise(f=>setTimeout(f,ms)),B=[],ok=(c,t)=>{if(!c)B.push(t)};let n=0,np=0,ov=0,oc=0,cd=0,nd=0,mt=0;
const BH=()=>MOB2()?H-shB():H;const idle=async()=>{for(let i=0;i<60;i++){await w(40);if(!an&&!hop&&!LAY&&!job)break}};
const chk=t=>{const N=clus().filter(q=>q.x>0&&q.x<W&&q.y>0&&q.y<BH()&&!q.hid),C=N.filter(q=>q.C);for(const q of N){nd++;if(!q.C)continue;cd++;const a=q.C,x=q.x0+a.x,y=q.y0+a.y;if(x<-2||x+a.S.w>W+2||y<-2||y+a.S.h>BH()+2)B.push(t+' 이름이 화면 밖 '+q.L[0].t);for(const r of C)if(r!==q&&r.C.S){const b=r.C,X=r.x0+b.x,Y=r.y0+b.y,o=Math.max(0,Math.min(x+a.S.w,X+b.S.w)-Math.max(x,X))*Math.max(0,Math.min(y+a.S.h,Y+b.S.h)-Math.max(y,Y));if(o>30)ov++}}};
const wide=t=>{const c=$('#ct'),R=c.getBoundingClientRect();if(c.scrollWidth>c.clientWidth+1)B.push(t+' 옆으로 넘침');for(const e of c.querySelectorAll('button,p,h3,b,small,span,em')){const r=e.getBoundingClientRect();if(r.width&&(r.right>R.right+1||r.left<R.left-6)){B.push(t+' 삐져나옴 '+e.textContent.slice(0,20));break}}};
for(const q of G.zn){rtGo('z/'+q.k);await idle();n++;ok(rtOf().startsWith('z/'+q.k),q.k+' 주소');ok(document.querySelectorAll('.zh').length===q.s.length,q.k+' 구역 수');ok(CUR.length>0,q.k+' 지도 빔');chk(q.k);wide(q.k);
 for(let i=0;i<q.s.length;i++){const h=document.querySelector(`[data-zh="${i}"]`);h.click();await idle();await w(60);const s=q.s[i],m=s.v.filter(x=>znI(x).w).length;np++;ok(zs===i,q.k+i+' 안 열림');ok(document.querySelectorAll('.zr').length===s.v.length,q.k+i+' 줄 수');if(m){const I=CUR.filter(c=>c.zi&&sx(c.x)>-20&&sx(c.x)<W+20&&sy(c.z)>-20&&sy(c.z)<BH()+20).length;ok(I>=Math.min(m,Math.ceil(m*.5)),q.k+i+' 지도 안에 '+I+'/'+m)}chk(q.k+i);wide(q.k+i);
  for(const x of s.v){const o=znI(x);if(!o.n)B.push(q.k+i+' 이름 없음 '+JSON.stringify(x.r));if(o.w&&!isFinite(o.w[0]+o.w[1]))B.push(q.k+i+' 자리 깨짐 '+o.n)}
  const z=document.querySelectorAll('.zr'),k=Math.min(z.length-1,2);if(k>=0){z[k].click();await idle();await w(40);ok(document.querySelectorAll('.zx').length===1,q.k+i+' 자세히 안 열림');wide(q.k+i+'열림');const p=CUR.find(c=>c.on),O=znI(s.v[+zo.split('-')[1]]);if(O.w)ok(p&&Math.abs(p.x-O.w[0])<1,q.k+i+' 고른 곳 표시');document.querySelectorAll('.zr')[k].click();await w(30)}
  document.querySelector(`[data-zh="${i}"]`).click();await w(60)}
 if(q.ov)continue;
 for(const f of['s','p','e','b']){const b=document.querySelector(`[data-zf="${f}"]`);if(!b||b.disabled)continue;b.click();await idle();const c=znN(q,f);ok(document.querySelectorAll('.zr').length===c,q.k+f+' 거른 줄 '+document.querySelectorAll('.zr').length+'/'+c);chk(q.k+f)}
 document.querySelector('[data-zf=""]').click();await w(60)}
return[n,np,'이름 칸 '+cd+'/'+nd,'겹침 '+ov,B.slice(0,30),B.length]}'''
async def main():
  W,H=map(int,sys.argv[2].split('x'));bad=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,has_touch=True,is_mobile=W<800,locale='ko-KR',reduced_motion='reduce')
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:bad.append('404 '+u[-40:]);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.set_default_timeout(110000);pg.on('pageerror',lambda e:bad.append('ERR '+str(e)[:200]))
    await pg.goto('https://local/plan/map2d.html#day3');await asyncio.sleep(2)
    for l in await pg.evaluate('('+JS+')()'):print(l)
    print('오류',bad[:9]);await b.close()
asyncio.run(main())
