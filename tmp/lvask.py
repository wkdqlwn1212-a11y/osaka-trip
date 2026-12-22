# 안내의 모든 단추와 물음을 모든 단계에서 눌러 보기: lvask.py [WxH]
import asyncio,sys,json
from playwright.async_api import async_playwright
P=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'));SEED=json.dumps(dict(v=1,base='b10ec8uf',cur='A',ts=P['ts'],plans=json.dumps(P['plans'],ensure_ascii=False)),ensure_ascii=False).encode();R='/home/claude/osaka-trip/plan/'
W,H=(map(int,sys.argv[1].split('x')) if len(sys.argv)>1 else (390,844))
JS=r"""async(D)=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),o={n:0,ask:0,bad:[],wide:[],none:[],h:{}};const c=document.querySelector('#ct');
const chk=t=>{o.n++;const x=c.innerText.match(/.{0,26}(undefined|NaN|null|\[object|Infinity).{0,26}/);if(x&&o.bad.length<20)o.bad.push(t+' :: '+x[0].replace(/\n/g,' '));if(c.scrollWidth>c.clientWidth+1&&o.wide.length<20){let e=[...c.querySelectorAll('*')].find(e=>!e.closest('.qs')&&e.getBoundingClientRect().right>innerWidth+1);o.wide.push(t+' '+c.scrollWidth+' '+(e?e.className+'|'+e.innerText.slice(0,30):''))}};
const FREE=['화장실 어디야','배고파','다리 아파','비 온다','늦었어','줄이 너무 길어','길 잃었어','일본어 모르겠어','택시 부르고 싶어','숙소 가자','약국','ATM','커피 마시고 싶다','짐 맡기고 싶어','쓰레기통','벤치','면세 되나','다음 뭐야','몇 시에 끝나','빼고 싶어','순서 바꾸자','살 거 뭐야','엄마가 아파','지갑 잃어버렸어','꽉 찼대','문 닫았어','메뉴판을 못 읽겠어','계산하고 싶어','열차 놓쳤어','잘못 탔어','가족이랑 떨어졌어','주변 뭐 있어','날씨 어때','사진 찍어 달라고 하고 싶어','얼마나 기다려야 해','아무말대잔치 쿠쿠'];
for(const d of D){simStart(d);cancelAnimationFrame(simR);chk('pre'+d);const L=lvL();
 for(const a of L){const S=sgs(a),T=[];S.forEach((s,j)=>{T.push(['go',j,0,0]);if(s.k!=='walk')T.push(['go',j,1,0])});for(let k=0;k<=atDo(a).length;k++)T.push(['at',0,0,k]);
  for(const [ph,j,b,k] of T){lvTo(a,{at:1});cancelAnimationFrame(simR);Object.assign(LI,{g:a.gid,ph,j,b,k,bt:SIM.m,pr:0,off:0,ar:SIM.m=ph==='at'?a.ar:a.st});ANS='';PN=null;render();const key=a.gid+'.'+ph+j+b+k;chk(key);
   if(!document.querySelector('.lvb .p'))o.bad.push(key+' 큰 단추 없음');
   for(const q of qsL()){ANS='';lvAsk(q);if(!ANS&&o.none.length<20)o.none.push(key+' '+q);chk(key+' '+q);o.ask++;const h=(ANS.match(/<h2>(.*?)<\/h2>/)||['',''])[1];o.h[q]=(o.h[q]||new Set).add(h)}
   for(const x of ['no','wrong','full']){if(document.querySelector('[data-lv="'+x+'"]')){lvDo(x);chk(key+' '+x)}}ANS='';render();
   for(const p of [...document.querySelectorAll('[data-lvp]')].map(x=>x.dataset.lvp)){PN=p;render();chk(key+' 칸 '+p)}PN=null;
   if(ph==='at'&&k===0||ph==='go'&&!b)for(const q of FREE){ANS='';lvAsk(q);chk(key+' '+q);o.ask++;const h=(ANS.match(/<h2>(.*?)<\/h2>/)||['',''])[1];o.h['~'+q]=(o.h['~'+q]||new Set).add(h.replace(/\d+/g,'0').slice(0,24))}
   lvLate();SIM.m+=45;if(ph==='at')LI.ar+=0;render();chk(key+' 45분 늦음');SIM.m-=45;await w(0)}
 }simStop()}
for(const k in o.h)o.h[k]=[...o.h[k]].slice(0,3);return o}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader'])
    cx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,has_touch=True,is_mobile=W<800,locale='ko-KR',reduced_motion='reduce');L=[]
    async def rt(r):
      u=r.request.url.split('?')[0].split('#')[0]
      if 'raw.github' in u:await r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},body=SEED)
      elif u.startswith('http://local/plan/'):
        try:await r.fulfill(path=R+u[18:],content_type='text/html' if u.endswith('html') else 'application/json')
        except Exception as e:L.append('404 '+u);await r.abort()
      else:await r.abort()
    await cx.route('**/*',rt);pg=await cx.new_page();pg.on('pageerror',lambda e:L.append('ERR '+str(e)[:200]+str(e.stack)[:300]))
    await pg.goto('http://local/plan/map2d.html#now');await asyncio.sleep(1.6)
    for d in ([int(x) for x in sys.argv[2:]] or range(5)):
      r=await pg.evaluate(JS,[d]);h=r.pop('h');print(d+1,json.dumps(r,ensure_ascii=False)[:1800],L[:4])
      if d==2:
        for k,v in h.items():print('   ',k,'→',v)
asyncio.run(main())
