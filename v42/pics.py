# 볼 곳 사진: 장소의 볼 것 줄을 펼치면 나오는 사진, 장소 표지, 점검표 사진
# 값은 '파일' 또는 '파일@세로자리(%)'. 세로 사진은 어디를 보일지 적어요. | 뒤는 사진 위에 쓰는 한마디
import json,os
IMG='/home/claude/osaka-trip/plan/img/'
IT=dict(
kix={'2층 역':'w_kix_sta@70','4층 출발':'w_kix_dep@60','체크인':'w_kix_chk@60','2층 새 면세':'w_kix_duty@60','탑승구':'w_kix_gate@60|1터미널 2층 탑승구'},
uso={'지구본':'w_usj_globe@76','시티워크':'r44_0'},
uhw={'세일러문':'w_usj_4d|영화관 겉모습','할리우드 드림':'w_usj_hd','할리우드 거리':'w_usj_holly@70'},
umi={'플라잉':'w_usj_fly3','쥬라기':'w_usj_jur@60','미니언 메이헴':'w_usj_mayhem|타기 전에 기다리는 방','미니언 광장':'w_usj_mpark'},
uni={'마리오 카트':'w_mk_1@45|쿠파 성 안에서 타요','동키콩':'w_usj_dk@22|동키콩 구역으로 들어가는 문','요시':'w_usj_yoshi|요시를 타고 내려다본 모습','별 찾기':'w_usj_nin5|5주년 장식을 한 입구'},
uhp={'금지된 여행':'r43_0|이 성 안에서 타요','성 걷기':'w_hp_2@45|성 안에 걸린 그림들','검은 호수':'w_hp_w10@52','올리밴더':'w_usj_oli','히포그리프 열차':'w_usj_hippo'},
unt={'라이트 업':'w_usj_ny|쇼를 하는 뉴욕 구역','호그와트 빛':'w_hp_night@45|밤의 성','죠스':'w_usj_amity@60|죠스를 타는 애미티 마을'},
cas={'아오야몬':'w_cas_aoya','극락교':'w_cas_gb1','히데요리 모자':'w_cas_st2@20','글자 새긴':'w_cas_koku@70','천수각':'r28_0','대포와 우물':'w_cas_can','도요토미 석벽관':'w_cas_sekiheki@70|오른쪽 낮은 건물이에요','미라이자':'r31_0','사쿠라몬 큰 돌':'w_cas_tako','다몬':'w_cas_ote|왼쪽 끝이 센간 망루, 가운데가 다몬 망루','오테몬 기둥':'w_cas_ote3|기둥은 이 문 안쪽에 있어요','8층':'w_cas_v8s@60|8층에서 본 남쪽','7층':'w_cas_in24@70|작은 무대에 사람이 비쳐 움직여요','호코쿠':'w_cas_hoko@60','황금배':'w_cas_g2@66','금 창고':'w_cas_kin@60','니시노마루':'c03_0'},
nor={'농림회관':'w_norin@35'},
dai={'건물 겉모습':'w_dai_main@55'},
arc={'상점가 지붕':'s01_0','미도스지':'w_mido_shin|11월 사진. 1월에는 잎이 없어요'},
big={'삼각공원':'w_sankaku@60'},
dot={'에비스바시':'w_dot_ebi3','글리코':'w_dot_ebi|새로 만들기 전 간판','강가 등불':'doton_0','움직이는 게':'w_dot_kani','구이다오레':'w_kui_night@15','용 간판':'w_kin_2@30','우키요':'w_dot_uki@25','물 끼얹는':'w_hoz_fudo@40','호젠지 요코초':'r14_0'},
nmb={'난바 그랜드':'w_ngk@60','도구야스지':'n02_1@40'},
kyo={'교토역':'w_kyo_atr','교토 타워':'w_kyo_tow@35'},
kiy={'인왕문':'w_kiy_nio','삼층탑':'kiyo_1','캄캄한 지하':'w_kiy_zg2@60|이 건물 아래를 걸어요','표 사는 곳':'w_kiy_tik@50','본당 무대':'w_kiy_dai|무대를 받치는 나무 기둥','오쿠노인':'w_kiy_oku2|오쿠노인에서 본 무대. 단풍철 사진','오토와 폭포':'w_kiy_oto','자안탑':'w_kiy_ko@32','연못에 비친':'w_kiy_p4@12'},
san={'산넨자카 계단':'w_san_3@60','야사카탑':'w_san_tou@40','야사카 고신도':'w_koshin@38','니넨자카':'k14_0@45'},
chi={'지온인 삼문':'w_chi_mon@40','위층 불상':'w_chi_bud@62|1800년대에 찍은 문 위층','천장의 용':'w_chi_bud@0|1800년대에 찍은 문 위층','본당':'w_chi_mie','마루야마':'w_maru@55|12월의 연못'},
ken={'풍신뇌신도':'w_ken_fuji','○△□':'w_ken_c2@65|네모난 우물, 둥근 이끼','조온테이':'w_ken_cho@60','방장 모래':'w_ken_dai@70','법당 쌍룡':'w_ken_hatto|천장 그림은 이 건물 안에 있어요','인연 끊는':'w_yas_ishi@70','이시베코지':'k05_1@30'},
ysk={'남쪽 정문':'w_ysk_minami@55','등불 무대':'k06_0','본전':'w_ysk_hon','미용수':'w_ysk_ut|이 사당 앞에 있어요','서쪽 붉은':'w_ysk_nishi@45','하나미코지':'w_hana'},
ebi={'축제 노점':'w_ebi_f1@60|오사카 이마미야 신사의 같은 축제','복 대나무':'w_ebi_sasa@35|오사카 이마미야 신사의 같은 축제','교토 에비스':'w_ebi_jin@45','시라카와':'k08_0'},
)
# 표지를 바꾸거나 새로 넣을 곳
CV={'cjj':'w_cjj_1@55','ukb':'w_ukb_t@45','rap':'w_rap_tr@45','kix':'w_kix_atr@55','uso':'w_usj_ent26','uhw':'w_usj_mel','umi':'w_usj_mpark','uni':'w_usj_nin2@30','unt':'w_usj_ny@40','nor':'w_norin@35','dai':'w_dai_main@40','par':'w_parco@48','big':'w_big@40','ken':'w_ken_san@40','chi':'w_chi_yoko'}
FM={'도톤보리 유람선':'w_dot_dou@62','신세카이':'w_shin_n@22|2019년 사진','아베노 하루카스':'w_f_haru@22','우메다 공중정원':'w_f_ume@24','구로몬':'w_kuro1@45','금각사':'w_f_kin@55','아라시야마':'w_f_ara@50','덴덴타운':'d03_1','해유관':'b01_0','나라 사슴':'a05_1@68','니시키':'k10_1','후시미':'k19_1','지유켄':'n04_0','오므라이스':'s04_0'}
def base(k):return k.split('|')[0].split('@')[0]
def cred():
  C={}
  for v in json.load(open('/home/claude/v42/photos.json')).values():
    for q in v:C[os.path.basename(q['f'])[:-4]]=[q['c'],q['l'],q.get('v',''),q.get('u','')]
  f='/home/claude/v42/cphotos.json'
  if os.path.exists(f):
    for k,q in json.load(open(f)).items():C[k]=[q['c'],q['l'],q.get('v',''),q['u'],1]
  return C
def out(o):
  use=set(o['pcr']);n=0;no=[]
  for p in o['pl']:
    if p['k'] in CV:
      if CV[p['k']]:p['ph']=CV[p['k']]
      else:p.pop('ph',None)
    if p.get('ph'):use.add(base(p['ph']))
    m=dict(IT.get(p['k'],{}))
    for g in p['T']['s']:
      for x in g.get('i',[]):
        x.pop('p',None)
        for a in list(m):
          if x['n'].startswith(a):x['p']=m.pop(a);use.add(base(x['p']));n+=1;break
        else:no.append(p['k']+' '+x['n'])
    assert not m,(p['k'],m)
  m=dict(FM)
  for s in o['fam']:
    for r in s['v']:
      for a in list(m):
        if r[0].startswith(a):r.append(m.pop(a));use.add(base(r[5]));break
  assert not m,m
  C=cred();miss=[f for f in use if f not in C or not os.path.exists(IMG+f+'.jpg')];assert not miss,miss
  o['pcr']={f:C[f] for f in sorted(use)}
  print('볼 것 사진',n,'없는 것',len(no));json.dump(no,open('/tmp/ph/no.json','w'),ensure_ascii=False)
