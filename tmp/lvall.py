# 닷새를 연습으로 끝까지: lvall.py [WxH] [날 0-4 …]  → /tmp/lva/dD_NN.png + 글자
import asyncio,sys,json,os,shutil
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def main():
  a=sys.argv[1:];W,H=390,844;shot=1
  if a and 'x' in a[0]:W,H=map(int,a[0].split('x'));a=a[1:]
  if a and a[0]=='-t':shot=0;a=a[1:]
  days=[int(x) for x in a] or [0,1,2,3,4]
  OUT='/tmp/lva'+''.join(map(str,days));shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader'])
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,has_touch=True,is_mobile=W<900,locale='ko-KR',reduced_motion='reduce');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('http://local/plan/'):
        try:await r.fulfill(path=R+u[18:],content_type='text/html' if u.endswith('html') else 'application/json')
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page()
    pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]+' '+str(getattr(e,'stack',''))[:500]));pg.on('console',lambda m:m.type=='error' and L.append(m.text[:200]))
    await pg.goto('http://local/plan/map2d.html#now');await asyncio.sleep(1.6);await pg.evaluate('window.__sx=14;0')
    tot=0;bad=[]
    for d in days:
      await pg.evaluate(f'simStart({d});0');n=0;last='';same=0;seen=set()
      while n<260:
        await asyncio.sleep(.12)
        s=await pg.evaluate("""()=>{if(!LI)return null;const c=document.querySelector('#ct'),e=document.querySelector('.lc'),q=t=>e&&e.querySelector(t),p=document.querySelector('.lvb .p,.lvb button');const o={g:LI.g,ph:LI.ph,j:LI.j,b:LI.b,k:LI.k,end:LI.end,m:hm(SIM.m),hd:(document.querySelector('#lvHd')||{}).innerText,t:(e?e.innerText.replace(/\\n+/g,' / '):'')+' ▶ '+[...document.querySelectorAll('.lvb button,.lvb a')].map(x=>x.innerText).join(' | ')+(document.querySelector('.byc')?' ★'+document.querySelector('.byc').innerText.replace(/\\n+/g,' / '):''),al:(document.querySelector('#lvAl')||{}).innerText||'',lp:[...document.querySelectorAll('.lp button')].map(x=>x.innerText.replace(/\\n/g,'')).join(','),nx:(document.querySelector('.ln2')||{}).innerText||'',w:c.scrollWidth>c.clientWidth+1?c.scrollWidth:0,bad:(c.innerText.match(/.{0,24}(undefined|NaN|null|\\[object).{0,24}/)||[''])[0],btn:p?p.innerText:'',sg:sgs(lvA()).length?((sgs(lvA())[LI.j]||{}).k||''):'' ,map:!!document.querySelector('.lm'),bt:(()=>{const r=p&&p.getBoundingClientRect(),z=c.getBoundingClientRect();return r?Math.round(r.bottom-z.bottom):0})()};return o}""")
        if not s:break
        k=f"{s['g']}|{s['ph']}|{s['j']}|{s['b']}|{s['k']}|{s['end']}"
        if k!=last:
          last=k;same=0;seen.add(s['g']);n+=1;tot+=1
          if s['w'] or s['bad']:bad.append((d,k,s['w'],s['bad']))
          print(f"{d+1}-{n:03d} {s['m']} [{s['g']}·{s['ph']}{s['sg'] if s['ph']=='go' else ''}] {s['t']}"+(f"  ‖{s['lp']}" if s['lp'] else '')+(f"  ⚠{s['al']}".replace('\n',' ') if s['al'] else '')+('' if s['map'] else '  (지도 없음)')+(f"  ↓{s['bt']}" if s['bt']>0 else ''))
          if shot:await asyncio.sleep(.25);await pg.screenshot(path=f'{OUT}/d{d}_{n:03d}.png')
        else:same+=1
        if s['end']:break
        if s['ph']=='go' and s['sg']=='walk' or s['ph']=='go' and s['b']:
          if same>40:bad.append((d,k,'멈춤',''));await pg.evaluate("lvSeg();0")
          continue
        await pg.evaluate("document.querySelector('.lvb .p,.lvb button').click();0")
      al=await pg.evaluate(f"DY[{d}].L.filter(a=>!a.skip).map(a=>a.gid)")
      print('  본 단계',len(seen),'/',len(al),'빠진',[g for g in al if g not in seen])
    await pg.evaluate('simStop();0');print('합계',tot,'문제',bad,L[:8])
asyncio.run(main())
