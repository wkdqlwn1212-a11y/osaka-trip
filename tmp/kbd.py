# 글자판이 올라와 화면이 줄어도 칸이 살아 있는지: 찾기 칸, 물건 칸 (손가락으로 톡)
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  B=0
  async with async_playwright() as p:
    for eng in('c','w'):
      b=await (p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']) if eng=='c' else p.webkit.launch())
      for W,H in((390,760),(360,640),(412,780)):
        cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,has_touch=True,is_mobile=eng=='c',locale='ko-KR');L=[]
        async def rt(r):
          u=r.request.url.split('?')[0].split('#')[0]
          if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
          elif u.startswith('https://local/plan/'):
            try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
            except Exception as e:await r.abort()
          else:await r.abort()
        await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]))
        await pg.goto('https://local/plan/map2d.html#find');await asyncio.sleep(1.6)
        for rtv,sel,word in(('find','#sq','도톤보리'),('prod/S','#pq','푸딩'),('dt','fq','오사카성')):
          await pg.evaluate(f"rtGo('{rtv}')");await asyncio.sleep(.5)
          if sel=='fq':await pg.tap('#hd [data-fq]');sel='#sq'
          else:await pg.tap(sel)
          await asyncio.sleep(.2);f0=await pg.evaluate("document.activeElement.id")
          await pg.set_viewport_size({'width':W,'height':H-300});await asyncio.sleep(.35);f1=await pg.evaluate("document.activeElement.id")
          await pg.keyboard.insert_text(word);await asyncio.sleep(.7)
          v=await pg.evaluate(f"[document.activeElement.id,$('{sel}').value,document.querySelectorAll('.sr,.pgr').length,$('#ct').getBoundingClientRect().bottom<=innerHeight+1,$('{sel}').getBoundingClientRect().top>=0]")
          if eng=='c' and W==390:await pg.screenshot(path=f'/tmp/dn/kbd_{rtv.replace("/","_")}.png')
          await pg.set_viewport_size({'width':W,'height':H});await asyncio.sleep(.5)
          v2=await pg.evaluate(f"[document.activeElement.id,$('{sel}')&&$('{sel}').value]")
          await pg.evaluate("document.activeElement.blur()");await asyncio.sleep(.4)
          v3=await pg.evaluate(f"[$('{sel}').value,H,innerHeight,document.body.className,vh]")
          ok=f0==sel[1:]==f1==v[0]==v2[0] and v[1]==word and v[2]>0 and v[3] and v[4] and v3[0]==word and v3[1]==v3[2] and 'kbd' not in v3[3]
          if not ok or L:B+=1;print('X',eng,W,H,rtv,f0,f1,v,v2,v3,L)
        # 결과를 눌러 지도로
        await cx.close()
      await b.close()
  print('글자판 시험 문제',B)
asyncio.run(main())
