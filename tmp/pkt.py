# 엄마 아빠께 보내기: 첫 화면 → 보내기 쪽 → 크게 띄우기 → 단추가 사라진 뒤(캡처 모습) → 넘기기 → 보내기(가짜 share) → 뒤로
import asyncio,sys
from playwright.async_api import async_playwright
R='/home/claude/osaka-trip/plan/';W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '390x844').split('x'))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']);F=[];bad=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:bad.append('404 '+u[19:]);await r.abort()
      else:await r.abort()
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1.5,has_touch=W<900,is_mobile=W<900,locale='ko-KR',timezone_id='Asia/Seoul',service_workers='block')
    await cx.add_init_script("window.SH=[];navigator.canShare=o=>!!(o&&o.files&&o.files.length);navigator.share=async o=>{SH.push(o.files.map(f=>f.name+' '+f.type+' '+Math.round(f.size/1024)+'KB'))};const D=Date,T0=new D('2027-01-01T19:00:00+09:00').getTime(),S0=D.now();Date=class extends D{constructor(...a){a.length?super(...a):super(T0+D.now()-S0)}static now(){return T0+D.now()-S0}}")
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:bad.append(str(e)[:200]))
    async def st(n,w=1.0):
      await asyncio.sleep(w);f=f'/tmp/u31/pkt_{len(F)}.png';await pg.screenshot(path=f);F.append(f);o=await pg.evaluate("[location.hash,!document.querySelector('#big').hidden,document.querySelector('#big').className,(()=>{const c=document.querySelector('#ct');return c.scrollWidth-c.clientWidth})()]");print(n,o)
    await pg.goto('https://local/plan/map2d.html');await st('첫 화면',2.6)
    L=pg.locator('#ct [data-rt="help/pk"]');await L.scroll_into_view_if_needed();await st('첫 화면 아래',.4);await L.click();await st('보내기 쪽')
    await pg.evaluate("document.querySelectorAll('.cps')[1].scrollIntoView({block:'start'})");await st('둘째 묶음',.9);await pg.locator('[data-pks="j1"]').click();await asyncio.sleep(1.5);print('한꺼번에',await pg.evaluate('SH'))
    await pg.locator('[data-pkv="11"]').scroll_into_view_if_needed();await pg.locator('[data-pkv="11"]').click();await st('크게',.7);await st('캡처 모습',2.6)
    await pg.mouse.click(W/2,H/2);await asyncio.sleep(.3);await pg.locator('[data-pkm="1"]').click();await asyncio.sleep(.4);print('다음',await pg.evaluate('PKI'));await pg.locator('.cpc .s').click();await asyncio.sleep(.3);print('이 장',await pg.evaluate('SH[1]'));await st('다음 그림',2.8)
    await pg.go_back();await st('뒤로',.6);await pg.go_back();await st('뒤로 2',.6)
    await pg.evaluate("rtGo('help')");await st('도움',.8);await pg.evaluate("rtGo('help/todo')");await st('준비할 것',.8)
    print('오류',bad);await b.close()
  from PIL import Image
  I=[Image.open(f).convert('RGB') for f in F];S=Image.new('RGB',(sum(i.width for i in I)+10*len(I),max(i.height for i in I)),'#888');x=0
  for i in I:S.paste(i,(x,0));x+=i.width+10
  S.save('/tmp/u31/pkt.png')
asyncio.run(main())
