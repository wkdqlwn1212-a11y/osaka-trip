import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  I=[];bad=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=1,has_touch=True,is_mobile=True,locale='ko-KR',reduced_motion='reduce')
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:bad.append('404 '+u[-40:]);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:bad.append('ERR '+str(e)[:200]))
    await pg.goto('https://local/plan/map2d.html#fam');await asyncio.sleep(2)
    ids=await pg.evaluate("G.fam.flatMap((s,a)=>s.v.map((x,b)=>x[5]?a+'-'+b:0)).filter(Boolean)")
    for i in ids:
      await pg.evaluate("i=>document.querySelector(`[data-fm2=\"${i}\"]`).click()",i);await asyncio.sleep(.35)
      e=await pg.query_selector('#ct .phb');
      if not e:bad.append('없음 '+i);continue
      await e.scroll_into_view_if_needed();await asyncio.sleep(.1);f=f'/tmp/ph/m{len(I)}.png';await e.screenshot(path=f);I.append(f)
    await pg.screenshot(path='/tmp/ph/m_last.png');await b.close()
  from PIL import Image
  M=[Image.open(f).convert('RGB') for f in I];w=5;S=Image.new('RGB',(w*340,((len(M)+w-1)//w)*156),'#777')
  for i,m in enumerate(M):S.paste(m,((i%w)*340,(i//w)*156))
  S.save('/tmp/ph/v9.png');print(len(M),S.size,bad[:9])
asyncio.run(main())
