# 같은 장소를 다시 누르기, 뒤로 갔다 다시, 지도 밀고 다시: 그때마다 길이 뜨고 사람이 걷는지
import asyncio,sys,json,os
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
ST="""()=>{const on=ROUTES.filter(r=>r.on),vis=p=>{const x=sx(p[0]),y=sy(p[1]);return x>0&&x<W&&y>50&&y<H-30},n=on.flatMap(r=>r.p).filter(vis).length;return[rtOf(),snap,spO(),'길 '+ROUTES.length,'진한 길 '+on.length,'화면 안 점 '+n,'걷기 '+(WR?'예':'아니오'),'표시 '+(WK?'있음':'없음'),(FO.k||'').split(/[ps]\\|/).pop(),V.s.toFixed(2)].join(' / ')}"""
async def main():
  eng=sys.argv[1];W,H=map(int,sys.argv[2].split('x'));d=int(sys.argv[3]) if len(sys.argv)>3 else 3
  async with async_playwright() as p:
    b=await(p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']) if eng=='c' else p.webkit.launch())
    cx=await b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=eng=='c',locale='ko-KR',device_scale_factor=2,reduced_motion=os.environ.get('RMO','no-preference'));L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]+str(getattr(e,'stack',''))[:300]))
    async def st(t,w=1.3):
      await asyncio.sleep(w);print(t.ljust(20),await pg.evaluate(ST),L);L.clear()
    await pg.goto('https://local/plan/map2d.html');await asyncio.sleep(3);await st('처음')
    await pg.locator(f'#ph [data-day="{d}"]').tap();await st('날짜 누름')
    async def tp(k):
      e=pg.locator(f'#ct .plc[data-rt="p/{k}/o"]').first;await e.scroll_into_view_if_needed();await asyncio.sleep(.5);await e.tap()
    K=await pg.evaluate(f"DY[{d}].P.map(q=>q.k)")
    for k in K[1:4]:
      await tp(k);await st('누름 '+k);await st('   잠시 뒤',3.2)
      await pg.locator('#hd [data-bk]').tap();await st('뒤로 '+k)
    await tp(K[1]);await st('다시 누름 '+K[1]);await pg.locator('#hd [data-bk]').tap();await st('뒤로');await tp(K[1]);await st('또 누름 '+K[1])
    # 지도를 밀고 다시
    await pg.evaluate("V.x+=900/V.s;hand();dirty()");await st('지도를 밀음',.6)
    await pg.locator('#hd [data-bk]').tap();await st('뒤로');await tp(K[2]);await st('누름 '+K[2]);await pg.locator('#hd [data-bk]').tap();await st('뒤로')
    await pg.evaluate("$('#ct').scrollTop=0");await st('맨 위로');await tp(K[2]);await st('누름 '+K[2]);
    await pg.locator('#tb [data-tab=day]').tap();await st('일정 탭 다시');await pg.locator('#tb [data-tab=day]').tap();await st('일정 탭 또')
    await b.close()
asyncio.run(main())
