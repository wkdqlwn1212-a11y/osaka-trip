# 안내 화면에서 위쪽 날짜 누르기: 그날 안내로 바뀌고, 보던 자리로 돌아오는지
import asyncio,json,sys
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
T="()=>[tab,SIM?SIM.d:null,LI?LI.g+' '+LI.ph+' '+LI.k:null,[...document.querySelectorAll('#days [aria-pressed=true]')].map(b=>b.innerText.replace(/\\n/g,' ')).join(),(document.querySelector('.lt b')||{}).innerText||'',(document.querySelector('.lc h1')||{}).innerText||'',[...document.querySelectorAll('.lvb button')].map(b=>b.innerText).join(' | ')]"
async def go(p,eng,W,H):
    b=await (p.webkit.launch() if eng=='wk' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader']));cx=await b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=W<900,locale='ko-KR',device_scale_factor=2);L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else 'application/json')
        except Exception as e:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]))
    await pg.goto('https://local/plan/map2d.html#now');await asyncio.sleep(2);print(eng,W,'처음',await pg.evaluate(T));await pg.screenshot(path=f'/tmp/t_{eng}0.png')
    D=pg.locator('#days [data-day]');bad=0
    for d in range(5):
      await D.nth(d).tap();await asyncio.sleep(.45);r=await pg.evaluate(T);print('  ',d,r)
      if r[0]!='now' or r[1]!=d:bad+=1
      await pg.screenshot(path=f'/tmp/t_{eng}{d+1}.png')
    # 1/6 에서 몇 단계 가고, 1/8 갔다가 돌아오기
    await D.nth(1).tap();await asyncio.sleep(.3);await pg.evaluate("window.__sx=.02;lvFrom(1,'d2_hd');lvArr();lvDo('ok');0");a=await pg.evaluate(T)
    await D.nth(3).tap();await asyncio.sleep(.3);c=await pg.evaluate(T);await D.nth(1).tap();await asyncio.sleep(.3);e=await pg.evaluate(T);print('   보던 자리',a[2],'→',c[2],'→',e[2]);bad+=a[2]!=e[2]
    await pg.evaluate("lvFrom(1,'d2_home');0");await asyncio.sleep(.2);a=await pg.evaluate("()=>[LI.g,LI.ph,LI.j,Math.round(SIM.m)]");await D.nth(0).tap();await asyncio.sleep(.2);await D.nth(1).tap();await asyncio.sleep(.2);e=await pg.evaluate("()=>[LI.g,LI.ph,LI.j,Math.round(SIM.m)]");print('   걷는 중',a,e);bad+=a[:3]!=e[:3]
    await pg.locator('[data-lv=quit]').tap();await asyncio.sleep(.4);print('   그만',await pg.evaluate(T));await pg.locator('[data-sim="4"]').tap();await asyncio.sleep(.4);print('   아래 단추 1/9',await pg.evaluate(T));print('  틀림',bad,L);await b.close()
async def main():
  async with async_playwright() as p:
    await go(p,'wk',390,760);await go(p,'ch',390,844);await go(p,'ch',1180,820)
asyncio.run(main())
