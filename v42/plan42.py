import json,copy
R=json.load(open('/home/claude/osaka-trip/plan/data/routes.json'));L=R['legs'];pl=json.load(open('/home/claude/v42/pl3.json'))
st=json.load(open('/tmp/syncwt/state.json'));P=json.loads(st['plans']);X=json.loads(st['x'])
def lm(l):
  a=L[l];return a.get('min') or (a['len']/70 if a['m']=='walk' else a['len']/300+5 if a['m']=='bus' else a['len']/(1000 if a['len']>10000 else 500)+4)
def S(g,ti,d,at,legs=(),dw=0,tags=(),m='walk',lock=None,arr=None,**k):
  for l in legs:assert l in L,l
  o=dict(ti=ti,d=d,at=at,m=m,legs=list(legs),dw=dw,tags=list(tags),lock=lock is not None,gid=g,**k)
  if lock is not None:o['lockT']=lock
  if arr is not None:o['lock']=True;o['lockT']=round(arr-sum(lm(l) for l in legs))
  return o
def fin(a,first=None):
  pv=first
  for s in a:
    s['t0']=None;s['pa0']=pv;s['legs0']=list(s['legs']);s['dw0']=round(s['dw'])
    if s['at']:pv=s['at']
  return a
H=lambda h,m=0:h*60+m
old=P['A']['days'][0];d1=[copy.deepcopy(s) for s in old[:4]]
for s,g,ti,d in zip(d1,['d1_term','d1_fly','d1_imm','d1_bus'],['세종터미널 → 청주공항','청주 → 고베공항 (16:10 도착)','입국 심사 · 짐 찾기','리무진 → 신사이바시 (첫 정류장)'],
 ['BRT B3. 국제선이라 출발 2시간 전에 도착해요.','에어로케이. 한국에서 산 표 그대로예요.','17:15까지 나오면 17:26 버스를 타요.','17:26 출발 → 18:21 도착. 1인 1,000엔, 예약 없이 줄 서요.']):s.update(gid=g,ti=ti,d=d)
d1+=fin([
S('d1_eat','저녁: 이마이야 본점 (닭 요리)','정류장에서 걸어서 3분. 방이 있어 캐리어 4개를 두고 먹어요.','IMAIYA',['v_sns_imaiya'],80,['예약 18:45','타베로그 3.47'],meal='1인 약 ¥4,000~5,000',arr=H(18,45),oh='Tu 17:00-23:00',rest='가게 화장실'),
S('d1_tx','택시 2대 → 숙소','짐이 4개라 2대로 나눠 타요. 주소 화면을 보여 주세요.','HOTEL',['v_imaiya_naga_tx','vt_naga_tx_hotel'],0,['택시 1대 약 ¥1,700 × 2대'],'bus'),
S('d1_cv','체크인 · 편의점에서 아침거리','방 비밀번호로 들어가요. 패밀리마트가 걸어서 4분이에요.','HOTEL',[],30,['셀프 체크인'],rest='숙소')],'SNS')
d2=fin([
S('d2_go','숙소 → JR 이마미야역','9시 15분 출발. 닌텐도 입장이 13:50이라 새벽에 안 가도 돼요.','IMA',['hotel_ima'],4,[],lock=H(9,15),meal='아침 약 ¥500'),
S('d2_t1','JR 환상선 → 니시쿠조','니시쿠조·오사카 방면 승강장. 4정거장이에요.','NKJ',['loop_ima_nkj'],4,['JR 1인 약 ¥200'],'train'),
S('d2_t2','JR 유메사키선 → 유니버설시티','같은 역에서 갈아타 2정거장이에요.','UCI',['sak_nkj_uci'],2,[],'train'),
S('d2_gate','USJ 입장','앱에서 오늘 쇼 시간표를 캡처해요.','U_GATE',['v_uci_u_gate'],8,['앱에 4명 표 등록']),
S('d2_4d','세일러문 4-D (넷이 같이)','정문 바로 안쪽. 앉아서 보는 20분짜리예요.','U_4D',['v_u_gate_u_4d'],30,['넷이 같이','약 20분']),
S('d2_hd','할리우드 드림 (아들들) · 부모님은 휴식','아들들은 혼자 타기 줄. 부모님은 옆 카페에서 쉬어요.','U_HD',['v_u_4d_u_hd'],38,['혼자 타기 줄','따로 놀기']),
S('d2_lun','점심: 사이도 (11:30 예약)','USJ에서 앉아서 먹는 일식집. 12시 전이라 붐비기 전이에요.','U_SAIDO',['v_u_hd_u_saido'],55,['우선 안내 11:30'],meal='1인 약 ¥2,600~3,800',arr=H(11,30),oh='Mo-Su 10:00-19:30'),
S('d2_vc','빌런콘 미니언 블라스트 (넷이 같이)','무빙워크에 서서 쏘는 게임. 점심 집 바로 옆이에요.','U_VC',['v_u_saido_u_vc'],28,['넷이 같이']),
S('d2_fly','플라잉 다이너소어 (아들들)','익스프레스 패스로 타요. 부모님은 앞 식당에서 따뜻한 음료.','U_FLY',['v_u_vc_u_fly'],32,['패스 사용','따로 놀기']),
S('d2_mk','닌텐도 월드 입장 · 마리오 카트','입장 13:50. 늦으면 못 들어가니 5분 전에 도착해요.','U_MK',['v_u_fly_u_nin','v_u_nin_u_mk'],35,['패스 13:50~14:20'],arr=H(13,45)),
S('d2_dk','동키콩 · 요시 · 닌텐도 가게','패스 14:20. 부모님은 흔들리지 않는 요시만 타요.','U_DK',['v_u_mk_u_dk'],55,['패스 14:20~14:50'],lock=H(14,20)),
S('d2_hp','해리포터 · 버터비어','패스로 금지된 여행을 타고, 마을에서 40분 쉬어요.','U_HP',['v_u_dk_u_hp'],75,['패스 사용','간식 약 ¥1,000'],rest='세 개의 빗자루 자리'),
S('d2_lit','라이트 업 더 나이트 (17:30 야간 쇼)','30분 전에 자리를 잡아요. 1월 11일까지만 하는 쇼예요.','U_GRA',['v_u_hp_u_gra'],62,['무료','약 30분'],arr=H(17,0)),
S('d2_jaws','죠스 밤 버전','줄이 20분 넘으면 그냥 지나가요.','U_JAWS',['v_u_gra_u_jaws'],25,['건너뛰어도 됨']),
S('d2_hog','호그와트 빛 쇼 (약 10분)','성에 비추는 쇼. 한 번만 보고 나와요.','U_HP',['v_u_jaws_u_hp'],15,['무료']),
S('d2_gift','기념품 · 면세 접수','정문 옆 큰 가게 한 곳에서 몰아 사요.','U_GIFT',['v_u_hp_u_gift'],25,['여권 필요']),
S('d2_eat','저녁: 타코파 (타코야키 비교)','역 앞 건물 4층. 두 집 것을 하나씩 시켜 나눠 먹어요.','TAKOPA',['v_u_gift_takopa'],40,['타베로그 3.47~3.54'],meal='1인 약 ¥1,000~1,500',oh='Mo-Su 11:00-22:00'),
S('d2_home','JR → 숙소','니시쿠조에서 한 번 갈아타요. 전철로 약 20분이에요.','HOTEL',['v_takopa_uci','sak_uci_nkj','loop_nkj_ima','ima_hotel'],0,['JR 1인 약 ¥200'],'train')],'HOTEL')
d3=fin([
S('d3_go','숙소 → JR 이마미야역','9시 반 출발. 여권을 꼭 챙겨요(쇼핑 면세).','IMA',['hotel_ima'],4,[],lock=H(9,30),meal='아침 약 ¥500'),
S('d3_t1','JR 환상선 → 오사카조코엔역','덴노지·쓰루하시 방면. 갈아타지 않아요.','OKJ',['loop_ima_okj'],2,['JR 1인 약 ¥200'],'train'),
S('d3_cas','오사카성 천수각','엘리베이터로 올라가 8층 전망대만 보고 내려와요.','CASTLE',['n_okj_castle'],45,['어른 ¥1,200','학생 ¥600'],oh='Mo-Su 09:00-18:00',rest='천수각 앞 미라이자 화장실'),
S('d3_boat','황금배 20분 (줄 없을 때만)','줄이 15분 넘으면 건너뛰고 바로 택시를 타요.','GOZA',['n_castle_goza'],27,['어른 ¥1,800','건너뛰어도 됨'],oh='Mo-Su 10:00-16:30'),
S('d3_tx','택시 → 미나미센바','성 북서쪽 문으로 나와 큰길에서 잡아요.','LODGE',['n_goza_kyobg','vt_kyobg_lodge'],2,['택시 1대 약 ¥1,800'],'bus'),
S('d3_lun','점심: 미도스지 롯지 (양식)','함박스테이크와 새우튀김 집. 양식 백명점이에요.','LODGE',[],60,['예약 12:15','타베로그 3.67'],meal='1인 약 ¥2,000~3,000',lock=H(12,15),oh='We-Fr 11:00-14:30',rest='소파 자리'),
S('d3_par','신사이바시 파르코 (세일 중)','위에서 아래로. 6층 캐릭터 → 2~4층 옷 → 지하 1층 신발.','PARCO',['v_lodge_parco'],55,['10:00~20:00','면세는 가게마다']),
S('d3_poke','다이마루 9층 포켓몬센터 DX','파르코와 연결돼 있어요. 부모님은 7층 카페에서 쉬어요.','POKE_DX',['v_parco_poke_dx'],45,['10:00~20:00','면세는 9층 창구'],rest='다이마루 7층 카페'),
S('d3_mido','미도스지 명품거리','은행나무 큰길. 건물 구경만 해도 돼요.','LV',['v_poke_dx_lv'],12,['무료']),
S('d3_ame','아메리카무라 (구제 옷)','빅스텝 2층 킨지 → 삼각공원 → 킨달 순서예요.','SANKAKU',['v_lv_bigstep','v_bigstep_sankaku'],45,['간식 약 ¥500']),
S('d3_ora','오렌지스트리트 (편집숍)','빌리스 → 바이옵 → 스튜디오스. 부모님은 바이옵 1층 카페.','ORANGE',['v_sankaku_orange'],50,['11:00~20:00'],rest='바이옵 1층 카페'),
S('d3_arc','신사이바시스지 상점가','지붕 있는 길. 유니클로·GU만 들르고 남쪽으로 내려가요.','ARCADE',['v_orange_arcade'],20,['유니클로 · GU']),
S('d3_gli','에비스바시 다리 · 글리코','다리 위 사진. 간판은 봄까지 가림막이에요.','DOT',['v_arcade_dot'],10,['무료']),
S('d3_eat','저녁: 도톤보리 이마이 (우동·전골)','1946년부터 하는 우동집. 앉아서 따뜻하게 먹어요.','IMAI',['v_dot_imai'],60,['타베로그 3.58'],meal='1인 약 ¥1,500~4,000',oh='Th-Tu 11:30-21:00',rest='가게 화장실'),
S('d3_crz','톤보리 리버크루즈 (20분)','강에서 네온을 올려다봐요. 표부터 사 두고 기다려요.','CRUISE',['v_imai_cruise'],35,['어른 ¥2,000','건너뛰어도 됨']),
S('d3_hoz','호젠지 요코초 (돌길·이끼 불상)','등이 켜진 골목. 불상에 물을 끼얹고 빌어요.','HOZENJI',['v_cruise_hozenji'],15,['무료']),
S('d3_don','메가 돈키호테 미도스지점','과자·약을 한 번에. 본점보다 덜 붐벼요.','MEGA_D',['v_hozenji_mega_d'],30,['24시간','면세 ¥5,000부터']),
S('d3_home','택시 → 숙소','가게 앞 큰길에서 한 대. 10분이면 도착해요.','HOTEL',['vt_mega_d_hotel'],0,['택시 1대 약 ¥1,300'],'bus')],'HOTEL')
b4=copy.deepcopy(P['A']['days'][3]);g=lambda p:copy.deepcopy(next(s for s in b4 if s['ti'].startswith(p)))
def up(p,gid,ti,d,**k):s=g(p);s.update(gid=gid,ti=ti,d=d,**k);return s
d4=[up('아침 먹고','d4_out','아침 먹고 10:30 출발','편의점 아침은 10시까지. 두꺼운 양말을 신어요(겐닌지).'),
up('숙소 → JR','d4_go','숙소 → JR 이마미야역','교통카드를 한 번 찍고 교토역까지 가요.'),
up('JR 환상선','d4_t1','JR 환상선 → 오사카역','니시쿠조·오사카 방면. 7정거장이에요.'),
up('JR 신쾌속','d4_t2','JR 신쾌속 → 교토역','전광판에서 "新快速"을 찾아요. 약 30분이에요.'),
up('교토역 → 택시','d4_tx','택시 → 청수사 아래 (고조자카)','북쪽 가라스마 출구에서 4명 한 대. 버스보다 편해요.')]
d4+=fin([
S('d4_kiyo','기요미즈데라 (청수사)','본당 무대 → 안쪽 전망대 → 폭포. 한 바퀴 도는 길이에요.','KIYO',['v_gojo_tx_kiyo'],50,['어른 ¥500'],oh='Mo-Su 06:00-18:00',rest='인왕문 옆 화장실'),
S('d4_shop','기요미즈자카 · 산넨자카 기념품','스밋코구라시도 → 시치미야. 내려가며 사요.','KUMONOCHA',['k8_kiyo_kumonocha'],30,['현금 준비']),
S('d4_lun','점심: 아코야차야 (오차즈케)','절임 반찬 20가지에 밥·차를 마음껏. 13시 반이면 줄이 짧아요.','AKOYA',['v_kumonocha_akoya'],45,['예약 없이','타베로그 3.46'],meal='1인 ¥1,950',oh='Mo-Su 11:00-17:00',rest='가게 화장실'),
S('d4_kas','단팥죽: 가사기야 (작은 옛집)','오하기와 단팥죽. 자리가 없으면 우메조노로 가요.','KASAGI',['v_akoya_kasagi'],25,['타베로그 3.62','현금'],meal='1인 약 ¥700~900',oh='We-Mo 10:00-17:00',rest='앉아서 쉬기'),
S('d4_nin','니넨자카 (돌계단 골목)','지브리 가게만 들르고 다시 올라와 야사카탑으로 가요.','NINEN',['v_kasagi_ninen'],15,['무료'])],'GOJO_TX')
for p,gid,ti,d in [('야사카탑','d4_tow','야사카탑 (오층탑 사진)','언덕 아래에서 위로 찍으면 엽서 사진이 나와요.'),('겐닌지','d4_ken','겐닌지 (쌍룡 천장화)','신발을 벗고 들어가요. 16시 반까지 입장이에요.'),('야스이','d4_yas','야스이 곤피라구 (인연 돌)','부적으로 덮인 돌. 줄이 길면 보기만 해요.'),('이시베','d4_ish','이시베코지 (돌길 골목)','주민이 사는 곳이라 조용히 지나가요.'),('네네노','d4_nen','네네노미치 (돌 깔린 산책길)','고다이지는 문 앞에서만 보고 북쪽으로 가요.'),('마루야마','d4_chi','마루야마 공원 → 지온인 정문','문 앞에서 올려다보기만 해요. 왕복 10분이에요.'),('야사카 신사','d4_ysk','야사카 신사 (등불)','해가 지면 등불 수백 개가 켜져요.'),('기온 하나미코지','d4_han','하나미코지 거리','옆 골목은 사유지라 사진 금지예요.'),('교토 에비스','d4_ebi','교토 에비스 신사 (축제 첫날)','1년에 한 번 있는 장사 신 축제예요.'),('시라카와','d4_shi','시라카와 · 다쓰미바시','버드나무 개울과 작은 다리. 저녁 불빛이 예뻐요.'),('시조도리','d4_gsj','시조도리 → 기온시조역','역 가는 길에 과자 가게를 구경해요.'),('게이한','d4_t3','게이한 특급 → 요도야바시','종점까지 앉아서 가요. 49분이에요.'),('미도스지선','d4_t4','지하철 → 난바','빨간색 미도스지선. 3정거장이에요.')]:
  d4.append(up(p,gid,ti,d))
d4[next(i for i,s in enumerate(d4) if s['gid']=='d4_tow')]['pa0']='NINEN'
d4+=fin([
S('d4_eat','저녁: 후쿠타로 본점 (오코노미야키)','오코노미야키 백명점. 줄이 10팀 넘으면 딘타이펑으로 가요.','FUKU',['v_nmb_fuku'],60,['예약 없음','타베로그 3.70'],meal='1인 약 ¥2,000',oh='Mo-Fr 17:00-23:30'),
S('d4_home','택시 → 숙소 · 짐 싸기','다카시마야 앞에서 타요. 내일 6시 55분 출발이에요.','HOTEL',['v_fuku_taka','taxi_taka_hotel'],0,['택시 1대 약 ¥1,300'],'bus')],'NMB')
d5=copy.deepcopy(P['A']['days'][4])
for s,gid,ti,d in zip(d5,['d5_tx','d5_rap','d5_air','d5_fly','d5_bus'],['택시 2대 → 신이마미야역','라피트 α7호 → 간사이공항','면세 확인 → 짐 부치기 → 출국','간사이 → 청주 (12:45 도착)','청주공항 → 세종'],
 ['전날 밤 앱으로 2대를 잡아 둬요. 6시 55분 출발이에요.','07:32 출발 → 08:10 도착. 표에 적힌 자리에 앉아요.','짐을 부치기 전에 세관 기계에 여권을 먼저 찍어요.','11:00 출발 직항이에요.','BRT B3를 타요.']):s.update(gid=gid,ti=ti,d=d)
names={'d1':'고베 도착 → 신사이바시 저녁','d2':'유니버설 스튜디오 하루','d3':'오사카성 → 쇼핑 → 도톤보리','d4':'교토: 청수사에서 기온까지','d5':'라피트 타고 집으로'}
A=dict(days=[d1,d2,d3,d4,d5],places={},names=names)
def mk(src):
  q=copy.deepcopy(src);q['days'][0]=copy.deepcopy(d1);q['days'][1]=copy.deepcopy(d2);q['days'][4]=copy.deepcopy(d5);q['names']={**q['names'],**{k:names[k] for k in('d1','d2','d5')}};return q
N={'A':A,'B':mk(P['B']),'C':mk(P['C'])}
al={}
for k in 'ABC':al.update(P[k].get('places',{}))
al.update(pl)
for k,q in N.items():
  use={s['at'] for d in q['days'] for s in d if s.get('at')};q['places']={a:v for a,v in {**al,**(P[k].get('places') or {}),**pl}.items() if a in use}
# 1/5 저녁 고르기
alt_b=fin([
S('d1_tx','택시 2대 → 숙소 (짐부터)','짐을 끌고 도톤보리는 힘들어요. 먼저 두고 나와요.','HOTEL',['taxi_sns_hotel'],0,['택시 1대 약 ¥1,700 × 2대'],'bus'),
S('d1_cv','체크인 · 짐만 두고 나오기','앉으면 못 나와요. 10분만 써요.','HOTEL',[],12),
S('d1b_tx2','택시 → 도톤보리','"도톤보리바시"라고 하면 큰길에 내려 줘요.','DOT_TX',['vt_hotel_dot_tx'],2,['택시 1대 약 ¥1,300'],'bus'),
S('d1b_eat','저녁: 아지노야 본점 (오코노미야키)','백명점. 예약하지 않으면 60~90분 기다려요.','AJINOYA',['v_dot_tx_ajinoya'],60,['예약 19:45','타베로그 3.59'],meal='1인 약 ¥2,000~3,000',arr=H(19,45),oh='Tu-Su 11:00-22:00'),
S('d1b_dot','에비스바시 다리 야경','다리 위에서 사진만 찍고 돌아와요.','DOT',['v_ajinoya_dot'],15,['무료']),
S('d1b_home','택시 → 숙소','미도스지 큰길에서 한 대예요.','HOTEL',['v_dot_dot_tx','vt_dot_tx_hotel'],15,['택시 1대 약 ¥1,300'],'bus')],'SNS')
alt_c=fin([
S('d1_tx','택시 2대 → 숙소 (짐부터)','가게가 작아 캐리어를 못 둬요. 먼저 두고 나와요.','HOTEL',['taxi_sns_hotel'],0,['택시 1대 약 ¥1,700 × 2대'],'bus'),
S('d1_cv','체크인 · 짐만 두고 나오기','앉으면 못 나와요. 10분만 써요.','HOTEL',[],12),
S('d1c_eat','저녁: 히조노 (돈카츠 · 샤브샤브)','아메리카무라 북쪽이에요. 22시 30분까지 열어요.','HIZONO',['vt_hotel_hizono'],60,['예약 19:45','타베로그 3.53'],'bus',meal='1인 약 ¥2,500~3,500',arr=H(19,45),oh='Mo-Fr 18:00-22:30'),
S('d1c_home','택시 → 숙소','나가호리도리 큰길에서 한 대예요.','HOTEL',['v_hizono_hiz_tx','vt_hiz_tx_hotel'],15,['택시 1대 약 ¥1,300'],'bus')],'SNS')
PK=['저녁: 이마이야','택시 2대 → 숙소','체크인 · 편의점']
DEC=[{"id":"d1din","day":"d1","q":"1/5 첫날 저녁, 어디서 먹을까?","why":"버스가 신사이바시에 서고 캐리어가 4개예요. 짐을 둘 방이 있는 집이 가장 편해요.","opts":[
 {"k":"a","nm":"신사이바시 이마이야 (닭 요리)","rec":1,"fx":["20:50 숙소","택시 2대","타베로그 3.47"],"sum":"정류장에서 3분. 방에 캐리어를 두고 먹어요. 버스를 놓쳐도 시간만 미루면 돼요.","ops":[]},
 {"k":"b","nm":"도톤보리 아지노야 (오코노미야키)","fx":["21:40 숙소","택시 4번","타베로그 3.59"],"sum":"숙소에 짐을 두고 다시 나와요. 야경은 먼저 보지만 한 시간 늦어져요.","ops":[{"park":{"ti":PK}},{"ins":{"after":["리무진 → 신사이바시"],"steps":alt_b}}]},
 {"k":"c","nm":"아메리카무라 쪽 히조노 (돈카츠)","fx":["21:10 숙소","택시 4번","타베로그 3.53"],"sum":"숙소에 짐을 두고 다시 나와요. 줄이 짧고 조용한 동네예요.","ops":[{"park":{"ti":PK}},{"ins":{"after":["리무진 → 신사이바시"],"steps":alt_c}}]}]}]
json.dump(DEC,open('/home/claude/v42/dec.json','w'),ensure_ascii=False)
for q in N.values():
  for d in q['days']:
    for s in d:
      for f in('legs','legs0'):
        if s.get(f):s[f]=[{'fb_TATSUMI_POKE_KYO':'v_tatsumi_poke_kyo','fb_POKE_KYO_GSJ':'v_poke_kyo_gsj','fb_KYB_Umxl9mlsz75q':'vt_kyb_calb','fb_Umxl9mlsz75q_HOTEL':'vt_calb_hotel'}.get(l,l) for l in s[f]]
for q in N.values():
  for k in('IMAIYA','AJINOYA','HIZONO','DOT_TX'):
    if k in pl:q['places'][k]=pl[k]
    elif k in al:q['places'][k]=al[k]
X['dec']={k:{**{a:b for a,b in (X['dec'].get(k) or {}).items() if a=='d5ebisu'},'d1din':'a'} for k in 'ABC'}
for k in 'ABC':
  X['park'].setdefault(k,{});X['park'][k]['d1']=[]
for q in N.values():
  for d in q['days']:
    for a in d:
      if a['ti']=='가루비푸라스':a['ti']='가루비플러스 (갓 튀긴 감자칩)'
  for v in q['places'].values():
    if len(v)>2 and v[2]=='가루비푸라스':v[2]='가루비플러스'
json.dump(dict(N=N,X=X),open('/home/claude/v42/plans42.json','w'),ensure_ascii=False)
f=lambda m:f'{int(m//60):02}:{int(m%60):02}'
allat=set(R['S'])|set().union(*[q['places'].keys() for q in N.values()])
if __name__=='__main__':
  for k,q in list(N.items())+[('b',dict(days=[d1[:4]+alt_b])),('c',dict(days=[d1[:4]+alt_c]))]:
    for i,d in enumerate(q['days']):
      pr=None;w=0
      for s in d:
        tr=sum(lm(l) for l in s.get('legs') or [] if l in L);w+=sum(L[l]['len'] for l in s.get('legs') or [] if l in L and L[l]['m']=='walk')
        lk=s.get('lockT') if s.get('lock') else None
        t=max(pr,lk) if pr is not None and lk is not None else lk if pr is None and lk is not None else pr if pr is not None else 480
        late=pr is not None and lk is not None and pr>lk+1
        if k in 'Abc':print(k,i+1,f(t),'→',f(t+tr),'+%d'%round(s.get('dw') or 0),s['ti'][:34],'여유 %d'%(lk-pr) if lk is not None and pr is not None else '')
        if late:print('!! 늦음',k,i+1,s['ti'],pr-lk)
        if s.get('at') and s['at'] not in allat:print('NOAT',k,s['at'])
        for l in s.get('legs') or []:
          if l not in L:print('NOLEG',l)
        pr=t+tr+(s.get('dw') or 0)
      if k=='A':print('   걷기',round(w/1000,1),'km')
