import re,json
F='/home/claude/osaka-trip/plan/index.html'
s=open(F).read();n0=len(s)
def grab(i):
  o=s[i];c={'[':']','{':'}'}[o];d=0;q=None;j=i
  while j<len(s):
    ch=s[j]
    if q:
      if ch=='\\':j+=1
      elif ch==q:q=None
    elif ch in '"\'`':q=ch
    elif ch in '[{':d+=1
    elif ch in ']}':
      d-=1
      if d==0:return j+1
    j+=1
def rep(a,b,cnt=1):
  global s
  assert s.count(a)>=1,(a[:90],s.count(a))
  if cnt==1:assert s.count(a)==1,(a[:90],s.count(a))
  s=s.replace(a,b)
G=json.load(open('/home/claude/osaka-trip/plan/data/guide.json'));PL=json.load(open('/home/claude/osaka-trip/plan/data/plans.json'))['plans'];DEC=json.load(open('dec43.json'))
J=lambda o:json.dumps(o,ensure_ascii=False)
# ---- 1. 자료
i=s.index('TRIP_DATA.check2=')+len('TRIP_DATA.check2=');s=s[:i]+J([{k:t[k] for k in('id','c','t','d','due')} for t in G['todo']])+s[grab(i):]
i=s.index('TRIP_DATA.seed=')+len('TRIP_DATA.seed=');s=s[:i]+J(PL)+s[grab(i):]
i=s.index('TRIP_DATA.decide=[{"id": "d5ebisu"')+len('TRIP_DATA.decide=');e=grab(i);D=json.loads(s[i:e]);D=DEC+[d for d in D if d['id'] not in('d1din','d3din','d4din','d3lun')]
s=s[:i]+J(D)+s[e:]
# 안내 카드(식당·택시·USJ·예약)
def card(k,ti,items):
  global s
  a=s.index('{"k": "%s", "ti": "'%k);b=grab(a);s=s[:a]+J({"k":k,"ti":ti,"items":items})+s[b:]
card('eat','식당 — 지나가는 동네마다 평점순으로 다시 골랐어요 (타베로그 2026년 12월)',[
["고른 방법","식당 예약은 하나도 안 해요. 줄이 없거나 자리가 많아서 금방 앉는 집, 걷는 길에서 가장 가까운 집, 타베로그 3.4가 넘는 집, 전석 금연인 집만 남겼어요. 신사이바시 1,206곳, 난바 1,707곳, 숙소 근처 338곳, 청수사 앞 133곳을 평점순으로 보고 골랐어요."],
["1/5 저녁","먹고 들어가요. 나카고 별저 3.47 (초밥 · 회, 1인 6,000~8,000엔, 34석에 4명 방 있음, 주문 21:30까지). 버스 정류장에서 2분이라 짐을 든 채 들어가요. 꽉 찼거나 쉬면 1분 옆 닭꼬치집 이마이야 3.47 (22:00까지)."],
["1/6 점심","11시 20분에 길거리 간식으로 가볍게 먹고, 15시 20분에 해리포터 식당 쓰리 브룸스틱스 3.49에서 제대로 먹어요. 12시 줄을 피해요. 1일권은 나갔다가 다시 못 들어와요."],
["1/6 저녁","사서 숙소에서 먹어요. 역으로 가는 길에 551 호라이 돼지고기 만두 4개(1,000엔), 숙소 옆 로손에서 도시락. 앉아서 먹고 싶으면 역 앞 바바 검프 3.49."],
["1/7 점심","후키누키 3.47 (장어덮밥, 점심 2,600엔부터, 50석, 전석 금연). 쇼핑하는 다이마루 본관 10층이에요. 돈까스로 바꾸려면 뉴베이브 3.60 (농림회관에서 3분, 19석). 줄이 길면 메이지켄 3.49."],
["1/7 간식","도톤보리에서 넷이 한 가지씩 사서 나눠 먹어요. 게 숯불구이 1,000엔, 혼케 오타코 타코야키 3.49, 타코센 300엔, 다루마 꼬치튀김, 치즈 10엔빵 500엔, 에그타르트 320엔, 하리주 소고기 커틀릿. 쇼핑 중에는 파르코 지하 2층 다파이당 105 구운 소룡포 3.45 (6개 720엔쯤)와 빅스텝 옆 아이스독 600엔."],
["1/6 길거리","등껍질 빵(볶음면 · 치즈) 1,100엔, 칠면조 다리 1,400엔, 미니언 쿠키 샌드 700엔, 따뜻한 버터비어 900엔, 칠면조 찐빵 850엔. 역 앞 551 만두 2개 500엔."],
["1/7 저녁","아바라야 3.58 (회 · 초밥 · 튀김 · 도미 조림, 1인 4,000~6,000엔, 40석에 방 있음). 예약 없이 가요. 꽉 찼으면 2분 옆 스시 히데조 3.63 (22석), 둘 다 안 되면 다카시마야 7~9층 식당가."],
["1/8 점심","교토 비스트로 3.44 (스테이크 · 햄버거 · 연어구이, 3,000~4,400엔, 120석). 니넨자카 끝 파크 하얏트 1층이에요. 아코야차야 3.46에 줄이 없으면 거기도 좋아요."],
["1/8 간식","가기젠 고다이지점 3.54 (칡국수 · 단팥죽, 26석). 늘 줄 서는 본점보다 한산해요. 가사기야 3.62와 사료 쓰지리 3.54는 줄이 없을 때만 들어가요."],
["1/8 길거리","청수사 앞 유바 치즈 꼬치 500엔, 산넨자카 유바 크림 고로케 250엔쯤, 야쓰하시 슈크림 380엔쯤, 니넨자카 당고. 저녁에는 교토 에비스 신사 축제 노점이 100곳쯤 서요. 기온시조역 옆 시즈야 햄 빵 250~300엔."],
["1/8 저녁","야키니쿠 미쓰루 총본점 3.40 (12가지 코스 4,400엔, 193석, 전석 금연, 새벽 1시까지). 예약 없이 가요. 꽉 찼으면 걸어서 7분인 아바라야 3.58."],
["1/9 아침","출국 심사 뒤 와쇼쿠 푸드코트(06:30부터, 전석 금연). 라멘 · 닭고기 덮밥 · 튀김 덮밥 · 생선 정식 네 집이라 각자 골라요. 6월에 새로 열었어요."]])
i=s.index('{"k": "taxi"');s=s[:i]+'{"k": "store", "ti": "", "items": []}, '+s[i:]
_st=json.load(open('st44.json'));_zn={z[0]:z[1] for z in _st['z']}
card('store','가게 · 편의점 · 화장실 — 권역별로 들를 곳',[["보는 법","2D 지도 → 장소 → 가게에 11종류 %d곳이 있어요. 살 것, 할 수 있는 것, 걷는 시간까지 나와요."%len(_st['p'])]]+[[k['n'],(' / '.join(f"{q['n']}({q['w']})" for q in _st['p'] if q['c']==k['k'] and q.get('v')) or k['h'])+(' ※ '+k['no'][0][1] if k.get('no') and k['k']=='dk' else '')] for k in _st['k'] if k['k'] not in('wc','lk')])
card('taxi','택시 vs 전철 — 구간별 결론',[["읽는 법","4명 기준. 실제 도로 길이에 공식 요금(오사카 첫 1.2km 600엔, 231m마다 100엔)을 넣은 계산이라 막히면 200~500엔 더 나와요."]]+[[('🚕 ' if t[3]=='택시' else '🚃 ')+t[0],f"택시 {t[1]} / {t[2]}. → {t[3]}. {t[5]}".strip()] for t in G['tx']])
card('usj','USJ 1/6(수) 한눈에',[
["순서","10:00 입장 → 세일러문 4-D → 빌런콘 → 플라잉 → 11:50 공룡 만나기 → 12:30 워터월드 → 가벼운 점심 → 13:45 닌텐도 → 15:17 해리포터 → 15:45 마법 생물 → 늦은 점심 → 16:35 개구리 합창 → 17:30 야간 쇼 → 할리우드 드림(아들들) · 몬스터 쇼(부모님) → 호그와트 빛 쇼 → 19:30 퇴장."],
["왜 이 순서","문이 열리면 거의 모두 닌텐도로 달려가요. 그래서 오전에는 할리우드가 한산해요. 닌텐도는 패스 시간(13:50)에 들어가요."],
["줄 시간 (2026-01-06 기록)","동키콩 150~160분, 마리오 카트 105~125분, 백드롭 70~85분, 할리우드 드림 55~70분, 플라잉 50~60분, 쥬라기 40~55분. 해리포터는 오전 15~40분, 오후 두 배."],
["혼자 타기 줄","할리우드 드림 약 25분, 플라잉 약 40분, 쥬라기 약 20분. 백드롭은 없어요."],
["이미 산 패스","닌도 13:50~14:50(마리오 카트 → 동키콩) + 해리포터 + 플라잉/쥬라기 택1 + 코난 4-D. 시각이 정해진 것은 닌텐도 세 가지뿐이에요.".replace('닌도','닌텐도')],
["4-D","세일러문(정문 안)과 코난(뉴욕 구역)이 둘 다 해요. 패스에 든 것은 코난이고, 세일러문은 보통 줄로 봐요."],
["못 보는 것","노리밋 퍼레이드 14:00은 닌텐도 패스와 겹쳐요."],
["비 오면","워터월드와 라이트 업은 취소될 수 있어요. 실내인 몬스터 쇼와 기념품을 먼저 해요."],
["면세","굿즈 영수증을 모아 정문 옆 스튜디오 기프트 웨스트에서. 입장권·패스·음식은 안 돼요."]])
card('book','예약·구매 할 일 (마감 순서)',[
["식당","예약이 하나도 없어요. 그날 그냥 가요."],["12/26까지","라피트 07:32 α7호 4석. 시간과 자리까지 정하기."],
["12/31까지","여행자보험, Visit Japan Web 4명, eSIM, 트래블카드. USJ 1/6 쇼 시간표 확인."],["안 해도 됨","주유패스 · 간코 · 야마야 · 유키야 · 치보 예약 · 리무진(선착순)."]])
rep("쇼핑 면세 1/6: 다이마루","쇼핑 면세 1/6: 다이마루",0) if "쇼핑 면세 1/6: 다이마루" in s else None
rep('돌계단과 옛 목조 가게. 유키야(점심)·구모노차가 이 길에 있어요.','돌계단과 옛 목조 가게. 끝에서 니넨자카로 이어져요. 점심은 니넨자카 끝 교토 비스트로예요.')
rep('1/5 저녁은 예약되는 치보로 정했어요. 부모님과는 밤 9시 전에 도톤보리를 빠져나오세요.','도톤보리는 1/7 저녁에 가요. 부모님과는 밤 9시 전에 빠져나오세요.')
rep('주유패스 날(1/7) 저녁에 타면 무료. 인기 시간대는 승선권이 빨리 마감돼요.','안 타기로 했어요(어른 약 2,000엔, 20분).')
i=s.index('["1/5 저녁 식당"');s=s[:i]+J(["1/5 저녁 식당","예약하지 않아요. 어느 버스를 타도 정류장에서 2분인 나카고 별저로 가요. 21시 30분까지 주문받아요."])+s[grab(i):]
import shop as SHP
_dn=['1/5 화','1/6 수','1/7 목','1/8 금','1/9 토'];_tn={t[0]:t[1] for t in SHP.TY4}
_wh=[[_dn[h['d']]+(' · 들르면' if not h['g'] else ''),h['n'],' / '.join(f"[{_tn[r[5]]}] {r[1]}"+(f"({r[4]})" if r[4] else '') for r in ([x for x in h['b'] if x[3]] or h['b'][:2]))+(f" · 그 밖에 {len(h['b'])-len([x for x in h['b'] if x[3]])}곳" if any(x[3] for x in h['b']) and len(h['b'])>len([x for x in h['b'] if x[3]]) else '')] for h in SHP.H if h['b']]
i=s.index('"where": [[')+len('"where": ');s=s[:i]+J(_wh)+s[grab(i):]
# 번호: 2D 지도와 똑같이(이동·숙소는 번호 없음, 들르는 순서대로)
rep("function stopNumbers(d){let n=0;const map=new Map();for(const s of d.steps){s._no=0;if(!s.at||!S[s.at]||s.at===HOTELK||isSta(s.at))continue;if(!map.has(s.at))map.set(s.at,++n);s._no=map.get(s.at)}return map}","function stepY(s){const q=((window.__GD||{}).g||{})[s.gid]||{};return q.y||(/점심|저녁|간식|단팥죽|카페|아침 먹/.test(s.ti)?'eat':/→|출발|체크/.test(s.ti)||/train|bus|metro|plane/.test(s.m)?'go':/쇼핑|기념품|파르코|돈키|상점|센터/.test(s.ti)?'shop':'see')}\nfunction stopNumbers(d){let n=0;const map=new Map();for(const s of d.steps){s._no=0;const y=stepY(s);if(!s.at||!S[s.at]||y==='go'||y==='bed')continue;s._no=++n;map.set(s.at,map.has(s.at)?map.get(s.at)+'·'+n:String(n))}return map}")
rep("if(isSta(s.at))mkLabel('sta',`<i></i><span>${esc(SNAME[s.at])}</span>`,anc(x,z),{stop:1,k:s.at,pri:3,si:i});","if(isSta(s.at)||!map.has(s.at))mkLabel('sta',`<i></i><span>${esc(SNAME[s.at])}</span>`,anc(x,z),{stop:1,k:s.at,pri:3,si:i});")
rep("else{const no=map.get(s.at);mkLabel('stop',`<i style=\"background:${d.c}\" data-si=\"${i}\">${no}</i>","else{const nt=map.get(s.at),no=parseInt(nt);mkLabel('stop',`<i style=\"background:${d.c}${nt.length>2?';width:auto;padding:0 6px;border-radius:12px':''}\" data-si=\"${i}\">${nt}</i>")
rep('결론: 안 사요. 1/7에 천수각 1,200엔 + 황금배 1,800엔 = 3,000엔이라 3,500엔 패스보다 싸요.','결론: 안 사요. 1/7에 천수각 1,200엔만 내니까 3,500엔 패스보다 싸요.')
rep('도톤보리 유람선(2,000엔)까지 탈 때만 이득이에요.','황금배와 유람선은 안 타기로 했어요.')
rep('안 사요. 1/7 천수각과 황금배를 따로 내는 게 500엔 싸요.','안 사요. 1/7에 입장료를 내는 곳이 천수각(1,200엔) 하나뿐이에요.')
rep('1/7 앉아서 먹는 점심 대신 넣었어요. 배를 하나만 탄다면 이쪽','안 타기로 했어요. 배를 하나만 탄다면 이쪽')
# 일본어 이름(택시·길 묻기)
JA={"NAKAGO":{"n":"寿司 なかご 別邸","a":"大阪市中央区心斎橋筋1-3-2"},"SHIGURE":{"n":"京料理 志ぐれ","a":"京都市東山区祇園町北側 円山公園北林"},"KATSU":{"n":"名代とんかつ かつくら 四条寺町店","a":"京都市中京区寺町通四条角東大文字町312"},"UOSHIN":{"n":"元祖ぶっち切り寿司 魚心 南店","a":"大阪市中央区千日前1-7-9"},"DAI10":{"n":"赤坂ふきぬき 大丸心斎橋店","a":"大阪市中央区心斎橋筋1-7-1 大丸心斎橋店 本館10階"},"NEWB":{"n":"ニューベイブ 心斎橋店","a":"大阪市中央区南船場3-7-23 2階"},"SEV_N":{"n":"セブン-イレブン"},"FAM_N":{"n":"ファミリーマート"},"MEIJI":{"n":"明治軒","a":"大阪市中央区心斎橋筋1-5-32"},"ABARA":{"n":"あばらや","a":"大阪市中央区難波千日前2-14"},"KBIS":{"n":"KYOTO BISTRO（パーク ハイアット 京都 1階）","a":"京都市東山区高台寺桝屋町360"},"KAGI":{"n":"鍵善良房 高台寺店","a":"京都市東山区下河原町471"},"MITSURU":{"n":"黒毛和牛一頭買い焼肉 道頓堀みつる 総本店"},"TSUJIRI":{"n":"茶寮都路里 祇園本店","a":"京都市東山区祇園町南側573-3"},"ISHI":{"n":"豊臣石垣館"},"MIRAIZA":{"n":"ミライザ大阪城"},"NORIN":{"n":"大阪農林会館","a":"大阪市中央区南船場3-2-6"},"CDG":{"n":"コム デ ギャルソン 大阪","a":"大阪市中央区南船場4-4-21"},"ARCN":{"n":"心斎橋筋商店街（オニツカタイガー前）"},"FOOT":{"n":"心斎橋BIGSTEP 3階 KISHISPO","a":"大阪市中央区西心斎橋1-6-14"},"USAMI":{"n":"うさみ亭マツバヤ","a":"大阪市中央区南船場3-8-1"},"KOSHI":{"n":"とんかつ 康四郎","a":"大阪市中央区南船場2-10-24"},"DARUMA":{"n":"元祖串かつ だるま 道頓堀店","a":"大阪市中央区道頓堀1-6-8"},"LAW":{"n":"ローソン 北開二丁目店"},"U_PSG":{"n":"パークサイド・グリル"},"H551":{"n":"551蓬莱 ユニバーサルシティ店"},"FUKU":{"n":"福太郎 本店","a":"大阪市中央区千日前2-3-17"},"IMAIYA":{"n":"今井屋本店 心斎橋","a":"大阪市中央区東心斎橋1-17-26"},"NAGA_TX":{"n":"長堀通 心斎橋駅前"},"LODGE":{"n":"洋食Katsui 御堂筋ロッヂ","a":"大阪市中央区南船場4-3-11 地下1階"},"PARCO":{"n":"心斎橋PARCO"},"DAI_B2":{"n":"大丸 心斎橋店 本館"},"LV":{"n":"ルイ・ヴィトン メゾン 大阪御堂筋","a":"大阪市中央区心斎橋筋2-8-16"},"BIGSTEP":{"n":"心斎橋ビッグステップ"},"SANKAKU":{"n":"アメリカ村 三角公園（御津公園）"},"ORANGE":{"n":"南堀江 オレンジストリート（立花通）"},"ARCADE":{"n":"ユニクロ 心斎橋店"},"CRUISE":{"n":"とんぼりリバークルーズ（太左衛門橋 船着場）"},"MEGA_D":{"n":"MEGAドン・キホーテ 道頓堀御堂筋店"},"NISHIYA":{"n":"うどんちり にし家本店","a":"大阪市中央区東心斎橋1-18-18"},"HIDEZO":{"n":"鮨 ひでぞう","a":"大阪市中央区難波千日前8-3"},"SANGOKU":{"n":"三国亭","a":"大阪市中央区島之内2-17-6"},"MEGA_N":{"n":"MEGAドン・キホーテ なんば千日前店","a":"大阪市中央区難波千日前12-7"},"KYOBG":{"n":"大阪城 京橋口"},"KASAGI":{"n":"かさぎ屋（二寧坂）"},"FUKU":{"n":"福太郎 本店","a":"大阪市中央区千日前2-3-17"},"TAKOPA":{"n":"大阪たこ焼きミュージアム TAKOPA（ユニバーサル・シティウォーク4階）"},"AJINOYA":{"n":"味乃家 本店（道頓堀）"},"HIZONO":{"n":"とんかつ豚しゃぶ 樋ぞの","a":"大阪市西区新町1-22-19"},"U_4D":{"n":"シネマ 4-D シアター"},"U_FLY":{"n":"ザ・フライング・ダイナソー"},"U_GATE":{"n":"ユニバーサル・スタジオ・ジャパン 正門"}}
rep("TRIP_DATA.phr=[","Object.assign(TRIP_DATA.ja,"+J(JA)+");\nTRIP_DATA.phr=[")
# ---- 2. 안내 자료 읽기 + 이름표
rep("function jaKo(n){if(!n||!HAS_JA.test(n))return n||'';","function jaKo(n){if(!n||!HAS_JA.test(n))return n||'';const nk=window.__NMK&&__NMK[n];if(nk)return nk;")
rep("const CRIP=fetch('data/cr_index.json').then(r=>r.ok?r.json():null).catch(()=>null);","const CRIP=fetch('data/cr_index.json').then(r=>r.ok?r.json():null).catch(()=>null);\n/* v42: 가게 이름 바른 한글 읽기 · 단계별 안내 · 길 안내 문장 */\nwindow.__GD={g:{},tr:{},in:[]};window.__TU={};const NMKP=fetch('data/nmko.json').then(r=>r.ok?r.json():{}).catch(()=>({})),GDP=Promise.all([fetch('data/guide.json').then(r=>r.ok?r.json():null).catch(()=>null),fetch('data/turns.json').then(r=>r.ok?r.json():null).catch(()=>null)]);")
rep("const CRI=await CRIP;","window.__NMK=await Promise.race([NMKP,new Promise(r=>setTimeout(()=>r({}),6000))]);NMKP.then(j=>{window.__NMK=j});const CRI=await CRIP;")
# ---- 3. 일정 화면: 보기(짧게) / 고치기(전처럼)
VIEW=r'''/* ===== v42 일정 보기: 한 줄 요약만 보이고, 누르면 할 일·시킬 것·살 것이 펼쳐져요. 고치기는 버튼을 눌렀을 때만 ===== */
let EDM=false,VOP=-1,VDAY='';
const VTC={eat:'#c4501b',shop:'#7a3fb0',ride:'#b3247a',see:'#1f7a4d',go:'#5b6673',bed:'#5b6673'};
const gOf=s=>(window.__GD.g||{})[s.gid]||{};
const vTy=stepY;
const mtr=v=>v>=1000?(v/1000).toFixed(1)+'km':Math.round(v/10)*10+'m';
const vLegs=s=>(s.legs||[]).filter(id=>RT.legs[id]&&RT.legs[id].len>=25).map(id=>{const L=RT.legs[id],m=Math.max(1,Math.round(legMin(L)));const lim=/^bus_/.test(id);return L.m==='walk'?`<span style="--c:#1d5fd1">🚶 ${m}분 · ${mtr(L.len)}</span>`:L.m==='bus'?`<span style="--c:#c94f12">${lim?'🚌 버스':'🚕 택시'} ${m}분</span>`:L.m==='plane'?'':`<span style="--c:light-dark(#23456b,#9fc3ee)">🚃 전철 ${m}분</span>`}).join('');
const bigBtn=(ja,ko,t)=>`<button type="button" data-bigja="${esc(ja)}" data-bigko="${esc(ko||'')}">${t}</button>`;
function vDetail(s,i,d){const q=gOf(s),o=[];const T2=(window.__GD.tr||{})[s.gid]||(TD.transit||{})[d.id+'|'+s.ti]||[];
 if(q.do)o.push(`<ol class="vdo">${q.do.map(t=>`<li>${esc(t)}</li>`).join('')}</ol>`);else if(s.d)o.push(`<p class="vp">${esc(s.d)}</p>`);
 {const IL=[].concat(q.in||[]).map(k=>(window.__GD.in||[]).find(z=>z.k===k)).filter(Boolean),f=IL.find(x=>x.fl)||IL[0];for(const x of IL)o.push(`<details class="vin" ${x===f&&x.v.length<11?'open':''}><summary>${esc(x.n)} <small>${x.v.filter(v=>v.r&&v.t!=='go').length}곳은 꼭, 나머지는 지나가요</small></summary><ul>${x.v.map((v,j)=>`<li class="${v.r?'':'ps'}"><i>${j+1}</i><div><b>${esc(v.n)}</b><em>${v.r?(v.t==='see'?'꼭 봐요':v.t==='go'?'':'들어가요'):'지나가요'}</em>${v.tn?`<p class="tn">${v.tn.split('|').map(t=>t.endsWith('*')?`<b>${esc(t.slice(0,-1))}</b>`:esc(t)).join(' · ')}</p>`:''}<p>${esc(v.d)}</p></div></li>`).join('')}</ul></details>`)}
 for(const t of T2)o.push(`<div class="vtr" style="--c:${t.c||'#555'}"><b>${esc(t.f)} → ${esc(t.t)}</b><span>${esc(t.dir||'')} · ${esc(t.min||'')}${t.fare?' · '+esc(t.fare):''}</span>${t.exit?`<span>내려서: ${esc(t.exit)}</span>`:''}${t.tip?`<span>${esc(t.tip)}</span>`:''}</div>`);
 if(q.eat)o.push(`<h4>시킬 것 <small>누르면 일본어로 크게</small></h4><div class="vtb">${q.eat.map(e=>bigBtn(e[1],e[0],`<b>${esc(e[0])}</b><i lang="ja">${esc(e[1])}</i><u>${esc(e[2])}</u>`)).join('')}</div>`);
 if(q.buy)o.push(`<h4>살 것</h4><div class="vtb">${q.buy.map(e=>`<div><b>${esc(e[0])}</b><i>${esc(e[2]||'')}</i><u>${esc(e[1])}</u></div>`).join('')}</div>`);
 const ln=[['주의',q.warn],['기다림',q.wait],['안 되면',q.alt],['비 오면',q.rain],['후기',q.rev]].filter(l=>l[1]);if(ln.length)o.push(`<dl class="vln">${ln.map(l=>`<dt>${l[0]}</dt><dd>${esc(l[1])}</dd>`).join('')}</dl>`);
 const tg=[...(s.tags||[]),s.meal].filter(Boolean);if(tg.length)o.push(`<p class="vtg">${tg.map(esc).join(' · ')}</p>`);
 const lg=(s.legs||[]).filter(id=>RT.legs[id]);const b=[];if(lg.length&&s.m!=='plane')b.push(`<button type="button" class="p" data-fpstep="${i}">🚶 1인칭으로 걷기</button>`);
 b.push(`<a href="map2d.html#${d.id.replace('d','day')}-${i}">🗺 2D 길 안내</a>`);for(const k of [].concat(q.in||[])){const x=(window.__GD.in||[]).find(z=>z.k===k);if(x)b.push(`<a href="map2d.html#${k}">🔎 ${esc(x.n)}</a>`)}if(q.tel)b.push(`<a href="tel:+81${q.tel.replace(/^0/,'').replace(/-/g,'')}">📞 ${esc(q.tel)}</a>`);
 if(lg.length){const a=toLL(...RT.legs[lg[0]].p[0]),bL=RT.legs[lg[lg.length-1]].p,z=toLL(...bL[bL.length-1]);b.push(`<a href="${esc(dir(a,z,s.m))}" target="_blank" rel="noopener">구글 길찾기</a>`)}
 if(s.at&&S[s.at]&&s.m!=='plane')b.push(`<button type="button" data-rad="${i}">주변 가게</button>`);for(const y of q.say||[])b.push(bigBtn(y[1],y[0]+' · '+y[2],'💬 '+esc(y[0])));
 o.push(`<div class="vbt">${b.join('')}</div>`);o.push(`<details class="dt vmore" data-vmore="${i}"><summary>가게 후보 · 지나가는 건물 더 보기</summary><div class="vmb"></div></details>`);return o.join('')}
function renderView(d){if(VDAY!==d.id){VDAY=d.id;VOP=-1}stopNumbers(d);const st=dayStats(d.steps),z=[...d.steps].reverse().find(s=>s.arr!=null),a=d.steps[0];
 const pend=(TD.decide||[]).filter(D=>D.day===d.id).map(D=>{const k=((window.__xstate?JSON.parse(__xstate()).dec:{})[curPlan]||{})[D.id];const o=D.opts.find(q=>q.k===k)||D.opts.find(q=>q.rec);return`<button type="button" class="vdc" data-gotab="dec"><span>${esc(D.q)}</span><b>${esc(o?o.nm:'아직 안 정함')}</b><em>바꾸기</em></button>`}).join('');
 panel.innerHTML=`<h2 class="vh" style="color:${d.c}">${esc(d.t)}</h2><p class="vn">${esc(dName(d))}</p><p class="vs">${fmt(a.st).slice(0,5)} ~ ${z?fmt(z.arr).slice(0,5):''} · 걷기 ${(st.walk/1000).toFixed(1)}km · 교통·입장 ${yenTxt(st.yen)} · 식비 ${yenTxt(Math.round(st.meal/100)*100)} <small>(1인)</small></p>
 <div class="vbt vtop"><a class="p" href="map2d.html#${d.id.replace('d','day')}">🗺 2D 길 안내</a><button type="button" data-edm="1">✏️ 일정 고치기</button><button type="button" data-share="${d.id}">📋 단톡용 글</button></div>${pend}
 ${panelMsg?`<div class="pmsg" role="status">${esc(panelMsg)}${undo&&undo.id===d.id&&undo.plan===curPlan?' <button class="undo" data-undo="1">되돌리기</button>':''}</div>`:''}
 <ul class="tl vw">${d.steps.map((s,i)=>{const y=vTy(s),go=y==='go'||y==='bed',L=s.m==='plane'?'':vLegs(s),op=VOP===i;const t=go&&(s.legs||[]).length?s.st:s.arr;const W=(s.warn||[]).map(w=>`<span class="${w[0]}">${esc(w[1])}</span>`).join('');
  return`<li data-i="${i}" class="${go?'go':'sp'}${op?' op':''}" ${op?'aria-expanded="true"':''}>${L&&!go?`<div class="vlg">${L}</div>`:''}<time>${fmt(t??s.st).slice(0,5)}</time><div><b>${s._no?`<i class="no" style="background:${VTC[y]}">${s._no}</i>`:''}${esc(s.ti)}${!go&&s.dw>=5&&s.dw<180?`<em>${Math.round(s.dw)}분</em>`:''}</b><small>${esc(s.d||'')}</small>${L&&go?`<div class="vlg in">${L}</div>`:''}${W?`<div class="wb">${W}</div>`:''}${op?`<div class="vd">${vDetail(s,i,d)}</div>`:''}</div></li>`}).join('')}</ul>`}
panel.addEventListener('click',e=>{const t=e.target;const g=t.closest('[data-gotab]');if(g){const b=document.querySelector(`.bs-tabs [data-tab="${g.dataset.gotab}"]`);if(b)b.click();else{const c=document.getElementById('decide');if(c)c.scrollIntoView({behavior:'smooth'})}e.stopPropagation();return}
 const m=t.closest('[data-edm]');if(m){EDM=!EDM;renderPanel();panel.scrollIntoView&&panel.parentElement&&(panel.parentElement.scrollTop=0);e.stopPropagation();return}
 const bj=t.closest('[data-bigja]');if(bj){showBig(bj.dataset.bigja,bj.dataset.bigko);e.stopPropagation();return}
 if(EDM||cur==='all'||t.closest('a,button,details,summary,input,select'))return;const li=t.closest('.vw li[data-i]');if(!li)return;if(t.closest('.vd')){e.stopPropagation();return}const i=+li.dataset.i,was=VOP===i;VOP=was?-1:i;const sc=panel.closest('.bs-pane')&&panel.closest('.bs-body');const y0=li.getBoundingClientRect().top;renderPanel();const n=panel.querySelector(`li[data-i="${i}"]`);if(n&&sc)sc.scrollTop+=n.getBoundingClientRect().top-y0;if(was)e.stopPropagation()},true);
panel.addEventListener('toggle',e=>{const b=e.target;if(!b.matches||!b.matches('[data-vmore]')||!b.open)return;const d=curDay();if(!d)return;const i=+b.dataset.vmore,s=d.steps[i];SLK.clear();DSL=daySL(d);let L='';if(window.__stepx)L=__stepx(s,i);b.querySelector('.vmb').innerHTML=extra(s,d)+L+pickLine(s,i)+stepSL(d,s,i)},true);
function showBig(ja,ko){let b=document.getElementById('bigja');if(!b){b=document.createElement('div');b.id='bigja';document.body.appendChild(b);b.addEventListener('click',()=>{b.hidden=true})}b.innerHTML=`<p lang="ja">${esc(ja)}</p><small>${esc(ko||'')}</small><button type="button">닫기</button>`;b.hidden=false}
GDP.then(([gd,tu])=>{if(gd)window.__GD=gd;if(tu)window.__TU=tu;if(gd)for(const d of DAYS)for(const s of d.steps)if(s.gid&&gd.tr[s.gid])(TD.transit||(TD.transit={}))[d.id+'|'+s.ti]=gd.tr[s.gid];try{rebuildStops();renderPanel()}catch(e){}});
/* 걷는 구간의 길 안내 한 줄: 다음에 어디서 꺾는지 */
function turnAt(id,m){const T=(window.__TU||{})[id];if(!T||!T.length)return null;let k=0;for(let i=0;i<T.length;i++)if(T[i][0]<=m+4)k=i;const n=T[k+1];return{now:T[k],next:n,left:n?n[0]-m:0,k,n:T.length}}
const TAR={s:'⬆',l:'⬅',r:'➡',u:'🪜',k:'⬆',e:'🏁',b:'↩'};
const turnTx=(id,m)=>{const q=turnAt(id,m);if(!q)return'';if(!q.next)return'🏁 '+q.now[2];const d=Math.max(0,Math.round(q.left/5)*5);return(d>18?`${TAR[q.next[1]]||'⬆'} ${d}m 앞 `:`${TAR[q.next[1]]||'⬆'} 지금 `)+q.next[2].split(' → ')[0]};
'''
a=s.index("function renderPanel(){\n if(cur==='all'){");
s=s[:a]+VIEW+s[a:]
rep("function renderPanel(){\n if(cur==='all'){panel.innerHTML=`<h2>5일 한눈에</h2><p class=\"sub\">날짜를 고르고 ▶ 재생을 누르면 실제 길과 선로를 따라 이동합니다. 날짜를 고른 뒤에는 장소 추가, 순서 바꾸기, 동선 최적화가 돼요.</p><ul class=\"tl\">${DAYS.map(d=>{const st=dayStats(d.steps);return `<li data-go=\"${d.id}\"><time style=\"color:${d.c}\">${d.t.split(' ')[0]}</time><div><b>${esc(dName(d))}</b><small>${esc(dSub(d))}</small>",
"function renderPanel(){\n if(cur!=='all'&&!EDM){renderView(curDay());return}\n if(cur==='all'){panel.innerHTML=`<h2>5일 한눈에</h2><div class=\"vbt vtop\"><a class=\"p\" href=\"map2d.html\">🗺 2D 길 안내</a><a href=\"map2d.html#now\">⏱ 지금 할 일</a></div><ul class=\"tl\">${DAYS.map(d=>{const st=dayStats(d.steps);const z=[...d.steps].reverse().find(q=>q.arr!=null),ml=d.steps.filter(q=>/^(점심|저녁):/.test(q.ti)).map(q=>q.ti.replace(/\\s*\\(.*?\\)/g,'')).join(' · ');return `<li data-go=\"${d.id}\"><time style=\"color:${d.c}\">${d.t.split(' ')[0]}</time><div><b>${esc(dName(d))}</b><small>${fmt(d.steps[0].st).slice(0,5)} ~ ${z?fmt(z.arr).slice(0,5):''}${ml?'<br>'+esc(ml):''}</small>")
rep("""<div class="tools"><button data-tool="bulk" aria-expanded""","""<div class="vbt vtop"><button type="button" class="p" data-edm="1">✓ 고치기 끝내기</button></div><div class="tools"><button data-tool="bulk" aria-expanded""")
# ---- 4. 재생·1인칭 길 안내 한 줄
rep("const left=Math.max(0,(1-fs.u)*len);setHud(`","const left=Math.max(0,(1-fs.u)*len);const tid=m==='walk'?(fs.s.legs||[]).filter(id=>legCurve[id])[fs.li]:null;const tt=tid?turnTx(tid,fs.u*len):'';if(tt)setHud(tt+' · '+(left>=1000?(left/1000).toFixed(1)+'km':Math.round(left)+'m')+' 남음');else setHud(`")
# 걷는 구간은 꺾는 곳마다 번호로
rep("if(L.m==='walk'){const wp=i<ids.length-1?near(b[0],b[1],false,160):'';","if(L.m==='walk'){const TT=(window.__TU||{})[id];if(TT&&TT.length>2){for(const t of TT){if(t[1]==='e')continue;const q=t[2].split(' → ');out.push({k:'walk',ic:TAR[t[1]]||'⬆',t:q[0],sub:q.slice(1).join(' → '),ml:shortN(q[0]),p:[t[3],t[4]],leg:id,turn:1})}return}const wp=i<ids.length-1?near(b[0],b[1],false,160):'';")
rep("if((q.k==='ride'||q.k==='walk')&&q.leg&&legCurve[q.leg]","if(q.turn)focusXZ(q.p[0],q.p[1],150);else if((q.k==='ride'||q.k==='walk')&&q.leg&&legCurve[q.leg]")
rep("const li=panel.querySelector('.tl li[data-i=\"'+si+'\"]');if(!li)return;const box=document.createElement('div');","const li=panel.querySelector('.tl li[data-i=\"'+si+'\"]');if(!li)return;const vw=!!li.closest('.vw');if(vw&&!li.classList.contains('op'))return;const box=document.createElement('div');")
rep("const ti=li.querySelector(':scope>div>b');if(ti)ti.after(box);else li.appendChild(box)}","if(vw){const old=li.querySelector('.vgs');const dt=document.createElement('details');dt.className='vgs';dt.open=GD.vo||false;dt.innerHTML='<summary>🧭 길 안내 '+GD.st.length+'단계 (누르면 지도가 그곳으로 가요)</summary>';dt.appendChild(box);dt.addEventListener('toggle',()=>{GD.vo=dt.open});if(old)old.remove();const bt=li.querySelector('.vbt');if(bt)bt.before(dt);else li.appendChild(dt);return}const ti=li.querySelector(':scope>div>b');if(ti)ti.after(box);else li.appendChild(box)}")
# ---- 5. 구역 탭의 2D 연결
rep('<a class="dzb" href="map2d.html#day1">🧭 날짜별 동선 (2D)</a><a class="dzb" href="map2d.html#in-usj">🎢 USJ 안쪽</a><a class="dzb" href="map2d.html#in-castle">🏯 오사카성 안쪽</a><a class="dzb" href="map2d.html#taxi">🚕 택시 비교</a><a class="dzb" href="map2d.html#osaka">🗺 2D 전체</a>','<a class="dzb" href="map2d.html">🗺 2D 길 안내</a><a class="dzb" href="map2d.html#in">🔎 안쪽 순서</a><a class="dzb" href="map2d.html#eat">🍴 맛집 (타베로그 점수)</a><a class="dzb" href="map2d.html#shop">🛍 쇼핑 목록</a><a class="dzb" href="map2d.html#taxi">🚕 택시 비교</a>')
# ---- 6. 모양
CSS='''
/* v42 일정 보기 */
.vh{margin:0!important;font-size:22px!important}.vn{margin:0;font-size:19px;font-weight:800;line-height:1.35;text-wrap:balance}.vs{margin:2px 0 10px;color:var(--mute);font-size:14.5px}
.vbt{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}.vbt a,.vbt button{display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border-radius:12px;border:0;background:light-dark(#eef1ef,#20302c);color:var(--ink);font-weight:700;font-size:15px;line-height:1.2;font-family:inherit;text-decoration:none;cursor:pointer}.vbt .p{background:var(--ink);color:var(--card)}
.vdc{display:grid;grid-template-columns:1fr auto;gap:0 10px;width:100%;text-align:left;border:1.5px solid light-dark(#e2b48f,#6a4a32);background:light-dark(#fff8f1,#2a211a);color:var(--ink);border-radius:12px;padding:10px 14px;font:inherit;margin:0 0 10px;cursor:pointer}.vdc span{font-size:14px;color:var(--mute)}.vdc b{grid-column:1;font-size:16px}.vdc em{grid-row:1/3;grid-column:2;align-self:center;font-style:normal;font-weight:700;color:light-dark(#b3440f,#ffb98d)}
.tl.vw>li{grid-template-columns:54px minmax(0,1fr);gap:0 8px;padding:11px 0;border-top:0;position:relative}.tl.vw>li+li{border-top:1px solid var(--line)}
.tl.vw time{font-variant-numeric:tabular-nums;font-size:16px;line-height:1.5}.tl.vw>li>div>b{font-size:17px;line-height:1.4}.tl.vw>li.go>div>b{font-size:16px;font-weight:700}.tl.vw>li>div>b em{font-style:normal;font-weight:500;font-size:14px;color:var(--mute);margin-left:8px}.tl.vw>li>div>small{font-size:14.5px}.vgs{margin:12px 0 0}.vgs>summary{min-height:44px;display:flex;align-items:center;font-weight:700;font-size:15.5px;cursor:pointer}.vgs .gstg{margin:0}
.vlg{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:2px 12px;padding:0 0 6px 62px;font-size:14px;font-weight:700}.vlg span{color:var(--c)}.vlg.in{padding:3px 0 0}
.tl.vw>li.op{background:light-dark(#fdf6ee,#241d16);margin:0 -10px;padding:11px 10px;border-radius:12px}
.vd{margin:8px 0 2px -62px;cursor:auto}.vd h4{margin:14px 0 2px;font-size:15px}.vd h4 small{display:inline!important;font-weight:500;margin-left:6px}
.vdo{margin:0;padding:0;list-style:none;counter-reset:v}.vdo li{display:grid!important;grid-template-columns:22px 1fr!important;padding:4px 0!important;border:0!important;font-size:16px;line-height:1.5;counter-increment:v;cursor:auto}.vdo li::before{content:counter(v);font-weight:800;color:light-dark(#c4201f,#ff8f86)}
.vp{margin:0;font-size:16px}.vtr{border-left:5px solid var(--c);padding:2px 0 2px 12px;margin:10px 0;display:grid;font-size:14.5px;color:var(--mute)}.vtr b{color:var(--ink);font-size:16px!important}
.vtb>*{display:grid;grid-template-columns:1fr auto;gap:0 10px;width:100%;text-align:left;border:0;border-bottom:1px solid var(--line);background:none;color:var(--ink);font:inherit;padding:8px 0}.vtb b{font-size:16px!important;font-weight:600}.vtb i{font-style:normal;color:var(--mute);font-size:14px;grid-column:1}.vtb u{text-decoration:none;grid-row:1;grid-column:2;color:var(--mute);font-size:15px;white-space:nowrap}.vtb button{cursor:pointer}
.vin{margin:10px 0 0;border-radius:12px;background:light-dark(#f4f2ec,#1d2624);padding:0 12px}.vin>summary{min-height:48px;display:flex;flex-wrap:wrap;align-items:center;gap:0 8px;font-weight:700;font-size:16px;cursor:pointer}.vin>summary small{font-weight:500;color:var(--mute);font-size:14px}.vin ul{list-style:none;margin:0;padding:0 0 8px}.vin li{display:grid!important;grid-template-columns:24px 1fr!important;gap:0 6px;padding:8px 0!important;border-top:1px solid var(--line)!important;cursor:auto}.vin li>i{font-style:normal;font-weight:800;font-size:14.5px;color:var(--mute);line-height:1.6}.vin li b{font-size:16px!important}.vin li em{font-style:normal;font-weight:700;font-size:13px;margin-left:7px;color:light-dark(#c4501b,#ffb38a)}.vin li.ps b,.vin li.ps em{color:var(--mute)}.vin li p{margin:0;font-size:14.5px;color:var(--mute);line-height:1.5}.vin li p.tn,.vin li p.tn b{color:var(--ink);font-size:14.5px!important}
.vln{display:grid;grid-template-columns:62px 1fr;margin:12px 0 0;font-size:15.5px;line-height:1.5}.vln dt{font-weight:700;color:var(--mute);font-size:14px;padding:7px 0}.vln dd{margin:0;padding:6px 0;border-bottom:1px solid var(--line)}.vtg{margin:10px 0 0;color:var(--mute);font-size:14.5px}.vmore{margin-top:6px}
#bigja{position:fixed;inset:0;z-index:9999;background:#fff;color:#111;display:flex;flex-direction:column;justify-content:center;gap:16px;padding:24px;cursor:pointer}#bigja[hidden]{display:none}#bigja p{margin:0;font-size:clamp(30px,9vw,64px);font-weight:700;line-height:1.35;overflow-wrap:anywhere}#bigja small{font-size:19px;color:#555}#bigja button{align-self:flex-start;min-height:46px;padding:0 18px;border-radius:12px;border:0;background:#111;color:#fff;font-weight:700;font-size:16px;font-family:inherit}
'''
# ---- 7. 길은 점선이 아니라 매끈한 띠로, 고른 길 위로만 흰 무늬가 흘러요
rep("const core=lmat({color:c2.getHex(),linewidth:2.4,opacity:1,dashed:walk,dashSize:6,gapSize:5});core.userData.day=d.id;core.userData.rt={w:2.4,dash:walk?[6,5]:null};","const core=lmat({color:c2.getHex(),linewidth:3,opacity:1});core.userData.day=d.id;core.userData.rt={w:3};")
rep("const walk=L.m==='walk';const w=walk?3.6:5.2;","const walk=L.m==='walk';const w=walk?4.6:5.2;")
rep("const core=lmat({color:dc.getHex(),linewidth:w,opacity:1,dashed:walk||!!L.fb,dashSize:L.fb?14:7,gapSize:L.fb?8:5});core.userData.day=d.id;core.userData.rt={w,dash:L.fb?[14,8]:walk?[7,5]:null};","const core=lmat({color:dc.getHex(),linewidth:w,opacity:1,dashed:!!L.fb,dashSize:14,gapSize:8});core.userData.day=d.id;core.userData.rt={w,dash:L.fb?[14,8]:null};")
rep("if(walk&&!L.fb)flowMats.add(core);\n   g.add(fatLine(L.pts,core,21))}","\n   g.add(fatLine(L.pts,core,21))}")
rep("const core=lmat({color:new THREE.Color(day.c).getHex(),linewidth:5.6,opacity:1,dashed:walk,dashSize:7,gapSize:5});core.userData.rt={w:5.6,dash:walk?[7,5]:null};core.userData.day=day.id;if(walk)flowMats.add(core);\n    g.add(fatLine(lc.pts,cs,40),fatLine(lc.pts,core,41))}","const core=lmat({color:new THREE.Color(day.c).getHex(),linewidth:6.2,opacity:1});core.userData.rt={w:6.2};core.userData.day=day.id;\n    g.add(fatLine(lc.pts,cs,40),fatLine(lc.pts,core,41));if(walk){const fl=lmat({color:0xffffff,linewidth:2.2,opacity:.95,dashed:true,dashSize:4,gapSize:10});fl.userData.rt={w:2.2,dash:[4,10]};fl.userData.day=day.id;flowMats.add(fl);g.add(fatLine(lc.pts,fl,42))}}")
# 이동: 멀리 갈 때는 살짝 떠올랐다가 내려앉아요
rep("if(fly){const t=red?1:Math.min(1,(now-fly.t0)/(fly.dur||1300)),e=t<.5?2*t*t:1-(-2*t+2)**2/2;cam.position.lerpVectors(fly.fp,fly.tp,e);ctl.target.lerpVectors(fly.ft,fly.tt,e);if(t>=1)fly=null}","if(fly){if(fly.arc==null){const D=Math.hypot(fly.tt.x-fly.ft.x,fly.tt.z-fly.ft.z);fly.arc=Math.min(1800,Math.max(0,D-120)*.24);fly.dur=Math.min(2200,(fly.dur||1100)+D*.22)}const t=red?1:Math.min(1,(now-fly.t0)/fly.dur),e=t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;cam.position.lerpVectors(fly.fp,fly.tp,e);ctl.target.lerpVectors(fly.ft,fly.tt,e);cam.position.y+=Math.sin(Math.PI*e)*fly.arc;if(t>=1)fly=null}")
i=s.index('</style>');s=s[:i]+CSS+s[i:]
a="async function fetchJ(u){const r=await fetch(u);";assert s.count(a)==1
s=s.replace(a,"async function fetchJ(u,n=0){try{return await fetchJ0(u)}catch(e){if(n>2)throw e;await new Promise(r=>setTimeout(r,700*(n+1)*(n+1)));return fetchJ(u,n+1)}}\nasync function fetchJ0(u){const r=await fetch(u);")
for a,b in(("점심은 SAIDO(일식) 예약.","점심은 11:20 간식, 15:20 해리포터 식당."),("'1/6 12:00 SAIDO 예약(USJ 공식 앱)'","'식당 예약은 없어요. 그날 그냥 가요'")):
  assert s.count(a)==1,a;s=s.replace(a,b)
i=s.index("  {re:/점심: 사이도/");j=s.index("  {re:/저녁: 간코/",i)
s=s[:i]+"""  {re:/점심: 길거리/,title:'USJ 점심 · 순서대로',
   go:s=>[{k:'do',h:'<b>11:20 간식</b> · 칠면조 다리 1,400엔, 고기 파이 850엔, 핫도그 900엔 가운데 하나씩'},{k:'do',h:'<b>15:20 쓰리 브룸스틱스</b> 3.49 · 피시앤칩스 2,600엔, 등갈비 2,600엔, 로스트비프 3,500엔'},{k:'warn',h:'⚠ 1일권은 한 번 나가면 다시 못 들어와요'}],
   src:'USJ 홈페이지 · 타베로그(2026년 12월)'},
"""+s[j:]
open(F,'w').write(s);print('크기',n0,'→',len(s))
