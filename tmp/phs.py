# 볼 것 줄을 하나씩 펼쳐 사진 줄만 잘라 모은다: phs.py WxH 낼파일 "길/번호,번호" ...
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  W,H=map(int,sys.argv[1].split('x'));out=sys.argv[2];I=[];bad=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,has_touch=True,is_mobile=W<800,locale='ko-KR',reduced_motion='reduce')
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:bad.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:bad.append('ERR '+str(e)[:200]))
    await pg.goto('https://local/plan/map2d.html#day3');await asyncio.sleep(2)
    for k in sys.argv[3:]:
      await pg.evaluate(f"rtGo('p/{k}/s')");await asyncio.sleep(.5)
      
      for _ in range(6):
        if not await pg.evaluate("(()=>{const e=document.querySelector('#ct [data-gf][aria-expanded=false]');if(!e)return 0;e.click();return 1})()"):break
        await asyncio.sleep(.25)
      await asyncio.sleep(.2);ids=await pg.evaluate("[...document.querySelectorAll('#ct [data-io]')].map(e=>e.dataset.io)")
      for i in ids:
        await pg.evaluate("i=>{const e=document.querySelector(`#ct [data-io=\"${i}\"]`);if(e&&e.getAttribute('aria-expanded')!=='true')e.click()}",i);await asyncio.sleep(.22)
        e=await pg.query_selector('#ct .it.on')
        if not e:bad.append('안 열림 '+i);continue
        if not await e.query_selector('.phb'):continue
        await e.scroll_into_view_if_needed();await asyncio.sleep(.12);f=f'/tmp/ph/q{len(I)}.png'
        try:await e.screenshot(path=f);I.append(f)
        except Exception as x:bad.append('못 찍음 '+i)
    await b.close()
  from PIL import Image
  M=[Image.open(f).convert('RGB') for f in I];w=5;cw=max(m.width for m in M);S=Image.new('RGB',(w*(cw+6),sum(max(m.height for m in M[i:i+w])+6 for i in range(0,len(M),w))),'#777');y=0
  for i in range(0,len(M),w):
    for x,m in enumerate(M[i:i+w]):S.paste(m,(x*(cw+6),y))
    y+=max(m.height for m in M[i:i+w])+6
  S.save(out);print(len(I),'장',S.size,bad[:9])
asyncio.run(main())
