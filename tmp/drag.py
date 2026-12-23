# 아래 판을 손가락으로 끌기: 반반 → 글만 → 반반 → 지도만 → 반반, 손잡이 톡
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  B=0
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    for W,H in((390,760),(360,640)):
      cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,has_touch=True,is_mobile=True,locale='ko-KR');L=[]
      async def rt(r):
        u=r.request.url.split('?')[0].split('#')[0]
        if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
        elif u.startswith('https://local/plan/'):
          try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
          except Exception as e:await r.abort()
        else:await r.abort()
      await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]));cd=await cx.new_cdp_session(pg)
      async def dr(dy):
        q=await pg.evaluate("(()=>{const r=$('#gr').getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]})()")
        await cd.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=q[0],y=q[1])]))
        for i in range(1,11):await cd.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=[dict(x=q[0],y=q[1]+dy*i/10)]));await asyncio.sleep(.02)
        await cd.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]));await asyncio.sleep(.8)
      for h in('day3','p/dot/e','ar'):
        await pg.goto('about:blank');await pg.goto('https://local/plan/map2d.html#'+h);await asyncio.sleep(1.8);k=0
        for dy,want,rtx in((-200,'full',h),(200,'half',h),(260,'peek',h+'~'),(-200,'half',h),(0,'full',h),(0,'half',h)):
          await dr(dy);v=await pg.evaluate("[snap,rtOf(),H,innerHeight,$('#hd').hidden,$('#cap').hidden,$('#ct').hidden,document.body.className,HSS.join(' ')]")
          ok=v[0]==want and v[1]==rtx and v[2]==(await pg.evaluate("spO()?mapH()+8:innerHeight")) and v[4]==(want!='half') and v[5]==(want!='half') and v[6]==(want=='peek')
          if not ok or L:B+=1;print('X',W,h,dy,want,v,L);L.clear()
          if W==390 and h=='p/dot/e':await pg.screenshot(path=f'/tmp/dn/dr{k}.png');k+=1
      await cx.close()
    await b.close()
  print('끌기 문제',B)
asyncio.run(main())
