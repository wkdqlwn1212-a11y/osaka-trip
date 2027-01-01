# 엄마 아빠께 보내는 그림 더 (짐 자세히, 휴대폰, 돈, 일본에서, 날마다, 돌아올 때, 유니버설, 비짓 재팬 웹 따라 하기)
#   python3 cards2.py [묶음 ...]   → /home/claude/out_pk2/<묶음>/ (대화로 보낼 파일) + plan/img/pk/<묶음><번호>_해시.png + card2.json(앱이 읽는 목록)
# 한 장 = 휴대폰 한 화면(1080×1920). 공개 앱이라 이름, 전화번호, 여권 정보는 안 넣어요.
import asyncio,json,hashlib,os,glob,sys,re
import card as C
E=C.E;ICON=C.ICON;BLUE,RED,NAVY,GREEN=C.BLUE,C.RED,C.NAVY,C.GREEN;PURPLE,BROWN='#5b3aa0','#8a4b12'
OUT=C.OUT;META='/home/claude/v42/card2.json';SEND='/home/claude/out_pk2/'
ICON.update({'home2':'<path d="M4 11.500 12 4.500l8 7"/><path d="M6 10v9.500h12V10"/><path d="M10 19.500v-5h4v5"/>','case':'<rect x="5" y="7" width="14" height="13" rx="2"/><path d="M9.500 7V4h5v3M9 7v13M15 7v13M7.500 20v1.500M16.500 20v1.500"/>'})
SETS=[]
ORD='vpmujd'   # 묶음 1~6 차례. 그림 맨 위 띠와 파일 이름에 번호가 들어가요
def S(k,n,c,L):SETS.append(dict(k=k,n=n,c=c,v=L,no=ORD.index(k)+1))
# ── 짐 자세히 ──
S('p','짐',BLUE,[
 dict(i='wear',t='캐리어: 옷',x='한 사람 것이에요. 넣으면서 하나씩 표시해요',k='c',v=[
  ('패딩과 편한 운동화','입고, 신고 가요'),('따뜻한 윗옷 2벌','얇은 것을 겹쳐 입는 게 좋아요'),('바지 2벌','하나는 입고 가요'),('내복 위아래','유니버설 가는 날 꼭 입어요'),
  ('속옷 3벌',''),('양말 4켤레','두꺼운 것 2켤레. 교토 절은 신발을 벗어요'),('잠옷','방에 없어요'),('장갑, 목도리, 귀 덮는 모자','밤에 3도쯤이에요'),('편한 손가방 하나','양손이 비는 어깨 가방이 좋아요')],
  f=('빨래','방에 세탁기와 세제가 있고, 욕실에서 밤새 말라요')),
 dict(i='bot',t='캐리어: 씻고 바르는 것',x='100mL 넘는 병은 꼭 캐리어에 넣어요',k='c',v=[
  ('스킨, 로션, 선크림',''),('세수 비누, 화장 지우는 것',''),('화장품',''),('면도기',''),('빗과 머리끈','방에 없어요'),('립밤과 핸드크림','겨울이라 많이 건조해요'),('면봉, 손톱깎이',''),('렌즈 물품이나 여벌 안경',''),('물티슈','')],
  f=('방에 있는 것','수건, 칫솔, 샴푸와 비누, 드라이어, 실내화')),
 dict(i='pill',t='캐리어: 약',x='매일 먹는 약만 손가방에 넣어요',k='c',v=[
  ('매일 먹는 약','손가방에. 약 봉투째, 한 달 치까지'),('소화제',''),('두통약',''),('감기약','약국에서 "일본에 가져가요"라고 말해요'),('멀미약','유니버설 가는 날 써요'),('설사약',''),('파스, 밴드, 바르는 연고',''),('인공눈물',''),('마스크','하루에 하나')],
  f=('먼저 물어봐요','코막힘 약, 기침약, 센 진통제, 수면제, 살 빼는 약')),
 dict(i='bag',t='캐리어: 그 밖의 것',x='집에 없는 것은 미리 말해 주세요',k='c',v=[
  ('휴대폰 충전기와 선',''),('11자 플러그','일본은 콘센트 모양이 달라요'),('접는 우산과 우비','놀이공원 줄에서는 우비가 편해요'),('핫팩','하루에 2개씩'),('접는 방석','바깥에서 쇼를 볼 때 깔아요'),('접는 가방','올 때 선물을 넣어요'),('지퍼백과 비닐봉지','젖은 옷, 쓰레기, 화장품'),('귀마개와 안대','숙소가 기찻길 가까이예요'),('이어폰','')],
  f=('보조배터리','캐리어에 넣으면 안 돼요. 꼭 손가방에')),
 dict(i='pass',t='손가방에 넣을 것',x=C.CARDS[1]['x'],k='l',v=C.CARDS[1]['v']),
 dict(i='x',c=RED,t='가져가면 안 되는 것',x=C.CARDS[3]['x'],k='x',v=C.CARDS[3]['v']),
 dict(i='home2',t='집을 비우기 전에',x='1월 5일 아침, 나가기 전에 봐요',k='c',v=[
  ('보일러는 끄지 말고 외출로','추워서 얼 수 있어요'),('가스 밸브 잠그기',''),('창문 잠그기',''),('안 쓰는 콘센트 뽑기','냉장고는 그대로 둬요'),('음식물 쓰레기 버리기',''),('상하는 반찬 치우기','9일 낮에 집에 와요'),('택배 오는 날 바꾸기',''),('휴대폰 가득 충전하기',''),('여권 다시 보기','문을 잠그기 전에 한 번 더')])])
# ── 휴대폰과 돈 ──
S('m','휴대폰과 돈',NAVY,[
 dict(i='cell',t='일본에서 인터넷 켜기',x='고베공항에 내리면 이 순서로 해요',k='n',v=[
  ('비행기 모드 끄기','화면 위에서 아래로 쓸어내려 비행기 그림을 눌러요.'),
  ('설정 열기','아이폰은 "셀룰러", 갤럭시는 "연결 → SIM 관리자"예요.'),
  ('일본 유심 켜기','아들이 넣어 둔 유심이에요. 데이터를 이것으로 골라요.'),
  ('데이터 로밍 켜기','일본 유심에만 켜요. 한국 유심은 꺼 둬요.'),
  ('카톡 보내 보기','가족 방에 "도착"이라고 보내요. 안 되면 휴대폰을 껐다 켜요.')],
  f=('지우지 마세요','일본 유심을 지우면 다시 못 넣어요')),
 dict(i='say',t='휴대폰에 깔 것',x='떠나기 전에 와이파이로 깔아요',k='l',v=[
  ('say','파파고','일본어 글자를 찍으면 한국말로 바꿔 줘요'),('pin','구글 지도','길 찾기. 오사카 지도를 미리 받아 둬요'),('list','우리 여행 앱','날마다 어디 가는지 나와요'),('ride','유니버설 앱','놀이공원 지도와 기다리는 시간'),('out','카카오톡 가족 방','사진과 내 위치를 보내요')]),
 dict(i='say',t='파파고로 메뉴판 읽기',x='일본어를 몰라도 돼요',k='n',v=[
  ('파파고 열기',''),('위쪽을 일본어 → 한국어로','반대로 되어 있으면 가운데 화살표를 눌러요.'),('"이미지" 누르기','사진기 그림이에요.'),('메뉴판 찍기','글자가 화면에 꽉 차게 찍어요.'),('한국말로 바뀐 것 보기','먹고 싶은 것을 손가락으로 가리켜요.')],
  f=('말로 할 때','"대화"를 누르고 한국말로 말하면 일본말이 나와요')),
 dict(i='yen',t='돈과 카드',x='현금과 카드를 둘 다 써요',k='l',v=[
  ('yen','현금은 조금','절, 길거리 음식, 작은 가게는 현금만 받아요'),('wal','카드는 비밀번호로','서명 대신 네 자리를 눌러요'),('x','원화로 낼까요? 아니요','엔화(JPY)를 골라야 덜 나가요'),('train','전철은 교통카드로','6일 아침에 역에서 만들어요'),('ok','팁은 안 줘요','돈은 계산대 앞 작은 접시에 놓아요')]),
 dict(i='yen',t='면세로 물건 사기',x='약, 과자, 화장품, 옷이 돼요',k='n',v=[
  ('한 가게에서 5,500엔 넘게','같은 날 같은 가게에서 사요.'),('내 여권과 내 카드로 내기','다른 사람 카드로 내면 안 돼요.'),('세금까지 다 내기','돈은 나중에 카드로 돌아와요.'),('받은 QR은 아들에게','그 자리에서 카드를 등록해요.'),('뜯지 않고 가져가기','과자와 약은 하나만 뜯어도 안 돼요.'),('9일 공항에서 여권 대기','짐을 부치기 전에 해요.')])])
# ── 일본에서 ──
S('j','일본에서',GREEN,[
 dict(i='walk',t='한국과 다른 것',x='몇 가지만 알면 편해요',k='l',v=[
  ('walk','길 건널 때 오른쪽부터','차가 한국과 반대로 다녀요'),('up','에스컬레이터는 앞사람처럼','오사카는 오른쪽에 서요'),('train','전철에서는 작은 소리로','통화는 내려서 해요'),('bag','쓰레기는 봉지에','길에 쓰레기통이 거의 없어요'),('wc','휴지는 변기에 넣어요','물 내리는 단추는 大(큰 것), 小(작은 것)'),('x','길에서 담배 안 돼요','피우는 방에서만 돼요')]),
 dict(i='say',t='이 말만 알면 돼요',x='그대로 읽거나, 화면을 보여 줘요',k='q',v=[
  ('고마워요','아리가토 고자이마스','ありがとうございます'),('실례해요, 저기요','스미마센','すみません'),('이거 주세요','코레오 쿠다사이','これをください'),('화장실이 어디예요?','토이레와 도코데스카','トイレはどこですか？'),('계산해 주세요','오카이케 오네가이시마스','お会計お願いします'),('물 주세요','오미즈 쿠다사이','お水ください'),('몸이 안 좋아요','구아이가 와루이데스','具合が悪いです')]),
 dict(i='bed',t='숙소 주소',x='택시 기사님께 이 화면을 보여 줘요',k='h',v=dict(a='ここまでお願いします',b='b&Namba4',c='大阪市西成区<br>北開1丁目2-25',d='JR今宮駅 西口から徒歩4分',e='"여기까지 가 주세요"라고 적혀 있어요. 아들과 떨어졌을 때도 이 화면을 보여 줘요.')),
 dict(i='bed',t='숙소에서',x='방이 두 개예요. 밤에는 조용히 해요',k='l',v=[
  ('lock','문 여는 방법은 5일에 와요','가족 방에 올려 둘게요'),('up','난방은 에어컨으로','리모컨에서 暖房(난방)을 눌러요'),('wear','빨래는 밤에','세탁기를 돌리고 욕실에 널면 말라요'),('cup','물은 그냥 마셔도 돼요','수돗물을 마실 수 있어요'),('moon','밤에는 불을 켜고 걸어요','침대 단 모서리가 뾰족해요'),('store','편의점은 걸어서 2분','아침거리를 사 와요')]),
 dict(i='pin',t='길을 잃었을 때',x='혼자 찾아다니지 않아요',k='n',v=[
  ('그 자리에 서 있기','움직이면 더 못 찾아요.'),('카톡으로 사진 보내기','가게 간판이 보이게 찍어요.'),('내 위치 보내기','카톡에서 + 를 누르고 "지도"를 눌러요.'),('답이 없으면 만날 곳으로','7일은 호젠지 이끼 불상, 8일은 산넨자카 청룡원 문 앞이에요.'),('그래도 안 되면 택시','숙소 주소 그림을 보여 주고 숙소로 가요.')]),
 dict(i='phone',c=RED,t='급할 때 누를 번호',x='일본에서는 번호가 달라요',k='u',v=[
  ('119','구급차, 불','한국과 같아요'),('110','경찰','한국은 112, 일본은 110'),('050-3816-2787','관광객 도움 전화','한국말로 돼요. 24시간'),('06-4256-2345','오사카 총영사관','여권을 잃어버렸을 때'),('+82-2-3210-0404','영사콜센터','한국말로 돼요. 24시간')])])
# ── 날마다 ──
S('d','날마다 하는 일',PURPLE,[
 dict(i='ok',t='떠나기 전에 할 일',x=C.CARDS[0]['x'],k='d',v=[('먼저','비짓 재팬 웹 하기','1묶음 그림을 보고 그대로 따라 해요. 어려우면 여권을 아들에게 주세요.')]+C.CARDS[0]['v'][1:3]+[('4일 월','짐 싸기','2묶음 그림을 보고 넣어요. 빨간 그림에 있는 것은 빼요.')]+C.CARDS[0]['v'][4:]),
 dict(i='plane',t='1월 5일, 일본 가는 날',x=C.CARDS[4]['x'],k='t',v=C.CARDS[4]['v']),
 dict(i='plane',t='청주공항에서',x=C.CARDS[5]['x'],k='n',v=C.CARDS[5]['v']),
 dict(i='plane',t='일본 고베공항에 내리면',x=C.CARDS[6]['x'],k='n',v=C.CARDS[6]['v'],f=C.CARDS[6]['f']),
 dict(i='ride',t='1월 6일, 유니버설',x='빨간 시각에는 꼭 모여요',k='t',v=[
  ('9:15','숙소에서 나가요','아침은 방에서 먹어요',0),('10:10','세일러문 영화','앉아서 봐요',0),('11:50','공룡 만나기','식당 앞 광장이에요',0),('12:30','워터월드 큰 쇼','추우니 핫팩과 방석',1),('13:45','닌텐도 구역 앞','마리오 카트를 넷이 타요',1),('15:45','마법 동물 만나기','해리포터 마을 우체국 앞',0),('16:00','늦은 점심','',0),('17:30','눈 내리는 밤 쇼','',1),('18:15','따뜻한 극장 쇼','부모님만. 앉아서 봐요',0),('20:30','숙소','만두와 도시락',0)]),
 dict(i='star',t='1월 7일, 오사카성과 쇼핑',x='쫓기지 않는 날이에요',k='t',v=[
  ('9:25','숙소에서 나가요','여권을 챙겨요',0),('10:20','오사카성','엘리베이터로 올라가요',0),('12:15','택시로 백화점','9층에 포켓몬 가게가 있어요',0),('13:05','10층 장어집 앞','점심은 장어덮밥',1),('14:00','옷과 신발 구경','3층 케이크 가게에서 쉬어도 돼요',0),('16:50','돈키호테','약, 과자를 한 번에 사요',0),('17:40','도톤보리 다리','사람이 많아요. 가방은 앞으로',0),('18:30','저녁은 큰 초밥','',0),('20:00','택시로 숙소','',0)]),
 dict(i='walk',t='1월 8일, 교토',x='두꺼운 양말을 신어요',k='t',v=[
  ('10:00','숙소에서 나가요','기차로 가요. 앉아서 가요',0),('11:35','겐닌지','신발을 벗고 들어가는 조용한 절',0),('12:40','점심','따뜻한 두부와 튀김 정식',0),('14:10','청수사','택시로 올라가요',0),('15:30','산넨자카에서 쉬기','당고를 먹어요. 돌계단 조심',0),('16:50','야사카 신사','등불이 켜질 때예요',0),('18:10','저녁은 돈까스','',0),('19:38','돌아오는 기차','놓치지 않게 일찍 가요',1),('21:00','숙소, 짐 싸기','내일 아침 일찍 나가요',0)]),
 dict(i='plane',t='1월 9일, 집에 오는 날',x='아침 6시에 일어나요',k='t',v=[
  ('6:55','택시 두 대','두 명씩 나눠 타요',1),('7:32','공항 가는 기차','라피트예요. 자리가 정해져 있어요',1),('8:10','간사이공항 도착','',0),('8:15','면세 확인 기계','짐을 부치기 전에 여권을 대요',1),('8:30','짐 부치기','보조배터리는 빼요',0),('9:15','안에 들어가서 아침밥','',0),('10:20','비행기 타는 곳','',1),('11:00','비행기 출발','',1),('12:45','청주공항 도착','버스를 타고 세종으로 가요',0)]),
 dict(i='x',c=RED,t='한국에 못 가져오는 것',x='선물을 사기 전에 봐요',k='x',v=[
  ('먹을 것',[('고기가 든 것','돼지고기 만두, 육포, 고기 든 라면과 카레'),('생과일','귤과 사과는 숙소에서 다 먹어요'),('컵에 든 곤약 젤리','')]),
  ('약',[('이브, 파브론골드','일본에서 유명한 두통약과 감기약이에요')]),
  ('돈',[('한 사람 800달러까지','넘으면 공항에서 스스로 말해요')])])])
# ── 유니버설 ──
S('u','유니버설',BROWN,[
 dict(i='ride',t='가는 날 챙길 것',x='하루 종일 밖에 있어요',k='c',v=[
  ('내복과 패딩','밤에는 많이 추워요'),('장갑, 목도리, 귀 덮는 모자',''),('핫팩 2개','하나는 저녁에 뜯어요'),('접는 방석','워터월드 의자가 차가워요'),('우비','비가 오면 우산보다 편해요'),('멀미약','놀이기구를 타기 전에 미리 먹어요'),('물 한 병','물은 들고 들어가도 돼요'),('휴대폰과 보조배터리',''),('입장권 그림','가족 방에 올려 둔 것을 저장해요')],
  f=('여권','기념품 면세 때문에 아들이 챙겨요'))])
# ── 비짓 재팬 웹 따라 하기 ── 화면은 디지털청 공식 안내(services.digital.go.jp/ko/visit-japan-web/guide, CC BY 4.0 호환)의 한국어 화면을 보고 다시 그림.
#   질문 글: 본인 정보 4가지(공식 설명서와 2026-12 글), 검역 1가지(공식 그림), 입국심사 3가지, 세관 8가지(일본 세관 한국어 신고서 C5360-C)
#   각자 자기 휴대폰, 자기 여권으로 하는 순서예요(동반가족 안 씀)
TEAL='#0f5c63'
def ph(x,t=''):return f'<div class="ph"><div class="hb"><u>≡</u>Visit Japan Web<u>?</u></div>{"<h4>"+t+"</h4>" if t else ""}<div class="pb">{x}</div></div>'
def bx(t,st='',hit=0,off=0,sub=''):
  c={'미등록':'sr','등록완료':'sb'}.get(st,'');return f'<div class="bx{" hit" if hit else ""}{" off" if off else ""}"><span>{t}{f"<em>{sub}</em>" if sub else ""}</span>{f"<i class={c}>{st}</i>" if st else ""}</div>'
def bt(t,hit=0,off=0,w=0):return f'<div class="bt{" hit" if hit else ""}{" off" if off else ""}{" w" if w else ""}">{t}</div>'
def h3(t):return f'<h3>{t}</h3>'
def qa(n,q,ans,no='',lab=('있음','없음')):return f'<div class="qa"><b><i>{n}</i>{q}</b><div class="op">'+''.join(f'<span class="{"y" if j==ans else ""}">{l}</span>' for j,l in enumerate(lab))+f'</div>{f"<small>{no}</small>" if no else ""}</div>'
def fd(L):return '<div class="fd">'+''.join(f'<div><small>{a}</small><b>{b}</b>{f"<em>{c}</em>" if c else ""}</div>' for a,b,c in L)+'</div>'
def say(*L):return '<div class="sy">'+''.join(f'<p>{x}</p>' for x in L)+'</div>'
SRC='화면: 일본 디지털청 안내를 보고 다시 그림'
V=[]
def W(t,x,v,f=None,a=''):V.append(dict(t=t,x=x,k='raw',v=v,f=f,src=SRC,a=a))
V.append(dict(i='cell',t='준비할 것',x='일본 입국을 QR로 빨리 하는 곳이에요',k='l',v=[
  ('pass','내 여권','진짜 여권이 있어야 해요'),('cell','내 휴대폰','각자 자기 휴대폰으로 해요'),('say','이메일 주소','네이버 메일도 돼요'),('clock','20분쯤','집에서 와이파이로 해요'),('yen','돈은 안 들어요','카드 번호를 물으면 가짜예요')],
  f=('어려우면','여권을 아들에게 주세요. 네 명 것을 한꺼번에 해 드려요')))
W('1. 사이트 열기','인터넷 주소: www.vjw.digital.go.jp',
  ph('<div class="ln">Language <b class="hit">한국어 ▾</b></div><p class="ct">로그인</p><label>이메일 주소</label><div class="ip"></div><label>비밀번호</label><div class="ip"></div>'+bt('로그인',w=1)+'<div class="ob hit">계정 신규 생성</div>')+say('<i>1</i>일본어나 영어로 나오면 위에서 <b>한국어</b>를 골라요. 다 한국어로 바뀌어요','<i>2</i>맨 아래 <b>계정 신규 생성</b>을 눌러요'),
  f=('앱이 아니에요','앱 가게에는 없어요. 인터넷에서 주소로 열어요'),a='앱이 아니라 사이트예요. 인터넷에서 www.vjw.digital.go.jp 를 열고 한국어를 고른 다음, 맨 아래 계정 신규 생성을 눌러요.')
W('2. 계정 만들기','이메일과 비밀번호를 정해요',
  ph('<label>이메일 주소</label><div class="ip v">내 이메일</div><label>비밀번호</label><div class="ip v">Abcdefg12!</div><label>확인 코드</label><div class="ip v">메일로 온 숫자 6개</div>','계정 신규 생성')+say('<i>1</i>약관 두 개에 표시하고 <b>다음</b>을 눌러요','<i>2</i>비밀번호는 <b>10자 이상</b>. 대문자, 소문자, 숫자, 기호가 다 들어가야 해요','<i>3</i>메일로 온 <b>숫자 6개</b>를 넣어요. 그동안 이 화면을 닫지 않아요'),
  f=('적어 두기','이메일과 비밀번호를 종이에 적어 둬요'),a='약관에 동의하고 이메일과 비밀번호를 넣어요. 비밀번호는 10자 이상이고 대문자, 소문자, 숫자, 기호가 다 들어가야 해요. 메일로 온 숫자 6개를 넣어요.')
W('3. 본인 정보 누르기','로그인하면 이 화면이 나와요',
  ph(h3('이용자 등록')+bx('본인 정보','미등록',1)+bx('동반가족 정보','미등록',0,1)+h3('입국·귀국 예정 등록')+bt('+ 입국·귀국 예정 신규 등록',0,1)+h3('입국 후 정보')+'<div class="two"><div class="bx off"><span>여행보험</span></div><div class="bx off"><span>재해 정보</span></div></div>')+say('<b>본인 정보</b>를 눌러요','동반가족 정보는 안 눌러도 돼요. 각자 자기 것을 해요'),
  a='로그인한 첫 화면에서 본인 정보를 눌러요.')
W('4. 질문 네 가지','파란 칸을 그대로 누르면 돼요',
  qa(1,'일본 정부가 발행한 여권을 가지고 있습니까?',1)+qa(2,'일본에 살고 있고, 재입국 허가를 받아 들어갑니까?',1)+qa(3,'면세 QR코드를 이용하시겠습니까?',0,'물건을 살 때 여권 대신 써요')+qa(4,'일본 입국 VISA를 가지고 계십니까?',1,'이 질문은 여권을 찍은 다음에 나와요'),
  a='질문 네 가지. 1 일본 정부가 발행한 여권을 가지고 있습니까? 없음. 2 일본에 살고 있고 재입국 허가를 받아 들어갑니까? 없음. 3 면세 QR코드를 이용하시겠습니까? 있음. 4 일본 입국 VISA를 가지고 계십니까? 없음.')
W('5. 여권 찍기','사진이 나온 쪽을 찍어요',
  say('<i>1</i><b>여권 촬영하기</b>를 누르고 카메라를 허용해요','<i>2</i>밝은 곳에서 네 귀퉁이가 다 나오게, 빛이 번쩍이지 않게 찍어요','<i>3</i>여권번호, 영어 이름, 생일, 만료일이 여권과 같은지 봐요','<i>4</i>나머지 칸을 영어로 써요')+fd([('직업','HOUSEWIFE (주부)','회사원 OFFICE WORKER, 자영업 SELF-EMPLOYED'),('나라','REPUBLIC OF KOREA',''),('도시','SEJONG','사는 도시를 영어로 써요')]),
  f=('자꾸 안 찍히면','질문 3을 "없음"으로 바꾸면 손으로 쓸 수 있어요'),a='여권 촬영하기를 눌러 사진면을 찍어요. 직업, 나라 REPUBLIC OF KOREA, 도시는 영어로 써요.')
W('6. 비행기 넣기','첫 화면으로 돌아와서 눌러요',
  ph(h3('이용자 등록')+bx('본인 정보','등록완료')+h3('입국·귀국 예정 등록')+bt('+ 입국·귀국 예정 신규 등록',1))+say('다음 화면에서 <b>인용하지 않고 등록 진행</b>을 눌러요')+fd([('여행명','OSAKA','아무 이름이나 돼요'),('일본 도착 예정일','2027/01/05',''),('출발지','CHEONGJU','청주'),('항공사명','AERO K','목록에서 골라요'),('편명','3203','숫자만')]),
  a='입국·귀국 예정 신규 등록을 눌러요. 여행명 OSAKA, 도착 예정일 2027년 1월 5일, 출발지 CHEONGJU, 항공사 AERO K, 편명 3203.')
W('7. 숙소 넣기','일본에서 자는 곳이에요',
  fd([('우편번호','5570021','쓰고 나서 "우편번호로 자동 입력"을 눌러요'),('도도부현, 시구정촌','저절로 채워져요','오사카시 니시나리구로 나와요'),('그 뒤 주소','KITABIRAKI 1-2-25','예약 확인서와 다르면 확인서대로 써요'),('호텔명','b&amp;Namba4',''),('전화번호','8210으로 시작하는 내 번호','010에서 맨 앞 0을 빼요')])+say('<i>1</i>같이 가는 가족은 고르지 않아도 돼요','<i>2</i><b>입력 내용 확인</b>을 누르고, 다 맞으면 <b>등록</b>을 눌러요'),
  a='우편번호 5570021을 쓰고 우편번호로 자동 입력을 눌러요. 그 뒤 주소 KITABIRAKI 1-2-25, 호텔명 b&Namba4, 전화번호는 8210으로 시작하는 내 번호.')
W('8. 몸 상태 질문','만든 일정을 누르면 이 화면이 나와요',
  ph(h3('일본 입국·귀국 준비')+bx('VISA 연계','',0,1,'선택 사항')+bx('검역 (건강상태 확인)','',1)+bx('입국심사 및 세관신고','미등록'),'일본 입국·귀국 수속')+say('<b>검역</b>을 눌러요. 질문은 하나예요')+qa(1,'지금 컨디션에 이상(발열·기침)이 있습니까?',1,'열이나 기침이 있으면 "있음"을 눌러요'),
  f=('끝나면','"입국·귀국 수속으로 돌아가기"를 눌러요'),a='만든 일정을 누르고 검역(건강상태 확인)을 눌러요. 지금 컨디션에 이상(발열·기침)이 있습니까? 없음.')
W('9. 입국심사 질문','"입국심사 및 세관신고"를 눌러요',
  fd([('도항 목적','관광',''),('체재 예정 기간','5일','')])+'<div class="q8 q3">'+''.join(f'<div><i>{n}</i><b>{t}</b><span class="y">없음</span></div>' for n,t in enumerate(('일본에서 쫓겨나거나 입국을 거부당한 적이 있나요?','죄를 지어 유죄 판결을 받은 적이 있나요?','마약, 총, 칼, 화약을 가지고 있나요?'),1))+'<small>해당하는 것이 있으면 사실대로 "있음"을 눌러요</small></div><div class="nw"><em>새로 생긴 질문. 이것만 "예"</em>'+qa(4,'일본의 법을 지킬 생각이 있나요?',1,'1월 29일부터 나와요. 혹시 먼저 나와도 꼭 "예"를 눌러요. 칸 차례가 반대라 헷갈려요',('아니오','예'))+'</div>',
  f=('종이 신고서는','QR을 만들었으면 안 써도 돼요'),a='입국심사 및 세관신고를 눌러요. 도항 목적 관광, 체재 예정 기간 5일. 1 일본에서 쫓겨나거나 입국을 거부당한 적이 있나요? 없음. 2 유죄 판결을 받은 적이 있나요? 없음. 3 마약, 총, 칼, 화약을 가지고 있나요? 없음. 4 일본의 법을 지킬 생각이 있나요? 이것만 예. 1월 29일부터 나오는 새 질문이에요. QR을 만들었으면 종이 신고서는 안 써도 돼요.')
W('10. 세관 질문 여덟 가지','안 가져가면 모두 "없음"이에요',
  '<div class="q8">'+''.join(f'<div><i>{n}</i><b>{t}</b><span class="y">없음</span></div>' for n,t in enumerate(('마약, 총, 폭발물','고기, 과일, 채소, 동식물','금괴나 금으로 만든 것','면세 범위를 넘는 술, 담배, 선물','팔려고 가져온 물건','남이 부탁한 물건','100만 엔 넘는 돈, 1kg 넘는 귀금속','따로 부친 짐 (별송품)'),1))+'</div>'+say('<i>1</i>맨 아래 <b>이상의 내용은 사실과 다름이 없습니다</b>에 표시해요','<i>2</i><b>등록</b>을 눌러요'),
  f=('금 목걸이, 금반지','순금이면 두고 가는 게 편해요'),a='세관 질문 여덟 가지. 마약·총·폭발물, 고기·과일·채소·동식물, 금괴나 금으로 만든 것, 면세 범위를 넘는 물건, 팔려고 가져온 물건, 남이 부탁한 물건, 100만 엔 넘는 돈, 따로 부친 짐. 가져가지 않으면 모두 없음.')
W('11. QR 캡처하기','공항에서 여권과 같이 보여 줘요',
  ph(h3('일본 입국·귀국 준비')+bx('입국심사 및 세관신고','등록완료')+bt('QR코드 표시',1,0),'일본 입국·귀국 수속')+'<div class="dn">↓</div>'+ph(bt('동의하고 QR코드를 제시하기',1,0,1),'수속 안내')+say('QR이 나오면 <b>이름까지 보이게 캡처</b>해서 가족 방에 보내요'),
  f=('고쳤으면','내용을 고치면 QR을 다시 캡처해요'),a='QR코드 표시를 누르고, 동의하고 QR코드를 제시하기를 눌러요. 이름까지 보이게 캡처해서 가족 방에 보내요.')
W('12. 일본에 간 날 밤에','면세로 물건을 사려면 해요',
  ph(h3('입국 후 이용')+bx('면세 구입·환급 수속','',1))+'<div class="dn">↓</div>'+ph(h3('면세 구입 준비')+bx('여권의 얼굴 사진','등록완료')+bx('상륙허가증 정보','미등록',1),'면세 구입·환급 수속')+say('<b>상륙허가증 정보</b>를 누르고, 공항에서 여권에 붙여 준 <b>스티커의 QR</b>을 찍어요'),
  f=('안 해도','여권을 보여 주면 면세로 살 수 있어요'),a='1월 5일 밤에 면세 구입·환급 수속을 누르고, 상륙허가증 정보를 눌러 여권에 붙은 스티커의 QR을 찍어요.')
S('v','비짓 재팬 웹',TEAL,V)
# ── 유니버설 앱 ── 단추 이름은 유니버설 공식 한국어 안내(e정리권 → 입장권 등록하기 → 라이브러리에서 불러오기 → 입장권 등록 종료하기). 화면은 모양만 단순하게, 로고와 캐릭터 없이
def ap(x,t=''):return f'<div class="ph ap"><div class="hb">{t or "유니버설 앱"}</div><div class="pb">{x}</div></div>'
U=next(t for t in SETS if t['k']=='u')['v'];USRC='화면은 모양만 간단히 그렸어요'
U+= [dict(i='cell',t='앱 깔기',x='지도와 기다리는 시간을 보는 앱이에요',k='n',v=[
  ('앱 가게 열기','아이폰은 App Store, 갤럭시는 Play 스토어예요.'),('이름으로 찾기','"유니버설 스튜디오 재팬"이라고 써요.'),('공식 앱 받기','이름에 公式アプリ(공식 앱)라고 적힌 것을 골라요. 돈은 안 들어요.'),('열고 허용 누르기','위치를 허용하면 지도에 내 자리가 나와요.')],
  f=('꼭 안 해도 돼요','표는 아들 휴대폰에도 다 있어요')),
 dict(i='cell',t='입장권 넣기 1',x='아들이 보낸 표 그림을 먼저 저장해요',k='raw',src=USRC,v=ap('<div class="g4"><span>지도</span><span>대기 시간</span><span class="hit">e정리권</span><span>쇼 시간</span></div>','첫 화면')+'<div class="dn">↓</div>'+ap('<div class="ob hit">입장권 등록하기</div><div class="ob off">발권한 정리권/추첨권 일람</div>','e정리권')+say('<i>1</i>첫 화면에서 <b>e정리권</b>을 눌러요','<i>2</i><b>입장권 등록하기</b>를 눌러요'),a='유니버설 앱 첫 화면에서 e정리권을 누르고, 입장권 등록하기를 눌러요.'),
 dict(i='cell',t='입장권 넣기 2',x='표 그림을 고르면 끝이에요',k='raw',src=USRC,v=ap('<div class="ob off">QR 코드 인식</div><div class="ob hit">라이브러리에서 불러오기</div>','입장권 등록 방법')+'<div class="dn">↓</div>'+ap('<label>이름</label><div class="ip v">엄마 또는 아빠</div><div class="ob hit">입장권 등록 종료하기</div>','등록 완료')+say('<i>1</i><b>라이브러리에서 불러오기</b>를 누르고 표 그림을 골라요','<i>2</i>이름을 쓰고 <b>입장권 등록 종료하기</b>를 눌러요'),f=('안 되면','표 그림을 다른 휴대폰에 띄우고 "QR 코드 인식"으로 찍어요'),a='라이브러리에서 불러오기를 누르고 표 그림을 골라요. 이름을 쓰고 입장권 등록 종료하기를 눌러요.'),
 dict(i='ride',t='들어가기',x='1월 6일 아침 10시쯤이에요',k='n',v=[
  ('가방 검사','음식, 캔, 유리병은 못 가지고 들어가요. 물은 돼요.'),('입장권 QR 대기','한 사람에 하나씩, 화면을 밝게 해요.'),('한 번 나가면 못 들어와요','저녁까지 안에 있어요.'),('빨리 타는 표는 아들에게','놀이기구 앞에서 아들이 보여 줘요.'),('힘들면 바로 말하기','안 타는 동안 앉을 자리를 정해 뒀어요.')],
  f=('허리, 심장, 혈압','안 좋으면 흔들리는 것은 타지 말고 쉬어요'))]
CSS2='''.tp{display:flex;align-items:center;gap:8px;height:30px;padding:0 16px;background:#16202a;color:#fff}.tp i{width:21px;height:21px;border-radius:50%;background:#ffd23f;color:#16202a;font:800 14.5px/21px P;text-align:center}.tp b{font-size:16px;line-height:1;flex:1}.tp span{font-size:15px;font-weight:700;line-height:1}.c header{padding:13px 18px 12px}.e2{padding:1px 18px 6px;font-size:11.5px;line-height:1.2;color:#6b757f;text-align:right}.e3{height:7px}
header i svg{width:27px;height:27px;display:block;margin:9.5px auto}
.c2{padding-top:9px;padding-bottom:7px}.c2 .r{grid-template-columns:25px 1fr;align-items:start;gap:0 12px}.c2 .r>s{width:25px;height:25px;border:2.5px solid var(--k);border-radius:7px;margin-top:1px;text-decoration:none}.c2 b{font-size:19.5px;line-height:1.3}.c2 small{font-size:16px;line-height:1.3;margin-top:0}
.q2 .r{display:block;border-bottom:1.5px solid #e4e0d8;padding-bottom:4px}.q2 .r:last-child{border:0;padding:0}.q2 b{font-size:18px;line-height:1.25}.q2 em{display:block;font-style:normal;font-weight:700;font-size:17.5px;line-height:1.25;color:var(--k)}.q2 span{display:block;font-size:14.5px;line-height:1.3;color:#5b6672;font-family:"Noto Sans CJK JP",sans-serif}
.u2 .r{grid-template-columns:1fr;border-left:6px solid var(--k);padding-left:13px}.u2 time{font:800 27px/1.2 P;color:var(--k);letter-spacing:-.01em;white-space:nowrap}.u2 b{font-size:20px}.u2 small{font-size:16.5px;margin:0}
.raw{justify-content:space-evenly;padding:8px 16px 4px}
.ph{border:3px solid #54585c;border-radius:16px;overflow:hidden;background:#fff}.hb{display:flex;align-items:center;justify-content:center;background:#0017c1;color:#fff;font-weight:700;font-size:15px;line-height:30px;position:relative}.hb u{position:absolute;left:12px;text-decoration:none;font-size:17px}.hb u+u,.hb u:last-child{left:auto;right:12px;width:17px;height:17px;border-radius:50%;background:#fff;color:#0017c1;font-size:13px;line-height:17px;text-align:center}
.ph h4{font-size:16px;line-height:1.3;padding:7px 13px 6px;border-bottom:1px solid #e1e4e8}.pb{padding:9px 13px 12px;display:grid;gap:8px}.ph h3{border-left:4px solid #0017c1;padding-left:7px;font-size:14.5px;line-height:1.25;margin-top:2px}
.bx{border:1.4px solid #8a9198;border-radius:5px;padding:9px 11px;font-weight:700;font-size:16px;line-height:1.25;display:flex;justify-content:space-between;align-items:center;gap:8px;background:#fff}.bx em{font-style:normal;font-weight:500;font-size:13px;margin-left:6px}.bx i{font-style:normal;font-size:13.5px;white-space:nowrap}.sr{color:#d3302f}.sb{color:#0017c1}.off{opacity:.36}
.bt{justify-self:start;background:#0017c1;color:#fff;border-radius:22px;padding:8px 17px;font-weight:700;font-size:16px;line-height:1.25}.bt.w{justify-self:stretch;border-radius:5px;text-align:center}.ob{border:1.4px solid #8a9198;border-radius:5px;text-align:center;font-weight:700;font-size:16px;padding:8px;line-height:1.25}
.hit{position:relative;outline:4px solid #e4572e;outline-offset:3px;z-index:1;opacity:1}.hit::after{content:"여기";position:absolute;right:-9px;top:-15px;background:#e4572e;color:#fff;font:800 13.5px/1 P;padding:4px 8px;border-radius:12px}
.ln{display:flex;justify-content:flex-end;align-items:center;gap:8px;font-size:14px;padding-right:8px;margin-top:5px}.ln b{border:1.4px solid #8a9198;border-radius:4px;font-size:15px;padding:3px 10px;line-height:1.3}.ct{text-align:center;font-weight:700;font-size:16px;line-height:1.2}.ph label{font-size:13.5px;font-weight:600;line-height:1.2;margin-bottom:-4px}.ip{border:1.4px solid #8a9198;border-radius:5px;height:28px}.ip.v{height:auto;padding:5px 10px;font-weight:700;font-size:16px;line-height:1.25;color:#0f2f73}.ck2{font-size:15px;font-weight:600;line-height:1.3}
.two{display:grid;grid-template-columns:1fr 1fr;gap:8px}.sy{display:grid;gap:6px}.sy p{font-size:17px;line-height:1.38;text-wrap:pretty;position:relative}.sy b{display:inline;font-size:17px;color:var(--k)}.sy i,.qa i{display:inline-block;width:22px;height:22px;border-radius:50%;background:var(--k);color:#fff;font:800 13.5px/22px P;text-align:center;margin-right:6px;vertical-align:1px}
.qa{border:1.5px solid #cdd5d9;border-radius:12px;padding:9px 12px 10px}.qa b{font-size:17px;line-height:1.34}.qa small{font-size:15px;margin-top:5px}.op{display:grid;grid-template-columns:1fr 1fr;gap:9px;margin-top:7px}.op span{border:1.5px solid #a9b2b9;border-radius:7px;height:35px;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:16.5px;color:#7c8790}.op .y,.q8 .y{border:3px solid #0017c1;background:#e6ebff;color:#0017c1;font-weight:800}.op .y::before{content:"✓";margin-right:6px}
.fd{display:grid;gap:7px}.fd div{display:grid;grid-template-columns:96px 1fr;gap:0 10px;align-items:center;border-bottom:1px solid #e4e0d8;padding-bottom:6px}.fd small{font-size:15px;line-height:1.25;margin:0;grid-row:1/3}.fd b{font-size:18px;color:#0f2f73;letter-spacing:0;line-height:1.25}.fd em{grid-column:2;font-style:normal;font-size:14.5px;color:#5b6672;line-height:1.3}
.q8{display:grid;gap:7px}.q8 div{display:grid;grid-template-columns:22px 1fr 62px;gap:9px;align-items:center}.q8 i{width:22px;height:22px;border-radius:50%;background:var(--k);color:#fff;font:800 13.5px/22px P;text-align:center}.q8 b{font-size:17px;line-height:1.25}.q8 span{height:31px;border-radius:7px;display:flex;align-items:center;justify-content:center;font-size:15.5px;border-width:2.5px!important}
.q3{gap:9px}.q3 b{font-size:16.5px}.nw{border:3px solid #e4572e;border-radius:15px;padding:8px 9px 9px}.nw>em{display:block;font-style:normal;font-weight:800;font-size:16.5px;line-height:1.3;color:#d0431b;margin:0 4px 6px}.nw .qa{border:0;padding:0 4px}.nw .op .y{border-color:#e4572e;background:#fff0ea;color:#c23a13}
.dn{text-align:center;font-size:20px;line-height:1;color:#e4572e;font-weight:800}.ap .hb{background:#3b4650}.g4{display:grid;grid-template-columns:1fr 1fr;gap:11px 12px;padding-top:4px}.g4 span{border:1.4px solid #8a9198;border-radius:9px;text-align:center;font-weight:700;font-size:16px;padding:10px 4px;line-height:1.2}
.h2{justify-content:flex-start;gap:15px;padding-top:20px}.h2 .j{border:3px solid var(--k);border-radius:18px;padding:20px 16px;text-align:center;font-family:"Noto Sans CJK JP",sans-serif;display:grid;gap:13px}.h2 .j p{font-size:22px;font-weight:700;line-height:1.35;color:var(--k)}.h2 .j b{font-size:30px;letter-spacing:0}.h2 .j strong{font-size:29px;line-height:1.35;font-weight:700}.h2 .j span{font-size:18px;color:#3d4854}.h2>small{font-size:17.5px;line-height:1.45}'''
def body(s):
  k,v=s['k'],s['v'];sm=lambda t:f'<small>{E(t)}</small>' if t else ''
  if k=='c':return ''.join(f'<div class="r"><s></s><div><b>{E(a)}</b>{sm(b)}</div></div>' for a,b in v)
  if k=='q':return ''.join(f'<div class="r"><b>{E(a)}</b><em>{E(b)}</em><span>{E(c)}</span></div>' for a,b,c in v)
  if k=='u':return ''.join(f'<div class="r"><time>{E(a)}</time><div><b>{E(b)}</b>{sm(c)}</div></div>' for a,b,c in v)
  if k=='h':return f'<div class="j"><p>{v["a"]}</p><b>{E(v["b"])}</b><strong>{v["c"]}</strong><span>{v["d"]}</span></div><small>{E(v["e"])}</small>'
  if k=='raw':return v
  return C.body(s)
CL={'c':'c2','q':'q2','u':'u2','h':'h2'}
def page(i,s,st):
  n=len(st['v']);f=s.get('f');return f'<div class="c" id="{st["k"]}{i}" style="--k:{s.get("c") or st["c"]}"><div class="tp"><i>{st["no"]}</i><b>{E(st["n"])}</b><span>{n}장 중 {i}</span></div><header><i>{"<svg viewBox=%s>%s</svg>"%(chr(34)+"0 0 24 24"+chr(34),ICON[s["i"]]) if s.get("i") and st["k"]!="v" else i}</i><h1>{E(re.sub(r"^\d+\. ","",s["t"]))}</h1><p>{E(s["x"])}</p></header><main class="{CL.get(s["k"],s["k"])}">{body(s)}</main>'+(f'<footer><b>{E(f[0])}</b>{E(f[1])}</footer>' if f else '')+(f'<div class="e2">{E(s["src"])}</div>' if s.get('src') else '<div class="e3"></div>')+'</div>'
def alt(s):
  if s.get('a'):return s['a']
  k=s['k'];o=[s['t'],s['x']]
  if k=='c':o+=[a+(f' ({b})' if b else '') for a,b in s['v']]
  elif k in'qu':o+=[', '.join(r) for r in s['v']]
  elif k=='h':o+=[s['v']['a'],s['v']['b'],re.sub('<br>',' ',s['v']['c']),s['v']['d'],s['v']['e']]
  else:return C.alt(s)
  if s.get('f'):o.append(': '.join(s['f']))
  return '\n'.join(o)
async def main(only):
  from playwright.async_api import async_playwright
  T=[t for t in SETS if not only or t['k'] in only];h='/home/claude/v42/_card2.html'
  open(h,'w',encoding='utf-8').write(f'<!doctype html><meta charset="utf-8"><style>{C.CSS}{CSS2}</style>'+''.join(page(i+1,s,t) for t in T for i,s in enumerate(t['v'])))
  M={m['k']:m for m in (json.load(open(META,encoding='utf-8')) if os.path.exists(META) else [])};bad=0;os.makedirs(OUT,exist_ok=True)
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-gpu','--allow-file-access-from-files']);pg=await b.new_page(viewport={'width':360,'height':640},device_scale_factor=3)
    await pg.goto('file://'+h);await pg.evaluate('document.fonts.ready');await asyncio.sleep(.5)
    for t in T:
      L=[];d=SEND+f'{t["no"]} {t["n"]}';os.makedirs(d,exist_ok=True);keep=set()
      for i,s in enumerate(t['v']):
        e=pg.locator(f'#{t["k"]}{i+1}');q=await e.evaluate("e=>{const m=e.querySelector('main'),h=e.querySelector('h1'),R=[...m.querySelectorAll('*')].map(x=>x.getBoundingClientRect()),b=m.getBoundingClientRect(),k=[...m.children],g=k.slice(1).map((x,j)=>x.getBoundingClientRect().top-k[j].getBoundingClientRect().bottom);return[Math.round(m.scrollHeight-m.clientHeight),Math.round(Math.max(...R.map(r=>r.right))-b.right),Math.round(Math.min(...g,99)),Math.round(h.getBoundingClientRect().height)]}")
        x=await e.screenshot(type='png');f=f'{t["k"]}{i+1}_{hashlib.md5(x).hexdigest()[:6]}.png';open(OUT+f,'wb').write(x)
        fn=f'{t["no"]} {t["n"]} '+(f'{i+1:02d} ' if len(t['v'])>9 else f'{i+1} ')+re.sub(r'\s+',' ',''.join(c if c.isalnum() else ' ' for c in re.sub(r'^\d+\. ','',s['t']))).strip()+'.png';open(f'{d}/{fn}','wb').write(x);keep.add(fn);L.append(dict(f=f,t=s['t'],a=alt(s)))
        w='  <<<' if q[0]>0 or q[1]>0 or q[2]<3 or q[3]>36 else '';bad+=bool(w);print(t['k'],i+1,s['t'],len(x)//1024,'KB 넘침',q[0],'오른쪽',q[1],'사이',q[2],'제목',q[3],w)
      for o in os.listdir(d):
        if o not in keep:os.remove(f'{d}/{o}')
      for o in glob.glob(OUT+t['k']+'[0-9]*_*.png'):
        if os.path.basename(o) not in {x['f'] for x in L}:os.remove(o)
      M[t['k']]=dict(k=t['k'],n=f'{t["no"]}. {t["n"]}',v=L)
    await b.close()
  json.dump([M[t['k']] for t in SETS if t['k'] in M],open(META,'w'),ensure_ascii=False,indent=0);print('고칠 것',bad)
if __name__=='__main__':asyncio.run(main(sys.argv[1:]))
