import re,glob,hashlib,json
P='/home/claude/osaka-trip/plan/'
# 교토 쪽으로 넓힌 바탕(kbase.py)은 저장 판 번호에 안 넣어요: 이미 저장한 지도를 다시 받지 않게. 내용을 바꾸면 파일 이름(bk1 → bk2, n → n2)을 바꿔요
_k=json.load(open(P+'data/m2/bk1.json'));NK={'base.json','bk1.json',*(f'm{k}.json' for k in _k['mid']),*(f'm{k}n.json' for k in _k['re'])}
TV=hashlib.md5(''.join(f.split('/')[-1]+hashlib.md5(open(f,'rb').read()).hexdigest() for f in sorted(glob.glob(P+'data/m2/*.json')) if f.split('/')[-1] not in NK).encode()).hexdigest()[:8]
R=lambda f:open('/home/claude/v42/web/'+f).read()
h=f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>오사카 여행 지도</title>
<meta name="theme-color" content="#ffffff">
<meta name="color-scheme" content="light only">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<link rel="icon" href="img/map-180.png">
<link rel="manifest" href="map2d.webmanifest">
<link rel="apple-touch-icon" href="img/map-180.png">
<meta name="apple-mobile-web-app-title" content="오사카 지도">
<link rel="preload" href="data/m2/base.json" as="fetch" crossorigin="anonymous">
<style>
{R('page.css')}</style>
</head>
<body>
{R('icons.html')}
<div id="map" role="application" aria-label="여행 지도"><canvas id="cv"></canvas></div>
<div id="n3" hidden><canvas id="n3g"></canvas><canvas id="n3o"></canvas></div>
<div id="top"><div id="days" role="group" aria-label="날짜"><button data-all="1" aria-pressed="false"><b>전체</b>5일</button>{''.join(f'<button data-day="{i}" aria-pressed="false"><b>{a}</b>{b}</button>' for i,(a,b) in enumerate([('1/5','화'),('1/6','수'),('1/7','목'),('1/8','금'),('1/9','토')]))}</div><div id="ar" role="group" aria-label="동네" hidden></div></div>
<div id="ln" hidden></div><div id="pl" hidden></div><div id="g3" role="status" hidden></div>
<div id="b3" hidden><button data-n3="nup" id="cp3" aria-label="북쪽을 위로" aria-pressed="false"><svg viewBox="0 0 40 40" aria-hidden="true"><path d="M20 5l6.5 15h-13z" fill="#e0312b"/><path d="M20 35l6.5-15h-13z" fill="#9aa7b4"/></svg></button><button data-n3="all" aria-label="길 전체 보기" aria-pressed="false"><svg class="i"><use href="#i-wide"/></svg></button><button data-fmo="1" aria-label="가족에게 할 말"><svg class="i"><use href="#i-say"/></svg></button><button data-n3="ask" aria-label="도움"><svg class="i"><use href="#i-help"/></svg></button><button data-n3="me" class="me" aria-label="내 자리로"><svg class="i"><use href="#i-gps"/></svg></button></div>
<div id="nt3" role="status" hidden></div><div id="w3" hidden></div><div id="dm" hidden></div>
<button id="mini" aria-label="하루 전체 보기"><canvas></canvas></button>
<button id="cl" hidden></button>
<div id="fab"><button id="tbl" hidden>목록</button><button id="gp" aria-label="내 위치" aria-pressed="false"><svg class="i"><use href="#i-gps"/></svg></button><button id="zi" aria-label="크게"><span style="font-size:24px;line-height:1">+</span></button><button id="zo" aria-label="작게"><span style="font-size:24px;line-height:1">−</span></button></div>
<button id="back" hidden><svg class="i"><use href="#i-follow"/></svg>일정 위치로</button>
<div id="hd" hidden></div><div id="cap" hidden><button id="cpp"></button><span id="cpt" hidden></span><button id="cpg" aria-label="내 위치"><svg class="i"><use href="#i-gps"/></svg></button><button id="cpx" data-mp="1" aria-label="지도 크게"><svg class="i"><use href="#i-wide2"/></svg></button></div>
<div id="tip" hidden></div><div id="msg" role="status" hidden></div>
<section id="sh" aria-label="일정과 안내"><div id="gr"><i></i></div><div id="ph" hidden></div><div id="nv" hidden></div><div id="pk"></div><div id="p3" hidden></div><div id="ct" hidden></div></section>
<nav id="tb">{''.join(f'<button data-tab="{k}" aria-pressed="false"><svg class="i"><use href="#i-{i}"/></svg>{n}</button>' for k,i,n in [('now','now','지금'),('day','list','일정'),('place','find','찾기'),('help','help','도움')])}</nav>
<div id="big" hidden></div>
<script>
const TV='{TV}',AV='__AV__';
{R('map.js')}
{R('gm.js')}
{R('ui.js')}
{R('pg.js')}
{R('bu.js')}
{R('pk.js')}
{R('sp.js')}
{R('zn.js')}
{R('at.js')}
{R('n3.js')}
{R('live.js')}
{R('ui3.js')}
{R('bf.js')}
boot();
</script>
</body>
</html>
'''
V=hashlib.md5((h+''.join(hashlib.md5(open(P+'data/'+f,'rb').read()).hexdigest() for f in('hl.json','guide.json','turns.json','plans.json','routes.json','m2/base.json','ak.json'))).encode()).hexdigest()[:8]
open(P+'map2d.html','w').write(h.replace('__AV__',V))
open(P+'sw.js','w').write(R('sw.js').replace('__V__',V).replace('__TV__',TV))
json.dump(dict(name='오사카 여행 지도',short_name='오사카 지도',start_url='map2d.html',scope='./',display='standalone',background_color='#f4f1ea',theme_color='#ffffff',icons=[dict(src=f'img/map-{n}.png',sizes=f'{n}x{n}',type='image/png',purpose='any') for n in(180,512)],shortcuts=[dict(name=n,url='map2d.html#'+u,icons=[dict(src='img/map-180.png',sizes='180x180',type='image/png')]) for n,u in(('지금 할 일','now'),('일본어로 말하기','help/say'),('화장실 찾기','wc'),('숙소 주소','help/home'))]),open(P+'map2d.webmanifest','w'),ensure_ascii=False)
print('판',V,TV);print(len(h.encode())//1024,'KB')
