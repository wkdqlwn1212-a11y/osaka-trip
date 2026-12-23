# 올라간 앱: 첫날부터 마지막 날까지 장소를 하나씩 진짜로 눌러 길이 뜨는지. 휴대폰·태블릿 두 크기
import asyncio,os,sys
from playwright.async_api import async_playwright
U='https://wkdqlwn1212-a11y.github.io/osaka-trip/plan/map2d.html'
CK="""()=>{const L=ROUTES.filter(r=>r.on).flatMap(r=>r.p),l=MOB2()?0:410,b=H-(MOB2()?shB():0),n=L.filter(p=>{const x=sx(p[0]),y=sy(p[1]);return x>l&&x<W&&y>0&&y<b}).length,c=CUR.filter(c=>{const x=sx(c.x),y=sy(c.z);return x>l&&x<W&&y>0&&y<b}).length;return[rtOf(),isFinite(V.s),L.length,n,c,!!WR||!!WK]}"""
async def main():
  B=0
  async with async_playwright() as p:
    px=os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'],**({'proxy':{'server':px}} if px else {}))
    for W,H,days in((390,760,(0,1)),(1180,800,(0,3))):
      cx=await b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=W<800,locale='ko-KR',device_scale_factor=1);L=[]
      pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]))
      await pg.goto(U,timeout=60000);await asyncio.sleep(3.5)
      for d in days:
        await pg.evaluate(f"rtGo('day{d+1}')");await asyncio.sleep(1)
        for k in await pg.evaluate(f"DY[{d}].P.map(q=>q.k)"):
          e=pg.locator(f'#ct .plc[data-rt="p/{k}/o"]').first;await e.scroll_into_view_if_needed();await asyncio.sleep(.3);await e.tap();await asyncio.sleep(2.6);v=await pg.evaluate(CK);bad=not v[1] or v[2] and not v[3] or not v[4];B+=bool(bad or L)
          print(W,d+1,k,'길점',v[2],'화면 안',v[3],'번호',v[4],'이동표시',v[5],'X' if bad else 'OK',L);L.clear();await pg.evaluate("history.back()");await asyncio.sleep(.7)
      await cx.close()
    print('문제',B);await b.close()
asyncio.run(main())
