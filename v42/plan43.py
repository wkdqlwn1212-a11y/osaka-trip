# v45: 1/5 저녁 소울(짐 먼저), 1/7 저녁 크루즈 → 호젠지 → 히데조 → 돈키(센니치마에)
import json,copy
R=json.load(open('/home/claude/v42/routes_raw.json'));L=R['legs'];pl=json.load(open('/home/claude/v42/pl3.json'))
D=json.load(open('/home/claude/v42/plans42.json'));N=D['N'];X=D['X']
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
D1=lambda:fin([
S('d1c_eat','저녁: 나카고 별저 (초밥 · 회)','정류장에서 걸어서 2분이에요. 1층이라 짐을 든 채 바로 들어가요. 꽉 찼거나 쉬면 1분 옆 이마이야(닭꼬치 3.47)로 가요.','NAKAGO',['v_sns_nakago'],75,['예약 없이','타베로그 3.47'],meal='1인 약 ¥6,000~8,000',oh='Mo-Su 17:00-22:30',rest='가게 화장실'),
S('d1c_tx','택시 2대 → 숙소','짐이 4개라 2대로 나눠 타요. 주소 화면을 보여 주세요.','HOTEL',['v_nakago_naga_tx','vt_naga_tx_hotel'],0,['택시 1대 약 ¥1,700 × 2대'],'bus'),
S('d1_in','체크인 · 짐 풀기','방 비밀번호로 들어가요. 짐만 두고 로손에 다녀와요.','HOTEL',[],15,['셀프 체크인'],rest='숙소'),
S('d1_cv','로손에서 장보기 (15분)','내일 아침거리, 간식, 빠뜨린 물건을 사요.','LAW',['v_hotel_law'],15,['24시간'],rest='로손 화장실'),
S('d1_slp','로손 → 숙소','걸어서 2분이에요. 내일은 9시 15분에 나가요.','HOTEL',['v_law_hotel'],0,[],rest='숙소')],'SNS')
d1=copy.deepcopy(N['A']['days'][0][:4])+D1()
# 1/6 (12/31 다시 짬): 그날 공식 쇼 시각에 맞춰요. 공룡 11:50 · 워터월드 12:30 · 마법 생물 15:45 · 개구리 합창 16:35 · 밤 쇼 17:30 · 몬스터 쇼 18:15
# 걷는 길은 add62.py. 닌텐도 → 해리포터는 붙어 있어 보여도 손님 길은 죠스 쪽으로 돌아서 12분이에요
D2=lambda:fin([
S('d2_4d','세일러문 4-D (넷이 같이)','정문 바로 안쪽이에요. 앉아서 보는 20분짜리 입체 영화예요.','U_4D',['v_u_gate_u_4d'],30,['넷이 같이','약 20분'],rest='정문 안 화장실'),
S('d2_vc','빌런콘 미니언 (넷이 같이)','움직이는 길에 서서 쏘는 게임이에요. 모두 닌텐도로 몰린 오전에 먼저 해요.','U_VC',['v_u_4d_u_vc'],30,['넷이 같이']),
S('d2_fly','플라잉 다이너소어 (아들들)','패스로 타요. 부모님은 앞 식당에서 따뜻한 핫초콜릿을 마셔요.','U_FLY',['v_u_vc_u_fly'],27,['패스 사용','따로 놀기'],rest='디스커버리 식당'),
S('d2_dino','공룡 만나기 (11:50)','아기 트리케라톱스와 벨로키랍토르를 바로 앞에서 봐요. 1월 11일까지만 해요.','U_DINO',['v_u_fly_u_dino'],15,['무료','11:50 시작']),
S('d2_ww','워터월드 (12:30 쇼)','물 위에서 배가 달리고 불이 터지는 큰 쇼예요. 앉아서 20분 봐요.','U_WW',['v_u_dino_u_ww'],45,['무료','12:30 시작'],rest='극장 옆 화장실'),
S('d2_lun','점심: 애미티 랜딩 (가볍게)','뜨거운 수프와 닭튀김으로 몸을 녹여요. 제대로 된 밥은 4시 해리포터 식당이에요.','U_AMI',['v_u_ww_u_ami'],38,['예약 없이'],meal='1인 약 ¥1,000~1,900',rest='식당 옆 화장실'),
S('d2_mk','닌텐도 월드 입장 · 마리오 카트','입장 13:50. 늦으면 못 들어가니 5분 전에 도착해요.','U_MK',['v_u_ami_u_nin','v_u_nin_u_mk'],37,['패스 13:50~14:20'],lock=816),
S('d2_dk','동키콩 (아들들) · 사진과 가게','패스 14:20. 부모님은 마리오, 피치와 사진을 찍고 별 스티커를 받아요.','U_DK',['v_u_mk_u_dk'],42,['패스 14:20~14:50','따로 놀기'],lock=860,rest='닌텐도 월드 안'),
S('d2_hp','해리포터 금지된 여행 · 성 걷기','아들들은 패스로 타고, 부모님은 성 안을 걸어요.','U_HP',['v_u_dk_u_hp'],25,['패스 사용','따로 놀기']),
S('d2_cre','마법 생물 만나기 (15:45)','마을에 니플러와 아기 용이 나와요. 10분이면 돼요.','U_VIL',['v_u_hp_u_vil'],10,['무료','15:45 시작'],arr=945),
S('d2_3b','늦은 점심: 쓰리 브룸스틱스','해리포터 식당에서 제대로 먹어요. 4시쯤에는 줄이 짧아요.','U_3B',['v_u_vil_u_3b'],38,['예약 없이','타베로그 3.49'],meal='1인 약 ¥2,600~3,500',rest='식당 자리'),
S('d2_frog','개구리 합창 (16:35)','학생들이 큰 개구리와 노래해요. 성과 마을 사이 무대예요.','U_FROG',['v_u_3b_u_frog'],10,['무료','16:35 시작']),
S('d2_lit','라이트 업 더 나이트 (17:30 야간 쇼)','30분 전에 자리를 잡아요. 1월 11일까지만 하는 쇼예요.','U_GRA',['v_u_frog_u_gra'],68,['무료','약 30분'],lock=1006,rest='스튜디오 스타즈 식당'),
S('d2_hd','할리우드 드림 (아들들) · 몬스터 쇼 (부모님)','아들들은 불 켜진 밤에 혼자 타기 줄로 타요. 부모님은 바로 옆 극장에 앉아 18시 15분 노래 쇼를 봐요.','U_HD',['v_u_gra_u_hd'],40,['혼자 타기 줄','따로 놀기'],rest='몬스터 쇼 극장'),
S('d2_hog','호그와트 빛 쇼 (약 10분)','성에 비추는 쇼. 한 번만 보고 나와요. 힘들면 빼고 바로 기념품 가게로 가요.','U_HP',['v_u_hd_u_hp'],11,['무료','건너뛰어도 됨']),
S('d2_gift','기념품 · 면세 접수','정문 옆 큰 가게 한 곳에서 몰아 사요.','U_GIFT',['v_u_hp_u_gift'],18,['여권 필요']),
S('d2_551','저녁: 551 돼지고기 만두 (포장)','USJ에서 역으로 가는 길에 있어요. 4개만 사서 숙소에서 먹어요.','H551',['v_u_gift_h551'],10,['4개 ¥1,000','포장만 돼요'],oh='Mo-Su 10:00-22:00'),
S('d2_home','JR → 이마미야역','유메사키선을 타고 니시쿠조에서 환상선으로 갈아타요.','IMA',['v_h551_uci','sak_uci_nkj','loop_nkj_ima'],0,['JR 1인 약 ¥200'],'train'),
S('d2_law','저녁: 로손 도시락 · 내일 아침거리','숙소에서 2분 거리예요. 내일 아침거리도 같이 사요.','LAW',['v_ima_law'],12,['24시간'],rest='로손 화장실'),
S('d2_bed','숙소에서 저녁','551 만두와 로손 도시락을 펼쳐 놓고 먹어요.','HOTEL',['v_law_hotel'],60,[],meal='1인 약 ¥1,200~1,500',rest='숙소')],'U_GATE')
for k in 'ABC':
  q=N[k]['days'][1];i=next(i for i,s in enumerate(q) if s['gid']=='d2_4d');q[i:]=D2()
  for x in('H551','LAW','U_NIN','U_DINO','U_WW','U_AMI','U_VIL','U_3B','U_FROG'):N[k]['places'][x]=pl[x]
  for x in('U_SAIDO','U_PSG','TAKOPA','U_JAWS'):N[k]['places'].pop(x,None)
old=N['A']['days'][2];cut=next(i for i,s in enumerate(old) if s['gid']=='d3_par');d3=copy.deepcopy(old[:cut])
d3=[x for x in d3 if x['gid'] not in('d3_boat','d3_tx','d3_lun')]
L_MEI=[
S('d3_tx','택시 → 농림회관','정문(오테몬)으로 나가며 큰 돌과 망루를 봐요. 큰길에 택시 타는 곳이 있어요.','NORIN',['n_mira_ote','vt_ote_norin'],0,['택시 1대 약 ¥1,300'],'bus'),
S('d3_nor','농림회관 (디자이너 편집숍)','1930년에 지은 건물이에요. 층마다 작은 편집숍이 있어요.','NORIN',[],20,['12:00~20:00쯤'],rest='건물 화장실'),
S('d3_cdg','꼼데가르송 · 베이프','한 매장 안에 둘이 같이 있어요. 여기서만 파는 협업 옷을 봐요.','CDG',['v_norin_cdg'],12,['11:00~20:00']),
S('d3_poke','다이마루 9층 포켓몬센터 DX (쇼핑 1)','점심보다 먼저 가요. 한정품은 오후에 다 팔려요. 부모님은 7층 카페나 9층 의자에서 쉬어요.','POKE_DX',['v_cdg_dai10'],45,['10:00~20:00','면세는 9층 창구'],rest='다이마루 7층 카페'),
S('d3_lun','점심: 후키누키 (장어덮밥)','포켓몬에서 엘리베이터로 한 층 위, 다이마루 10층이에요. 1923년에 문을 연 장어집이에요. 줄이 길면 4분 옆 메이지켄(3.49)으로 가요.','DAI10',[],50,['예약 없이','타베로그 3.47','전석 금연'],meal='1인 약 ¥2,600~4,000',oh='Mo-Su 11:00-22:00',rest='다이마루 10층')]
d3+=fin([
S('d3_ish','도요토미 석벽관 (천수각 표로 무료)','땅속에 400년 묻혀 있던 진짜 도요토미 시대 돌담이에요. 천수각보다 훨씬 한산해요.','ISHI',['n_cas_ishi'],12,['천수각 표로 무료'],oh='Mo-Su 09:00-18:00'),
S('d3_mir','미라이자 (기념품 · 피규어 뽑기)','천수각 앞 옛 군대 건물이에요. 오사카성 기념품은 여기서 한 번에 사요.','MIRAIZA',['n_ishi_mira'],28,['들어가기 무료'],oh='Mo-Su 09:00-17:30',rest='1층 화장실'),
*L_MEI,
S('d3_par','신사이바시 파르코 (쇼핑 2)','지하 1층 조던 → 1층 · 2층 옷 → 5층 · 6층 캐릭터. 부모님은 3층 케이크 카페.','PARCO',['v_dai10_parco'],70,['10:00~20:00','겨울 세일','면세는 가게마다'],rest='파르코 층마다'),
S('d3_ar1','상점가 위쪽 (쇼핑 3 · 신발)','오니츠카 → 나이키 → 뉴발란스 → V.A. 오사카 → 토미 → ABC마트. 끌리는 가게에 들어갈 15분이 들어 있어요.','ARCN',['v_parco_arcn'],55,['11:00~21:00','지붕 있음']),
S('d3_foot','빅스텝 3층 축구점 (쇼핑 4)','서일본에서 손꼽히게 큰 축구 전문점 키시스포. 부모님은 상점가 코메다 커피에서 쉬어요.','FOOT',['v_arcn_foot'],20,['11:00~20:00','면세 돼요','건너뛰어도 됨'],rest='빅스텝 화장실'),
S('d3_lv','미도스지 명품 거리 (루이비통 건물)','상점가로 돌아가는 길에 건물만 보고 지나가요.','LV',['v_foot_lv'],5,['무료']),
S('d3_arc','상점가 아래쪽 (쇼핑 5)','유니클로 · GU → 시플라 뽑기 → FR2 → 아디다스 → 아트모스. 끌리는 가게에 들어갈 15분이 들어 있어요.','ARCADE',['v_lv_arcade'],45,['11:00~20:00','지붕 있음']),
S('d3_gli','에비스바시 다리 · 글리코','다리 위 사진. 강가에는 새해 등불이 켜져 있어요. 사람이 많으면 바로 빠져요.','DOT',['v_arcade_dot'],15,['무료']),
S('d3_kus','도톤보리 간식 (게구이 · 타코야키 · 꼬치튀김)','넷이 한 가지씩 사서 나눠 먹어요. 저녁이 한 시간 뒤라 조금만 먹어요.','DARUMA',['v_dot_daruma'],20,['건너뛰어도 됨'],meal='1인 약 ¥800',oh='Mo-Su 11:00-22:30'),
S('d3_hoz','호젠지 요코초 (소원 비는 이끼 불상)','등이 켜진 골목. 불상에 물을 끼얹고 소원을 빌어요.','HOZENJI',['v_daruma_hozenji'],12,['무료']),
S('d3_eat','저녁: 아바라야 (회 · 튀김 · 도미 조림)','회와 초밥에 몰아서 먹는 저녁이에요. 40석에 방도 있어요. 꽉 찼으면 2분 옆 히데조 3.63으로 가요.','ABARA',['v_hozenji_abara'],75,['예약 없이','타베로그 3.58'],meal='1인 약 ¥4,000~6,000',oh='Mo-Sa 16:00-23:00',rest='가게 화장실'),
S('d3_don','돈키호테 난바 센니치마에점','저녁 집에서 3분. 도톤보리점보다 한산해요. 과자 · 약을 한 번에 사요.','MEGA_N',['v_abara_mega_n'],35,['09:00~04:00','면세 ¥5,000부터']),
S('d3_sev','세븐일레븐 난바 (내일 아침거리)','달걀 샌드위치, 연어 치즈 초밥, 간사이 한정 단팥죽을 사요. 6분이면 돼요.','SEV_N',['v_mega_n_sev'],6,['1/8 아침']),
S('d3_fam','패밀리마트 난바 (푸딩 · 오사카 양말)','파미치키와 수플레 푸딩을 사고, 오사카에서만 파는 양말을 봐요.','FAM_N',['v_sev_fam'],6,['양말 600엔']),
S('d3_home','택시 → 숙소','가게 앞 길에서 한 대. 14분이면 도착해요.','HOTEL',['vt_fam_n_hotel'],0,['택시 1대 약 ¥1,300'],'bus')],'CASTLE')
for s in d3:
  if s['gid']=='d3_cas':s['d']='엘리베이터는 5층까지. 계단으로 8층 전망대에 가서 내려오며 봐요.'
N['A']['days'][2]=d3
for k in 'ABC':
  N[k]['days'][0]=copy.deepcopy(d1);N[k]['places']['NAKAGO']=pl['NAKAGO'];N[k]['names']['d1']='고베 도착 → 신사이바시 초밥 → 숙소'
  [N[k]['places'].pop(x,None) for x in('HIZONO','NISHIYA','FUKU','AJINOYA','SOUL','IMAIYA')]
q=N['A']['days'][3];i=next(i for i,s in enumerate(q) if s['gid']=='d4_eat');assert i==len(q)-2
q[i:]=fin([
S('d4_eat','저녁: 미쓰루 (와규 야키니쿠)','도톤보리에서 자리가 가장 많은 고깃집이에요. 193석이라 예약 없이 가요. 전석 금연이에요.','MITSURU',['v_nmb_mitsuru'],75,['예약 없이','타베로그 3.40'],meal='1인 약 ¥4,400~5,500',oh='Mo-Su 11:00-25:00',rest='가게 화장실'),
S('d4_home','택시 → 숙소 · 짐 싸기','센니치마에 상점가를 4분 걸어 나와 큰길에서 한 대 잡아요. 캐리어를 오늘 다 싸 둬요.','HOTEL',['v_mitsuru_tx','vt_mitsuru_hotel'],0,['택시 1대 약 ¥1,600'],'bus')],'NMB')
for s in q:
  if s['gid']=='d4_t4':s['d']='미도스지선 3정거장. 북쪽 개찰구로 나가 도톤보리 쪽으로 걸어요.'
# 예약 없이 · 줄 없이: 점심은 니넨자카 끝 교토 비스트로, 간식은 가기젠 고다이지점
ix=lambda g:next(i for i,s in enumerate(q) if s['gid']==g)
a=ix('d4_lun');assert [x['gid'] for x in q[a:a+3]]==['d4_lun','d4_kas','d4_nin']
nin=q[a+2];nin.update(legs=['k8_kumonocha_ninen'],legs0=['k8_kumonocha_ninen'],pa0='KUMONOCHA',d='돌계단 골목이에요. 계단 옆 가사기야(단팥죽 3.62)는 자리가 보일 때만 들어가요.');nin['dw']=nin['dw0']=15
q[a:a+3]=[nin]+fin([S('d4_lun','점심: 교토 비스트로 (스테이크 · 햄버거)','니넨자카 끝, 파크 하얏트 호텔 1층이에요. 120석이라 예약 없이 앉아요.','KBIS',['k8_ninen_kbis'],50,['예약 없이','타베로그 3.44'],meal='1인 약 ¥3,000~4,400',oh='Mo-Su 11:30-20:00',rest='호텔 화장실')],'NINEN')
q[ix('d4_tow')].update(legs=['k8_kbis_yasakat'],legs0=['k8_kbis_yasakat'],pa0='KBIS')
i=ix('d4_ish');q[i:i]=fin([S('d4_kag','간식: 가기젠 고다이지점 (칡국수 · 단팥죽)','300년 된 과자집이에요. 늘 줄 서는 본점보다 한산해서 앉아서 쉬기 좋아요.','KAGI',['k8_yasui_kagi'],30,['예약 없이','타베로그 3.54','전석 금연'],meal='1인 약 ¥1,000~1,500',oh='Th-Tu 10:00-18:00',rest='가게 화장실')],'YASUI')
q[ix('d4_ish')].update(legs=['k8_kagi_ishibe'],legs0=['k8_kagi_ishibe'],pa0='KAGI')
for g_,m_ in(('d4_ysk',15),('d4_han',10),('d4_ebi',15),('d4_shi',10),('d4_gsj',10)):
  x=q[ix(g_)];x['dw']=x['dw0']=m_
# 1/8: 지온인 삼문 위층(2027-01-08~28 특별공개, 15시 30분까지 들어가기)을 낮에. 야사카탑은 니넨자카 앞으로, 네네노미치는 가는 길에 지나가요
def mv(g,legs,pa,dw,**kw):
  x=q[ix(g)];x.update(legs=legs,legs0=list(legs),pa0=pa,dw=dw,dw0=dw,**kw);return x
mv('d4_shop',['k8_kiyo_kumonocha'],'KIYO',25)
mv('d4_tow',['k8_kumo_tower'],'KUMONOCHA',8,d='산넨자카 아래에서 왼쪽 야사카도리로 내려가면 바로예요. 언덕 아래에서 위로 찍어요.')
mv('d4_nin',['k8_tower_ninen'],'YASAKA_T',12)
mv('d4_lun',['k8_ninen_kbis'],'NINEN',45)
mv('d4_chi',['k8_kbis_chion'],'KBIS',35,ti='지온인 삼문 위층 (겨울 특별공개)',d='돌 깔린 네네노미치를 걸어가요. 우리가 가는 날이 첫날이에요. 15시 30분까지 들어가요.',tags=['어른 800엔','1/8~1/28만'])
mv('d4_ken',['k8_chion_kennin'],'CHION',45)
mv('d4_yas',['k8_kennin_yasui'],'KENNIN',8)
mv('d4_ish',['k8_kagi_ishibe'],'KAGI',8,d='등이 켜진 골목이에요. 주민이 사는 곳이라 조용히 지나가요.')
mv('d4_ysk',['k8_ishibe_ysk'],'ISHIBE',15)
mv('d4_han',['k8_ysk_hanami'],'YSK',5)
mv('d4_gsj',q[ix('d4_gsj')]['legs'],q[ix('d4_gsj')].get('pa0'),5)
# 1/8 확정안(12/27, 사용자가 정함. 순서를 바꾸지 않아요): 겐닌지 → 점심 → 택시 → 청수사 → 내리막 → 야사카 신사 → 기온 → 가모강 → 교토 저녁 → 교바시 · 이마미야
def tr(g,ti,at,legs,pa,dw,d,tags,m='train',**k):
  q[ix(g)].update(ti=ti,at=at,legs=legs,legs0=list(legs),pa0=pa,dw=dw,dw0=dw,d=d,tags=tags,m=m,**k)
tr('d4_go','숙소 → 지하철 다이코쿠초역','DAI',['hotel_dai'],'HOTEL',3,'걸어서 12분이에요. 미도스지선 4번 승강장으로 내려가요.',[],'walk')
tr('d4_t1','미도스지선 → 요도야바시역','YDB',['mido_dai_ydb'],'DAI',6,'"梅田 · 新大阪" 방면. 네 정거장이에요. 게이한 표지를 따라가요.',['1인 약 ¥240'],lock=False)
tr('d4_t2','게이한 특급 → 기온시조역','GSJ',['keihan_ydb_gsj'],'YDB',4,'"出町柳"행 특급(特急)이에요. 처음 떠나는 역이라 앉아서 가요. 12분마다 와요. 48분 가요.',['1인 ¥490'])
i=ix('d4_lun');q[i]=fin([S('d4_lun','점심: 교료리 시구레 (정식)','11시부터 22시까지 쉬지 않고 열어요. 84석이라 예약 없이 가요. 전석 금연이에요.','SHIGURE',['k9_kennin_shigure'],66,['예약 없이','쉬는 시간 없음'],meal='1인 약 ¥3,000',rest='가게 화장실')],'KENNIN')[0]
tr('d4_tx','택시 → 청수사 아래 (고조자카)','GOJO_TX',['k9_shigure_tx','vt_shi_gojo'],'SHIGURE',3,'큰길에서 4명 한 대. 오르막을 안 걸으려고 타요.',['택시 1대 약 ¥1,000'],'bus')
mv('d4_ken',['k9_gsj_kennin'],'GSJ',52,rest='겐닌지 안 화장실')
mv('d4_kiyo',q[ix('d4_kiyo')]['legs'],'GOJO_TX',70)
mv('d4_shop',['k8_kiyo_kumonocha'],'KIYO',40,ti='산넨자카 기념품 · 당고 먹으며 쉬기',d='15분 구경하고, 후지나미에서 간장 당고를 먹으며 25분 쉬어요.')
mv('d4_tow',['k8_kumo_tower'],'KUMONOCHA',8)
mv('d4_nin',['k8_tower_ninen'],'YASAKA_T',12,d='돌계단 골목이에요. 계단을 천천히 내려가요.')
mv('d4_ish',['k8_ninen_ishibe'],'NINEN',5,d='검은 담장이 이어지는 돌길이에요. 사진은 찍지 않고 조용히 걷기만 해요.',tags=['촬영 금지'])
mv('d4_ysk',['k8_ishibe_ysk'],'ISHIBE',20,ti='야사카 신사 (등불)',d='해가 막 지는 시각이라 등불 무대가 가장 예뻐요.')
mv('d4_han',['k8_ysk_hanami'],'YSK',4,d='큰길만 걸어요. 옆 골목은 사유지라 들어가지도 찍지도 않아요.')
mv('d4_shi',['k9_tsu_tatsumi'],'TSUJIRI',8)
q+=fin([S('d4_tsu','사료 쓰지리 1층 (말차 기념품)','2층 찻집은 줄이 길어서 안 가요. 1층에서 과자와 테이크아웃만 사요.','TSUJIRI',['k9_hanami_tsu'],8,['1층만']),
S('d4_riv','가모강 강변 (시조오하시 야경)','다리 위에서 강가 불빛을 봐요. 오늘의 마지막 구경이에요.','KAMO',['k9_tatsumi_kamo'],8,['무료'])],'HANAMI')
q[ix('d4_riv')]['pa0']='TATSUMI'
q[ix('d4_eat')]=fin([S('d4_eat','저녁: 가쓰쿠라 시조테라마치점 (돈까스)','교토에서 시작한 돈까스집이에요. 예약을 아예 안 받아요. 밥, 양배추, 된장국은 더 줘요. 한국어 메뉴가 있어요.','KATSU',['k9_kamo_katsu'],60,['예약 없이','한국어 메뉴'],meal='1인 약 ¥1,700~2,500',oh='Mo-Su 11:00-21:00',rest='가게 화장실')],'KAMO')[0]
tr('d4_gsj','걸어서 → 기온시조역','GSJ',['k9_katsu_gsj'],'KATSU',5,'19시 38분 특급을 타요. 화장실을 다녀와요.',['19:38 특급'],'walk')
tr('d4_t3','게이한 특급 → 교바시역','KYB',['keihan_gsj_kyb'],'GSJ',8,'"淀屋橋"행 특급이에요. 19시 38분, 놓치면 19시 50분이에요.',['1인 ¥480'],lock=True,lockT=1178,t0='19:38')
tr('d4_t4','JR 환상선 → 이마미야역','IMA',['loop_kyb_ima'],'KYB',3,'쓰루하시 · 덴노지 방면. 아홉 정거장이에요. 보통 열차를 타요.',['1인 약 ¥200'])
tr('d4_home','걸어서 → 숙소 · 짐 싸기','HOTEL',['ima_hotel'],'IMA',0,'걸어서 4분이에요. 내일 6시 55분 택시 2대 예약을 꼭 확인해요.',['내일 06:55 택시 2대'],'walk')
O4='d4_out d4_go d4_t1 d4_t2 d4_ken d4_lun d4_tx d4_kiyo d4_shop d4_tow d4_nin d4_ish d4_ysk d4_han d4_tsu d4_shi d4_riv d4_eat d4_gsj d4_t3 d4_t4 d4_home'.split()
assert set(O4)|{'d4_nen','d4_chi','d4_kag','d4_yas','d4_ebi'}=={s['gid'] for s in q},set(O4)^{s['gid'] for s in q};q[:]=[q[ix(g)] for g in O4]
# 1/7 확정안(12/28, 사용자가 정함): 농림회관 · 꼼데 · 베이프 · 빅스텝을 빼고, 돈키는 도톤보리 미도스지점, 저녁은 도톤보리 안
D3={x['gid']:x for x in d3}
def u3(g,legs=None,pa=None,dw=None,**k):
  x=D3[g]
  if legs is not None:x.update(legs=legs,legs0=list(legs),pa0=pa)
  if dw is not None:x.update(dw=dw,dw0=dw)
  x.update(k);return x
u3('d3_tx',['n_mira_ote','vt_ote_dai'],'MIRAIZA',0,ti='택시 → 다이마루 신사이바시',at='POKE_DX',d='정문(오테몬)으로 나가며 큰 돌과 망루를 봐요. 큰길에 택시 타는 곳이 있어요.',tags=['택시 1대 약 ¥1,300'])
u3('d3_poke',[],'POKE_DX',45)
u3('d3_ar1',dw=50,ti='상점가 위쪽 (쇼핑 3 · 신발)')
u3('d3_lv',['v_arcn_lv'],'ARCN',15,ti='루이비통 미도스지 (들어가서 구경)',d='흰 돛 모양 건물이에요. 줄이 있으면 사진만 찍고 지나가요.',tags=['구경만 해도 돼요'])
u3('d3_arc',dw=30,ti='상점가 아래쪽 (쇼핑 4)')
u3('d3_kus',dw=20,d='넷이 한 가지씩 사서 나눠 먹어요. 저녁이 곧이라 조금만 먹어요.')
E3=fin([S('d3_don','돈키호테 도톤보리 미도스지점','6층까지 있고 도톤보리 관람차 있는 가게보다 덜 붐벼요. 밤 7시부터 붐비니 저녁 먹기 전에 사요.','DONK',['v_arcade_donk'],40,['24시간','면세 ¥5,000부터']),
S('d3_eat','저녁: 우오신 (큰 초밥 · 참치)','생선이 밥을 다 덮는 큰 초밥집이에요. 돌아가는 초밥이 아니라 시키면 쥐어 줘요. QR로 주문하고 한국어가 나와요.','UOSHIN',['v_hozenji_uoshin'],65,['예약 없이','한국어 주문'],meal='1인 약 ¥2,200~4,000',oh='Mo-Su 11:30-23:00',rest='가게 화장실'),
S('d3_fam','패밀리마트 도톤보리 (내일 아침 · 푸딩 · 양말)','저녁집에서 2~3분, 다루마 옆이에요. 내일 아침거리와 오사카에서만 파는 양말을 사요.','FAM_D',['v_uoshin_famd'],10,['24시간','양말 600엔'])],'ARCADE')
D3.update({x['gid']:x for x in E3})
u3('d3_gli',['v_donk_dot'],'DONK',15)
u3('d3_home',['v_famd_tx','vt_dot_tx_hotel'],'FAM_D',0,d='도톤보리 길을 서쪽으로 4분 걸으면 다리 옆에 택시 타는 곳이 있어요. 13분이면 도착해요.')
d3[:]=[D3[g] for g in 'd3_go d3_t1 d3_cas d3_ish d3_mir d3_tx d3_poke d3_lun d3_par d3_ar1 d3_lv d3_arc d3_don d3_gli d3_kus d3_hoz d3_eat d3_fam d3_home'.split()]
N['A']['days'][2]=d3
use={s['at'] for s in d3 if s.get('at')}
for k in('ABARA','DAI10','PARCO','DARUMA','ISHI','MIRAIZA','ARCN','LV','DONK','UOSHIN','FAM_D'):N['A']['places'][k]=pl[k]
for k in('HIDEZO','NEWB','MEGA_N','SEV_N','FAM_N','NORIN','CDG','FOOT'):N['A']['places'].pop(k,None)
for k in('LODGE','KOSHI','CRUISE','BIGSTEP','ORANGE','SANKAKU','USAMI','IMAI','MEIJI'):N['A']['places'].pop(k,None)
for k in('MEGA_D',):
  if not any(s.get('at')==k for d in N['A']['days'] for s in d):N['A']['places'].pop(k,None)
# 고르기
alt3b=fin([
S('d3b_eat','저녁: 스시 히데조 (초밥 · 참치 · 회)','한 줄로 앉는 22석이에요. 모둠회와 참치부터 시켜요.','HIDEZO',['v_hozenji_hidezo'],65,['예약 없이','타베로그 3.63'],meal='1인 약 ¥3,000~4,000',oh='Th-Tu 16:00-23:00',rest='가게 화장실'),
S('d3_don','돈키호테 난바 센니치마에점','저녁 집에서 2분. 과자 · 약을 한 번에 사요. 새벽 4시까지 열어요.','MEGA_N',['v_hidezo_mega_n'],35,['09:00~04:00','면세 ¥5,000부터']),
S('d3_sev','세븐일레븐 난바 (내일 아침거리)','달걀 샌드위치, 연어 치즈 초밥, 간사이 한정 단팥죽을 사요. 6분이면 돼요.','SEV_N',['v_mega_n_sev'],6,['1/8 아침']),
S('d3_fam','패밀리마트 난바 (푸딩 · 오사카 양말)','파미치키와 수플레 푸딩을 사고, 오사카에서만 파는 양말을 봐요.','FAM_N',['v_sev_fam'],6,['양말 600엔']),
S('d3_home','택시 → 숙소','가게 앞 길에서 한 대. 14분이면 도착해요.','HOTEL',['vt_fam_n_hotel'],0,['택시 1대 약 ¥1,300'],'bus')],'HOZENJI')
P3=['저녁: 아바라야','돈키호테 난바','세븐일레븐 난바','패밀리마트 난바','택시 → 숙소']
PAR=next(x for x in d3 if x['gid']=='d3_par');PKM=next(x for x in d3 if x['gid']=='d3_poke')
altT=fin([
S('d3b_lun','점심: 뉴베이브 (돈까스)','농림회관에서 3분이에요. 2층이고 19석이에요. 목요일은 20시까지 쉬지 않고 열어요.','NEWB',['v_norin_newb'],45,['예약 없이','타베로그 3.60','전석 금연'],meal='1인 약 ¥2,000~3,000',oh='Mo-Tu,Th-Su 11:00-20:00',rest='가게 화장실'),
S('d3_cdg','꼼데가르송 · 베이프','한 매장 안에 둘이 같이 있어요. 여기서만 파는 협업 옷을 봐요.','CDG',['v_newb_cdg'],12,['11:00~20:00']),
S('d3_poke',PKM['ti'],'한정품은 오후에 다 팔리니 여기부터 가요. 부모님은 7층 카페나 9층 의자에서 쉬어요.','POKE_DX',['v_cdg_dai10'],45,PKM['tags'],rest='다이마루 7층 카페'),
S('d3_par',PAR['ti'],PAR['d'],'PARCO',['v_dai10_parco'],70,PAR['tags'],rest='파르코 층마다')],'NORIN')
DEC=[]
_OLD=[{"id":"d3lun","day":"d3","q":"1/7 점심, 장어로 할까 돈까스로 할까?","why":"둘 다 걷는 길에 있고 예약 없이 가요. 누르면 뒤 시간까지 다시 계산해요.","opts":[
 {"k":"a","nm":"후키누키 (장어덮밥)","rec":1,"fx":["1인 2,600엔부터","50석","타베로그 3.47"],"sum":"포켓몬센터에서 엘리베이터로 한 층 위예요. 밥 위에 구운 장어를 올린 덮밥이에요.","ops":[]},
 {"k":"b","nm":"뉴베이브 (돈까스)","fx":["1인 2천 엔대","19석","타베로그 3.60"],"sum":"농림회관에서 3분이에요. 점심은 예약으로 거의 차서 못 앉을 수 있어요. 안심 정식이 2,420엔이에요.","ops":[{"park":{"ti":["꼼데가르송","다이마루 9층 포켓몬센터","점심: 후키누키","신사이바시 파르코"]}},{"ins":{"after":["농림회관 (디자이너"],"steps":altT}}]}]},
 {"id":"d3din","day":"d3","q":"1/7 저녁, 어느 초밥집으로 갈까?","why":"두 집은 걸어서 2분 거리예요. 한 집이 꽉 찼으면 다른 집으로 가요.","opts":[
 {"k":"a","nm":"아바라야 (회 · 튀김 · 도미 조림)","rec":1,"fx":["1인 4~6천 엔","40석 · 방 있음","타베로그 3.58"],"sum":"회 모둠, 튀김, 도미 조림, 고등어 초밥을 시켜 나눠 먹어요. 전석 금연이고 카드가 돼요.","ops":[]},
 {"k":"b","nm":"스시 히데조 (초밥 · 회)","fx":["1인 3천 엔대","22석","타베로그 3.63"],"sum":"점수는 조금 더 높지만 한 줄로 앉는 22석이라 넷이 못 앉을 수 있어요. 모둠회와 참치부터 시켜요.","ops":[{"park":{"ti":P3}},{"ins":{"after":["호젠지 요코초"],"steps":alt3b}}]}]}]
for k in('SHIGURE','SHI_TX','TSUJIRI','KAMO','KATSU'):N['A']['places'][k]=pl[k]
for k in('AKOYA','KBIS','KAGI','CHION','ITO','MITSURU','EBISU_K','YASUI'):N['A']['places'].pop(k,None)
for q in N.values():
  q['places']={k:v for k,v in q['places'].items() if v};q['places']['NMB']=[28,335,'난바역 북쪽 개찰구']
X['dec']={k:{a:b for a,b in (X['dec'].get(k) or {}).items() if a not in('d1din','d4din','d3lun')} for k in 'ABC'};[X['dec']['A'].pop(k,None) for k in('d3din','d3lun')]
for k in 'ABC':X['park'].setdefault(k,{});X['park'][k]['d1']=[]
X['park']['A']['d3']=[];X['park']['A']['d4']=[]
for k in N:
  for x in N[k]['days'][4]:
    if x.get('gid')=='d5_fly':x['dw']=x['dw0']=190 # 14:10 버스에 맞춤
json.dump(DEC,open('/home/claude/v42/dec43.json','w'),ensure_ascii=False)
# 전철 시각: 이마미야역은 낮에 15분마다 한 대뿐이라 열차에 맞춰 나가요 (평일 시각표, 2026-10-03 개정분을 12/23에 확인)
TT=dict(d1_term=dict(d='BRT B3를 타요. 1시간 30분 걸려서 12시 20분에 닿아요. 놓치면 11시 15분 버스예요.',lock=True,lockT=650,t0='10:50',dw=230,dw0=230),
 d2_t1=dict(d='니시쿠조·오사카 방면 승강장. 4정거장이에요. 9시 32분 열차예요. 놓치면 9시 47분이에요.'),
 d3_go=dict(d='9시 25분 출발. 9시 37분 열차를 타요. 여권을 꼭 챙겨요(쇼핑 면세).',lockT=565),
 d3_t1=dict(d='덴노지·쓰루하시 방면. 갈아타지 않아요. 9시 37분 열차예요. 놓치면 9시 49분이에요.',lock=True,lockT=577),
 d4_out=dict(ti='아침 먹고 10:00 출발',lockT=600,t0='10:00'),
 d4_t2=dict(lock=True,lockT=636,t0='10:36'))
for q in N.values():
  for d in q['days']:
    for s in d:
      if s.get('gid') in TT:s.update(TT[s['gid']])
json.dump(dict(N=N,X=X),open('/home/claude/v42/plans43.json','w'),ensure_ascii=False)
f=lambda m:f'{int(m//60):02}:{int(m%60):02}'
for k in 'A':
  for i in(0,1,2,3):
    pr=None;w=0
    for s in N[k]['days'][i]:
      tr=sum(lm(l) for l in s.get('legs') or [] if l in L);w+=sum(L[l]['len'] for l in s.get('legs') or [] if l in L and L[l]['m']=='walk')
      lk=s.get('lockT') if s.get('lock') else None;t=max(pr,lk) if pr is not None and lk is not None else lk if pr is None and lk is not None else pr if pr is not None else 480
      print(k,i+1,f(t),'→',f(t+tr),'+%d'%round(s.get('dw') or 0),s['ti'][:32],('여유 %d'%(lk-pr) if lk is not None and pr is not None else ''),'!! 늦음' if pr is not None and lk is not None and pr>lk+1 else '');pr=t+tr+(s.get('dw') or 0)
    print('   걷기',round(w/1000,1),'km')
