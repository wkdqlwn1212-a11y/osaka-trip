# seq.py WxH "js@0.3,1.2,2.4" ... : 움직임을 켠 채로 js 를 실행하고 그 뒤 t초마다 한 장씩. 윗 지도 부분만 이어 붙인다(CROP=세로)
import asyncio,sys,json,os
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R=os.environ.get('ROOT','/home/claude/osaka-trip/plan/')
async def main():
  W,H=map(int,sys.argv[1].split('x'));A=sys.argv[2:];O='/tmp/sq';os.makedirs(O,exist_ok=True)
  for f in os.listdir(O):os.remove(O+'/'+f)
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1.5,has_touch=True,is_mobile=True,locale='ko-KR',reduced_motion='no-preference');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]+str(getattr(e,'stack',''))[:300]))
    await pg.goto('https://local/plan/map2d.html#'+os.environ.get('HS','day4'));await asyncio.sleep(2.5);n=0;rows=[]
    for a in A:
      js,_,ts=a.rpartition('@');t0=asyncio.get_event_loop().time();row=[]
      if js.startswith('tap:'):await pg.locator(js[4:]).first.tap()
      else:await pg.evaluate(js+';0')
      for t in ts.split(','):
        d=float(t)-(asyncio.get_event_loop().time()-t0)
        if d>0:await asyncio.sleep(d)
        f=f'{O}/{n:03d}.png';await pg.screenshot(path=f);n+=1;row.append(f)
      rows.append((js,row));print(js[:70],L);L.clear()
    await b.close()
  from PIL import Image
  C=int(os.environ.get('CROP',H));k=0
  for i in range(0,len(rows),int(os.environ.get('PER','3'))):
    G=rows[i:i+int(os.environ.get('PER','3'))];m=max(len(r[1]) for r in G);S=Image.new('RGB',(m*(W+8),len(G)*(C+8)),'#888')
    for y,(js,r) in enumerate(G):
      for x,f in enumerate(r):S.paste(Image.open(f).convert('RGB').resize((W,H)).crop((0,0,W,C)),(x*(W+8),y*(C+8)))
    S.save(f'{O}/s{k}.png');k+=1
  print(k,'장')
asyncio.run(main())
