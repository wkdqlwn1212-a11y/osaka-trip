# 뒤로 가기 · 길 잃지 않기 시험
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
async def flow(pg,ok,tap,st,W):
  await ok('처음 = 전체',r='all',n=1)
  await tap('[data-rt="p/cas/o"]');await asyncio.sleep(.3);await ok('전체 → 오사카성',r='p/cas/o',n=2,b='전체')
  await tap('[data-pt="s"]');await asyncio.sleep(.3);await ok('볼 것 칸 (쌓이지 않음)',r='p/cas/s',n=2)
  await pg.evaluate("$('#ct').scrollTop=300");await tap('[data-io="0-8"]');await asyncio.sleep(.3)
  if W<820:
    await tap('#hd [data-mp]');await asyncio.sleep(.5);await ok('지도 크게',r='p/cas/s~',s='peek',b='목록')
    await pg.go_back();await asyncio.sleep(.4);await ok('폰 뒤로 = 목록',r='p/cas/s',s='half',n=2)
  await tap('.nx_');await asyncio.sleep(.3);await ok('다음 = 먹을 것',r='p/cas/e',n=2)
  await tap('.nx_');await asyncio.sleep(.2);await tap('.nx_');await asyncio.sleep(.2);await ok('다음 다음 = 알아둘 것',r='p/cas/t',n=2)
  await tap('.nx_');await asyncio.sleep(.3);await ok('다음 장소 = 농림회관',r='p/nor/o',n=2,b='전체')
  await tap('.pv_');await asyncio.sleep(.4);await ok('앞으로 = 오사카성 알아둘 것',r='p/cas/t',n=2,b='전체')
  await tap('#tb [data-tab=help]');await asyncio.sleep(.3);await ok('도움으로',r='help',nav='도움',b='-')
  await tap('[data-rt="help/say"]');await asyncio.sleep(.3);await ok('일본어',r='help/say',b='도움')
  await tap('.jp');await asyncio.sleep(.3);v=await pg.evaluate("!$('#big').hidden");print('   큰 글자',v)
  await pg.go_back();await asyncio.sleep(.4);v=await pg.evaluate("$('#big').hidden");await ok('폰 뒤로 = 큰 글자만 닫힘 '+str(v),r='help/say')
  await tap('.jp');await asyncio.sleep(.3);await tap('[data-bigx]');await asyncio.sleep(.5);await ok('닫기 단추',r='help/say',b='도움')
  await tap('#tb [data-tab=day]');await asyncio.sleep(.3);await ok('일정 탭 = 보던 자리, 위는 1/7',r='p/cas/t',nav='일정',n=3,b='1/7')
  await pg.go_back();await asyncio.sleep(.4);await ok('폰 뒤로 = 1/7',r='day3',b='전체',n=2)
  await pg.go_back();await asyncio.sleep(.4);await ok('폰 뒤로 = 전체',r='all',n=1)
  await pg.evaluate("rtGo('p/cas/t')");await asyncio.sleep(.3)
  await tap('#tb [data-tab=day]');await asyncio.sleep(.3);await ok('일정 한 번 더 = 그날',r='day3')
  await tap('#tb [data-tab=day]');await asyncio.sleep(.3);await ok('또 한 번 = 전체',r='all')
  await tap('#tb [data-tab=place]');await asyncio.sleep(.3);await ok('찾기',r='find',nav='찾기')
  await pg.fill('#sq','푸딩');await asyncio.sleep(.6);n=await pg.evaluate("document.querySelectorAll('.sr').length");print('   푸딩',n)
  await pg.fill('#sq','극락교');await asyncio.sleep(.6);await tap('.sr');await asyncio.sleep(.3);await ok('찾은 줄 → 장소',r='p/cas/s',b='찾기',nav='일정')
  v=await pg.evaluate("[pgI,!!$('.it.on')]");print('   펼친 줄',v)
  await pg.go_back();await asyncio.sleep(.4);v=await pg.evaluate("[$('#sq').value,document.querySelectorAll('.sr').length]");await ok('뒤로 = 찾던 글 그대로 '+str(v),r='find')
  await pg.fill('#sq','');await asyncio.sleep(.5);await tap('[data-rt="food"]');await asyncio.sleep(.4);await ok('먹을 것 전부',r='food',nav='찾기',b='찾기')
  await tap('[data-godet]');await asyncio.sleep(.3);await ok('줄 → 장소의 먹을 것',nav='일정')
  await pg.go_back();await asyncio.sleep(.4);await ok('뒤로 = 먹을 것 전부',r='food')
  await pg.evaluate("rtGo('ar')");await asyncio.sleep(.6);await ok('상점가 전체',r='ar')
  await pg.evaluate("rtGo('day3/t')");await asyncio.sleep(.4);await ok('시간표',r='day3/t')
  await tap('.st .hd[data-g]');await asyncio.sleep(.3);await ok('시간표 줄 → 장소',t=(await st())['t']);print('   ',(await st())['r'],await pg.evaluate("pgG"))
  await tap('.bkb');await asyncio.sleep(.4);await ok('화살표 = 시간표',r='day3/t')
  if W<820:
    await tap('[data-mp]');await asyncio.sleep(.6);await ok('하루 지도',s='peek')
    await pg.go_back();await asyncio.sleep(.5);await ok('뒤로 = 시간표',r='day3/t',s='half')
  # 껐다 켜기
  await pg.evaluate("rtGo('p/kiy/s')");await asyncio.sleep(.3);await pg.goto('about:blank');await pg.goto('https://local/plan/map2d.html');await asyncio.sleep(1.5);await ok('껐다 켜면 보던 자리',r='p/kiy/s',n=3,b='1/8')
  await tap('.bkb');await asyncio.sleep(.5);await ok('화살표 = 1/8',r='day4',b='전체')
  await pg.go_back();await asyncio.sleep(.5);await ok('뒤로 = 전체',r='all',n=1)
  await pg.go_back();await asyncio.sleep(.5);v=await pg.evaluate("[$('#msg').textContent,!$('#msg').hidden,HSN]");print('   문턱',v)
  await tap('[data-day="2"]');await asyncio.sleep(.4);await ok('문턱에서 다시 들어가기',r='day3',b='전체',n=2)
  # 옆으로 다른 날까지 넘기면 위 화면도 그날로
  await pg.evaluate("rtGo('p/nmb/t')");await asyncio.sleep(.3);await tap('.nx_');await asyncio.sleep(.4);await ok('다음 날 첫 장소',r='p/kyo/o',b='1/8',n=3)
  await tap('.bkb');await asyncio.sleep(.4);await ok('화살표 = 1/8 하루',r='day4',b='전체',n=2)

async def main():
  eng=sys.argv[1];W,H=map(int,sys.argv[2].split('x'))
  async with async_playwright() as p:
    b=await(p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu']) if eng=='c' else p.webkit.launch())
    kw=dict(viewport={'width':W,'height':H},device_scale_factor=1,locale='ko-KR',reduced_motion='reduce');
    if W<900:kw.update(has_touch=True,is_mobile=True)
    cx=await b.new_context(**kw);L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]+str(getattr(e,'stack',''))[:300]))
    st=lambda:pg.evaluate("({r:rtOf(),h:location.hash,s:snap,y:Math.round($('#ct').scrollTop),n:HSN,L:HSS.map(x=>x.r).join(' > '),b:($('.bkb')||{}).innerText||'-',t:($('.phr h1')||{}).innerText||'-',nav:($('#tb [aria-pressed=true]')||{}).innerText})")
    bad=0
    async def ok(name,**w):
      nonlocal bad
      s=await st();e=[f'{k}: {s[k]!r} ≠ {v!r}' for k,v in w.items() if s[k]!=v]
      if e or L:bad+=1
      print('OK ' if not e and not L else 'NO ',name,'' if not e else e,L or '','' if not e else s);L.clear()
    tap=lambda q:pg.locator(q+':visible').first.click(timeout=4000)
    if len(sys.argv)<=3:await pg.goto('https://local/plan/map2d.html');await asyncio.sleep(1.5)
    if len(sys.argv)<=3:await flow(pg,ok,tap,st,W)
    for h in (sys.argv[3].split() if len(sys.argv)>3 else []):
      await pg.close();pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]));await pg.goto('https://local/plan/map2d.html#'+h);await asyncio.sleep(1.1);s=await st();print('  #'+h,'→',s['r'],s['s'],'|',s['t'].replace('\n',' / '),'|',s['b'],s['nav'],L or '');bad+=len(L);L.clear()
    print('문제',bad);await b.close()
asyncio.run(main())
