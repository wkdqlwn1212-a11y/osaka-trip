import asyncio,json,sys
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
bad=0
async def main():
  global bad
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu'])
    cx=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,locale='ko-KR',reduced_motion='reduce');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('https://local/plan/'):
        try:await r.fulfill(path=R+u[19:],content_type='text/html' if u.endswith('html') else None)
        except Exception:await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:300]))
    async def at(w,why):
      global bad
      await asyncio.sleep(.55);r=await pg.evaluate("rtOf()");h=await pg.evaluate("location.hash")
      ok=r==w
      if not ok:bad+=1
      print('ok ' if ok else 'BAD',why,'→',r,h if ok else f'(기대 {w}) '+h+' '+json.dumps(await pg.evaluate("HSS")))
    back=lambda:pg.evaluate("history.back()")
    await pg.goto('https://local/plan/map2d.html');await asyncio.sleep(2);await at('all','처음 열기')
    await pg.click('.dyx[data-day="2"]');await at('day3','7일 누르기')
    await pg.click('.plc[data-rt="p/dai/o"]');await at('p/dai/o','다이마루')
    await pg.click('.sec1 button[data-rt="p/dai/b"]');await at('p/dai/b','살 것 전부')
    await back();await at('p/dai/o','뒤로')
    await back();await at('day3','뒤로')
    await back();await at('all','뒤로')
    await pg.click('.dyx[data-day="3"]');await at('day4','8일')
    await pg.click('[data-rt="day4/v"]');await at('day4/v','비가 오거나')
    await pg.click('#ph [data-bk], #hd [data-bk]');await at('day4','화살표')
    await pg.click('[data-rt="day4/t"]');await at('day4/t','시간표')
    await back();await at('day4','뒤로')
    await pg.click('.plc[data-rt="p/ken/o"]');await at('p/ken/o','겐닌지')
    await pg.click('.nx_');await at('p/kiy/o','다음')
    await pg.click('.r2[data-rt="p/kiy/s"]');await at('p/kiy/s','오쿠노인 누르기')
    print('   펼친 줄',await pg.evaluate("pgI+' '+(document.querySelector('.it.on b')||{}).textContent"))
    await pg.click('.bk2');await at('p/kiy/o','아래 돌아가기')
    await back();await at('day4','뒤로는 그날로')
    await pg.click('#hd [data-day="1"]');await at('day2','위에서 6일')
    await back();await at('all','뒤로')
    await pg.click('#ct [data-mp]');await at('all~','지도로 보기')
    await back();await at('all','뒤로')
    await pg.click('#tb [data-tab="place"]');await at('find','찾기')
    await pg.click('#tb [data-tab="now"]');await at('now','지금')
    await pg.click('#tb [data-tab="day"]');await at('all','일정')
    await pg.evaluate("rtGo('p/rap/o')");await at('p/rap/o','라피트')
    await pg.click('.nx_');await at('p/kix/o','다음')
    await pg.click('.r2[data-rt="prod/@kix"]');await at('prod/@kix','시로이 코이비토')
    await back();await at('p/kix/o','뒤로')
    await pg.click('.r2[data-rt="prod/C"]');await at('prod/C','뉴욕 퍼펙트 치즈')
    await back();await at('p/kix/o','뒤로')
    # 주소로 바로 열기
    for r,exp in(('p/cas/s',['p/cas/s','p/cas/o','day3','all']),('day2/t',['day2/t','day2','all']),('p/dai/b',['p/dai/b','p/dai/o','day3','all'])):
      pg2=await cx.new_page();await pg2.goto('https://local/plan/map2d.html#'+r);await asyncio.sleep(1.8)
      for i,w in enumerate(exp):
        q=await pg2.evaluate("rtOf()");ok=q==w;bad+=0 if ok else 1;print('ok ' if ok else 'BAD','바로 열기',r,'뒤로',i,'→',q,'' if ok else w);await pg2.evaluate("history.back()");await asyncio.sleep(.6)
      await pg2.close()
    # 다시 열면(20분 지남) 첫 화면
    await pg.evaluate("LS.s('osk-last',{r:'p/dai/b',t:Date.now()-36e5})");pg3=await cx.new_page();await pg3.goto('https://local/plan/map2d.html');await asyncio.sleep(1.8);q=await pg3.evaluate("rtOf()");print('ok ' if q=='all' else 'BAD','한 시간 뒤 다시 열기',q);bad+=q!='all'
    print('오류',L,'틀린 것',bad);await b.close()
asyncio.run(main())
