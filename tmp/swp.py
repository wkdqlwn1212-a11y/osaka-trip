# 손가락으로 밀어 보기: 안내 카드 넘기기(미리 보기), 하루 글 내리기. swp.py WxH
import asyncio,sys,json,time
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  W,H=map(int,sys.argv[1].split('x'));B=0
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,has_touch=True,is_mobile=True,locale='ko-KR');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]))
    cd=await cx.new_cdp_session(pg)
    async def sw(x,y,dx,dy,sp=900):
      n=14;await cd.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=x,y=y)]))
      for i in range(1,n+1):
        await cd.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=[dict(x=x+dx*i/n,y=y+dy*i/n)]));await asyncio.sleep(.016)
      await asyncio.sleep(.09);await cd.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]))
    if 'c' in (sys.argv[2:] or 'cl'):
      await pg.goto('https://local/plan/map2d.html#sim4');await asyncio.sleep(2);prev=0
      for k in range(7):
        await sw(W*.8,H-120,-W*.7,0);await asyncio.sleep(1.4)
        v=await pg.evaluate("[cdI(),VI,!!AP,LI.ph,LI.b,Math.round(LI.pr||0),!$('#w3').hidden,(sg3()||{}).k||'']");print(v,L)
        if v[0]!=prev+1 or not v[6] or v[3]=='go' and not v[2] and v[5]<5:B+=1;print('X')
        prev=v[0]
      await pg.tap('[data-n3=play]');await asyncio.sleep(.5);print('재생',await pg.evaluate("[!!AP,AP&&AP.one]"))
    if 'l' in (sys.argv[2:] or 'cl'):
      await pg.goto('https://local/plan/map2d.html#day3');await asyncio.sleep(2.2);got=[]
      for k in range(9):
        await sw(W*.5,H-160,0,-90,700);await asyncio.sleep(1.5)
        v=await pg.evaluate("(()=>{const e=$('#ct .fo');return[Math.round($('#ct').scrollTop),FO.k.split('|')[1]||'',e?e.innerText.split('\\n')[0]:'',$('#cpt').innerText.replace(/\\n/g,' '),FO.w?[Math.round(sx(FO.w[0])),Math.round(sy(FO.w[1]))]:null,H]})()");print(v,L);got.append(v[1])
        if v[4] and not(0<v[4][0]<W and 40<v[4][1]<v[5]-10):B+=1;print('X 자리가 화면 밖')
      if len(set(got))<5:B+=1;print('X 안 따라옴',got)
    await b.close()
  print('밀기 문제',B)
asyncio.run(main())
