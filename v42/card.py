# 엄마 아빠께 보내는 준비 그림 7장 (1080×1920 PNG) → plan/img/pk/*.png + card.json(앱이 읽는 목록)
#   python3 card.py        글을 고치고 다시 돌리면 새 이름으로 만들고 옛 그림은 지워요
# 부모님이 카톡에서 보는 그림이에요: 한 장 = 휴대폰 한 화면, 글씨는 크게, 쉬운 말로만. 공개 앱이라 이름이나 전화번호는 안 넣어요.
# 시각은 1/5 일정과 같아야 해요(바뀌면 여기도 고치기): 버스 10:50, 공항 12:20, 비행기 14:40 → 16:10, 리무진 17:26, 저녁 18:27, 숙소 19:59
import asyncio,json,hashlib,os,glob,re,html
OUT='/home/claude/osaka-trip/plan/img/pk/';META='/home/claude/v42/card.json'
BLUE,RED,NAVY,GREEN='#1752b8','#b9141f','#23384f','#14663d'
E=lambda s:html.escape(s,quote=False)
CARDS=[
 dict(c=BLUE,t='떠나기 전에 할 일',x='1월 4일 월요일까지 하나씩 해 주세요',k='d',v=[
  ('먼저','비짓 재팬 웹 하기','그림을 보고 그대로 따라 해요. 어려우면 여권을 아들에게 주세요.'),
  ('2일 토','먹는 약 찍어 보내기','약 봉투나 상자를 찍어 주세요. 일본에 못 가져가는 약이 있어요.'),
  ('3일 일','카드 한 장 고르기','해외에서 되는 카드예요. 비밀번호 네 자리를 기억해 주세요.'),
  ('4일 월','짐 싸기','2번, 3번 그림을 보고 넣어요. 4번 그림에 있는 것은 빼요.'),
  ('4일 밤','휴대폰을 아들에게 주기','일본 인터넷, 입국 QR, 지도를 넣어 드려요. 밤새 가득 충전해요.')]),
 dict(c=BLUE,t='손가방에 넣을 것',x='비행기에 들고 타요. 10kg까지예요',k='l',v=[
  ('pass','여권','가장 먼저 넣고, 나가기 전에 또 봐요'),
  ('cell','휴대폰과 충전기',''),
  ('wal','지갑과 카드 한 장',''),
  ('pill','먹는 약','약 봉투째 넣어요. 한 달 치까지만 돼요'),
  ('gla','안경과 돋보기',''),
  ('bat','보조배터리','한 사람 2개까지. 비행기에서는 안 써요'),
  ('tis','손수건, 휴지, 마스크','손 닦는 종이가 없는 화장실이 많아요')]),
 dict(c=BLUE,t='캐리어에 넣을 것',x='15kg을 넘지 않게, 반은 비워 가요',k='l',v=[
  ('wear','옷 이틀 치와 잠옷','방에 세탁기가 있어서 빨아 입어요'),
  ('mit','장갑, 귀 덮는 모자, 목도리','낮 9도, 밤 3도쯤. 패딩은 입고 가요'),
  ('bot','화장품, 면도기, 빗','수건과 칫솔은 방에 있어요'),
  ('bag','접는 장바구니와 지퍼백','올 때 짐이 늘어요'),
  ('shoe','운동화는 신고 가기','하루에 5~8km를 걸어요')],
  f=('아들이 챙길게요','우비, 핫팩, 11자 플러그, 상비약, 엔화')),
 dict(c=RED,t='가져가면 안 되는 것',x='모르고 넣으면 공항에서 걸려요',k='x',v=[
  ('일본에 못 가져가요',[('고기가 든 음식','김밥, 만두, 햄, 소시지, 육포'),('과일과 채소','사과, 배, 귤, 고추'),('약 가운데 몇 가지','코막힘 약, 기침약, 센 진통제, 수면제, 살 빼는 약. 먼저 찍어서 보내 주세요')]),
  ('캐리어에 넣으면 안 돼요',[('보조배터리','꼭 손가방에 넣어요')]),
  ('손가방에 넣으면 안 돼요',[('100mL 넘는 물, 화장품, 고추장','캐리어에 넣어요'),('칼과 가위','캐리어에 넣어요')]),
  ('아예 못 가져가요',[('배터리가 안 빠지는 무선 고데기','')])]),
 dict(c=NAVY,t='1월 5일, 일본 가는 날',x='화요일이에요. 빨간 시각은 꼭 지켜요',k='t',v=[
  ('10:35','세종터미널에서 모여요','여권부터 봐요',0),
  ('10:50','청주공항 가는 B3 버스','한 시간 반 걸려요',1),
  ('12:20','청주공항 도착','캐리어를 부치고 점심을 먹어요',0),
  ('13:20','보안 검사 줄 서기','',1),
  ('14:40','비행기 출발','한 시간 반 걸려요',1),
  ('16:10','일본 고베공항 도착','입국 심사를 받고 짐을 찾아요',0),
  ('17:26','오사카 가는 버스','놓치면 한 시간 넘게 기다려요',1),
  ('18:30','저녁은 초밥','',0),
  ('20:00','숙소 도착','',0)]),
 dict(c=NAVY,t='청주공항에서',x='12시 20분부터 14시 40분까지',k='n',v=[
  ('캐리어 부치기','여권을 보여 줘요. 보조배터리를 뺐는지 한 번 더 봐요. 13시 40분에 닫아요.'),
  ('점심 먹기','2층 푸드코트예요. 안으로 들어가면 먹을 곳이 거의 없어요.'),
  ('보안 검사','물은 버려요. 외투를 벗고, 휴대폰과 지갑은 바구니에 넣어요.'),
  ('출국 심사','여권을 들고 지나가요.'),
  ('탑승구에서 기다리기','화장실에 다녀와요. 14시 10분쯤부터 타요.'),
  ('비행기 안','보조배터리는 위 선반에 넣지 말고 몸에 지녀요. 충전도 하면 안 돼요.')]),
 dict(c=GREEN,t='일본 고베공항에 내리면',x='내 이름이 적힌 QR 그림을 열어 둬요',k='n',v=[
  ('셔틀버스로 터미널 가기','비행기에서 내려 바로 타요. 빨리 움직여요.'),
  ('입국 심사','여권과 QR을 보여 줘요. 손가락 지문과 얼굴 사진을 찍어요.',[('며칠 있어요?','5일','이츠카칸데스'),('왜 왔어요?','관광이요','칸코데스')]),
  ('캐리어 찾기','캐리어 네 개가 다 있는지 세요.'),
  ('세관','여권과 QR을 또 보여 줘요. 신고할 것이 있냐고 하면 "아리마센"(없어요)이라고 해요.'),
  ('화장실 들르고 버스 줄 서기','17시 26분 버스예요. 버스에는 화장실이 없어요.')],
  f=('여권 스티커','심사 때 여권에 붙여 주는 스티커는 떼지 않아요. 면세 받을 때 써요.'))]
CSS='''@font-face{font-family:P;font-weight:500;src:url(font/Pretendard-Medium.woff2)}@font-face{font-family:P;font-weight:600;src:url(font/Pretendard-SemiBold.woff2)}@font-face{font-family:P;font-weight:700;src:url(font/Pretendard-Bold.woff2)}@font-face{font-family:P;font-weight:800;src:url(font/Pretendard-ExtraBold.woff2)}
*{box-sizing:border-box;margin:0;padding:0}body{background:#999}
.c{width:360px;height:640px;background:#fff;color:#16202a;font:500 16px/1.42 P,"Noto Sans CJK KR",sans-serif;word-break:keep-all;display:flex;flex-direction:column;overflow:hidden;position:relative;letter-spacing:-.01em}
header{background:var(--k);color:#fff;padding:17px 18px 14px;display:grid;grid-template-columns:auto 1fr;gap:0 13px;align-items:center}
header i{grid-row:1/3;width:46px;height:46px;border-radius:50%;background:#fff;color:var(--k);font:800 27px/46px P;text-align:center}
header h1{font-size:25px;line-height:1.24;font-weight:800;letter-spacing:-.025em}header p{font-size:15.5px;line-height:1.36;font-weight:600;opacity:.95;margin-top:2px}
main{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;padding:7px 18px 5px;min-height:0}
b{font-weight:700;font-size:20px;line-height:1.28;display:block;letter-spacing:-.02em}small{display:block;font-size:17px;line-height:1.36;color:#3d4854;margin-top:2px;text-wrap:pretty}.x small,#c7 small{font-size:16px}
.r{display:grid;gap:0 13px;align-items:center}
.d .r{grid-template-columns:62px 1fr;align-items:start}.d time{font:700 17px/1.2 P;color:var(--k);padding-top:3px;white-space:nowrap}.d .r+.r{border-top:1.5px solid #e4e0d8;padding-top:11px}
.l .r{grid-template-columns:44px 1fr}.l .ic{width:44px;height:44px;border-radius:13px;background:#e8effb;color:var(--k);display:grid;place-items:center}svg{width:25px;height:25px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.t .r{grid-template-columns:62px 1fr;align-items:start;position:relative}.t time{font:700 20px/1.28 P;font-variant-numeric:tabular-nums;text-align:right;color:#4a5563}.t .m time,.t .m b{color:#b9141f}.t{padding-left:12px}
.n .r{grid-template-columns:34px 1fr;align-items:start}.n .r>i{width:34px;height:34px;border-radius:50%;background:var(--k);color:#fff;font:800 19px/34px P;text-align:center;margin-top:-2px}
.q{display:grid;grid-template-columns:auto auto 1fr;gap:3px 12px;margin-top:7px;padding:8px 11px;border-radius:11px;background:#e6f2ea;font-size:16px;line-height:1.35}.q b{font-size:16px;line-height:1.35}.q span{white-space:nowrap}
.x section{border-left:6px solid var(--k);padding-left:12px}.x h2{font:800 17px/1.3 P;color:var(--k);margin-bottom:3px}.x .r+.r{margin-top:6px}.x b{font-size:19px}.x small{margin-top:0}
footer{margin:0 18px 8px;padding:9px 13px;border-radius:12px;background:#f3efe6;font-size:16px;line-height:1.38}footer b{font-size:16px;display:inline;margin-right:7px}
.e{display:flex;justify-content:space-between;padding:7px 18px 11px;font-size:13.5px;line-height:1.2;color:#5b6672;font-weight:600}'''
def body(s):
  k,v=s['k'],s['v'];sm=lambda t:f'<small>{E(t)}</small>' if t else ''
  if k=='d':return ''.join(f'<div class="r"><time>{E(a)}</time><div><b>{E(b)}</b>{sm(c)}</div></div>' for a,b,c in v)
  if k=='l':return ''.join(f'<div class="r"><div class="ic"><svg viewBox="0 0 24 24">{ICON[a]}</svg></div><div><b>{E(b)}</b>{sm(c)}</div></div>' for a,b,c in v)
  if k=='t':return ''.join(f'<div class="r{" m" if m else ""}"><time>{a}</time><div><b>{E(b)}</b>{sm(c)}</div></div>' for a,b,c,m in v)
  if k=='n':return ''.join(f'<div class="r"><i>{i+1}</i><div><b>{E(r[0])}</b>{sm(r[1])}'+(('<div class="q">'+''.join(f'<span>{E(a)}</span><b>{E(b)}</b><span>{E(c)}</span>' for a,b,c in r[2])+'</div>') if len(r)>2 else '')+'</div></div>' for i,r in enumerate(v))
  if k=='x':return ''.join(f'<section><h2>{E(h)}</h2>'+''.join(f'<div class="r"><b>{E(a)}</b>{sm(b)}</div>' for a,b in L)+'</section>' for h,L in v)
def page(i,s,n):
  f=s.get('f');return f'<div class="c" id="c{i}" style="--k:{s["c"]}"><header><i>{i}</i><h1>{E(s["t"])}</h1><p>{E(s["x"])}</p></header><main class="{s["k"]}">{body(s)}</main>'+(f'<footer><b>{E(f[0])}</b>{E(f[1])}</footer>' if f else '')+f'<div class="e"><span>오사카 가족여행, 1월 5일 화요일 출발</span><span>{n}장 가운데 {i}</span></div></div>'
def alt(s):
  """그림을 못 보는 사람과 찾기를 위한 글"""
  o=[s['t'],s['x']]
  for r in s['v']:
    if s['k']=='x':o.append(r[0]+': '+', '.join(a+(f' ({b})' if b else '') for a,b in r[1]))
    elif s['k']=='l':o.append(r[1]+(f' ({r[2]})' if r[2] else ''))
    elif s['k'] in 'dt':o.append(f'{r[0]} {r[1]}'+(f'. {r[2]}' if r[2] else ''))
    else:o.append(r[0]+'. '+r[1]+(' '+' '.join(f'{a} {b}, {c}.' for a,b,c in r[2]) if len(r)>2 else ''))
  if s.get('f'):o.append(': '.join(s['f']))
  return '\n'.join(o)
_I=open('/home/claude/v42/web/icons.html',encoding='utf-8').read();ICON={**{m.group(1):m.group(2) for m in re.finditer(r'<symbol id="i-([a-z0-9]+)"[^>]*>(.*?)</symbol>',_I,re.S)},
 'pass':'<rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="10" r="3.2"/><path d="M9 17h6"/>',
 'cell':'<rect x="7" y="2.5" width="10" height="19" rx="2.2"/><path d="M11 18.3h2"/>',
 'wal':'<path d="M4 8V7a2 2 0 0 1 2-2h11.500v3"/><rect x="4" y="8" width="17" height="11.5" rx="2"/><circle cx="16.700" cy="13.800" r="1"/>',
 'gla':'<circle cx="6.600" cy="14" r="3.700"/><circle cx="17.400" cy="14" r="3.700"/><path d="M10.200 13.300c1-.9 2.600-.9 3.600 0M2.900 13l1.800-5.500M21.100 13l-1.800-5.500"/>',
 'bat':'<rect x="2.500" y="7" width="16.500" height="10" rx="2"/><path d="M21.700 10.500v3M11.600 9l-2.400 3h3.400l-2.400 3"/>',
 'tis':'<path d="M3.500 12h17v7a1.500 1.500 0 0 1-1.500 1.500H5A1.500 1.500 0 0 1 3.500 19z"/><path d="M8 12c0-3 1-4.500 1.800-8 2 1.400 4 1.400 6.200 1-1.300 2.500-1 4.500 0 7"/>',
 'mit':'<path d="M6.500 20.500H15V16c2.200-1.400 3.800-3 4.300-5 .3-1.400-1.400-2.100-2.400-1L15 12V7a4.250 4.250 0 0 0-8.500 0z"/><path d="M6.500 17H15"/>',
 'bot':'<path d="M9.500 3h5v3.500h-5z"/><path d="M8 10.500a3.500 3.500 0 0 1 3-4h2a3.500 3.500 0 0 1 3 4v9a1.500 1.500 0 0 1-1.500 1.500h-5A1.500 1.500 0 0 1 8 19.500z"/><path d="M8 13.500h8"/>'}
async def main():
  from playwright.async_api import async_playwright
  n=len(CARDS);h='/home/claude/v42/_card.html';open(h,'w',encoding='utf-8').write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>'+''.join(page(i+1,s,n) for i,s in enumerate(CARDS)))
  os.makedirs(OUT,exist_ok=True);M=[];bad=0
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu','--allow-file-access-from-files']);pg=await b.new_page(viewport={'width':360,'height':640},device_scale_factor=3)
    await pg.goto('file://'+h);await pg.evaluate('document.fonts.ready');await asyncio.sleep(.4)
    print('글꼴',await pg.evaluate('[...document.fonts].map(f=>f.weight+f.status).join(" ")'))
    for i,s in enumerate(CARDS):
      e=pg.locator(f'#c{i+1}');q=await e.evaluate("e=>{const m=e.querySelector('main'),R=[...m.querySelectorAll('*')].map(x=>x.getBoundingClientRect()),b=m.getBoundingClientRect(),k=[...m.children],g=k.slice(1).map((x,j)=>x.getBoundingClientRect().top-k[j].getBoundingClientRect().bottom);return[Math.round(m.scrollHeight-m.clientHeight),Math.round(Math.max(...R.map(r=>r.right))-b.right),Math.round(Math.min(...g))]}")
      d=await e.screenshot(type='png');f=f'{i+1}_{hashlib.md5(d).hexdigest()[:6]}.png';open(OUT+f,'wb').write(d);M.append(dict(f=f,t=s['t'],a=alt(s)));print(i+1,s['t'],len(d)//1024,'KB','넘침',q[0],'오른쪽',q[1],'사이',q[2]);bad|=q[0]>0 or q[1]>0 or q[2]<4
    await b.close()
  for f in glob.glob(OUT+'[0-9]_*.png'):
    if os.path.basename(f) not in {m['f'] for m in M}:os.remove(f)
  json.dump(M,open(META,'w'),ensure_ascii=False,indent=0);print('그림',n,'장','글이 넘쳐요' if bad else '딱 맞아요')
if __name__=='__main__':asyncio.run(main())
