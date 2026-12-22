import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
# film.py 해시 "준비js" "동작js" 간격ms 장수 → /tmp/film.png
async def main():
  h,pre,act,dt,n=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5])
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader'])
    cx=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=1,has_touch=True,is_mobile=True,locale='ko-KR');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('http://local/plan/'):
        try:await r.fulfill(path=R+u[18:],content_type='text/html' if u.endswith('html') else 'application/json')
        except Exception:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]))
    await pg.goto('http://local/plan/map2d.html#'+h);await asyncio.sleep(2.5)
    if pre:await pg.evaluate(pre);await asyncio.sleep(2)
    await pg.evaluate("""()=>{let t=performance.now();window.__q=null;performance.now=()=>t;window.requestAnimationFrame=f=>{window.__q=f;return 1};window.__st=ms=>{const e=t+ms;while(t<e-1){t+=16.7;const f=window.__q;window.__q=null;if(f)f(t)}}}""")
    await pg.evaluate(act)
    im=[]
    from PIL import Image;import io
    for i in range(n):
      await pg.evaluate(f'__st({dt})');im.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB'))
    w=6;rows=(n+w-1)//w;o=Image.new('RGB',(w*300,rows*600),'#f0f')
    for i,q in enumerate(im):o.paste(q.resize((294,588)),((i%w)*300,(i//w)*600))
    o.save('/tmp/film.png');print(L)
asyncio.run(main())
