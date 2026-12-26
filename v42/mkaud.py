# 에이전트가 공식 누리집과 맞춰 본 결과(/tmp/ag2/r2/aud/out_*.json) → aud.json (store44.py 와 zone.py 가 읽어요)
import json,sys,re,collections
sys.path.insert(0,'/tmp/ag2')
from au import load
import glob,os
OLD=json.load(open('/tmp/ag2/r2/aud/old_guide.json'));P=OLD['st']['p'];ZN=OLD['zn']
F=dict(hours='t',where='w',text='o',n='n',ja='ja')
SKIP={'그라운드 와이','오차노코사이사이','미피 가게','시즈야 기온점 (빵)','시즈야 기온시조역점 (빵)','ABC마트 요도바시점','ABC마트 포르타점','ABC마트 이온몰점','아자리모치 만게쓰','호쿠사이 그래픽','빌리지 뱅가드'}
NO={('st.p[499]','hours')}  # 186번 쪽이 더 정확함
R=collections.OrderedDict();Z=[]
for f in sorted(glob.glob('/tmp/ag2/r2/aud/out_*.json')):
    for x in load(f):
        i=x.get('id','');s=x.get('s')
        if s=='맞음' and x.get('field')=='hours' and x.get('new') and not x.get('now') and re.match(r'st\.p\[\d+\]$',i):  # 비어 있던 시각 채우기
            p=P[int(re.findall(r'\d+',i)[0])]
            if p['n']==x['n'] and not p.get('t'):R.setdefault(i,dict(n=p['n'],xz=p.get('xz'),s={}))['s']['t']=x['new']
            continue
        if s not in('고침','없어짐','옮김') or x.get('n') in SKIP or (i,x.get('field')) in NO:continue
        m=re.match(r'st\.p\[(\d+)\]$',i)
        if m:
            p=P[int(m[1])]
            if p['n']!=x['n']:print('이름 다름',i,p['n'],x['n']);continue
            r=R.setdefault(i,dict(n=p['n'],xz=p.get('xz'),s={}))
            if s=='없어짐':r['x']=1;continue
            k=F.get(x.get('field'))
            if not k or not x.get('new'):print('모르는 칸',i,x.get('field'));continue
            r['s'][k]=x['new'];
            if x.get('src'):r['u']=x['src']
        else:
            m=re.match(r'zn\[(\d+)\]\.s\[(\d+)\]\.v\[(\d+)\]$',i)
            if not m:print('모르는 자리',i);continue
            v=ZN[int(m[1])]['s'][int(m[2])]['v'][int(m[3])]
            Z.append(dict(z=ZN[int(m[1])]['n'],n=v.get('n'),x=1 if s=='없어짐' else 0,f=x.get('field'),new=x.get('new'),now=x.get('now')))
# 두 담당이 같은 가게를 적었으면 하나로 (먼저 적은 쪽이 이겨요)
M=collections.OrderedDict()
for r in R.values():
    k=(r['n'],tuple(round(v) for v in (r.get('xz') or [])))
    if k in M:
        for a,b in r['s'].items():M[k]['s'].setdefault(a,b)
        if r.get('x'):M[k]['x']=1
    else:M[k]=r
R=M
# 없어졌을 가능성이 커서 지도에서 빼는 곳: 기온시조역 앞 패밀리마트(같은 번지에 우산 가게)
# 잉그니 · 서울마트 · 고다이마루 · 나카누키야 · 아트모스 핑크 · 코코카라파인(상점가 공식 지도에 없음), 아소코(옛 누리집이 남의 것이 됨)
for i in('st.p[339]','st.p[259]','st.p[271]','st.p[277]','st.p[291]','st.p[287]','st.p[349]','st.p[18]'):
    p=P[int(re.findall(r'\d+',i)[0])];M[(p['n'],tuple(round(v) for v in p['xz']))]=dict(n=p['n'],xz=p['xz'],s={},x=1)
XY=lambda n:next(p['xz'] for p in P if p['n']==n and p.get('xz') and p['c']=='ar')
mid=lambda a,b:[round((a[0]+b[0])/2,1),round((a[1]+b[1])/2,1)]
try:
    for r in R.values():
        if r['n'].startswith('안경시장'):r['s']['xz']=[133,-160]
        if r['n']=='챔피온':r['s']['xz']=[132.5,-238]
        if r['n']=='도키아 (시계 창고)':r['s']['xz']=[XY('호시노 커피')[0]+1,XY('호시노 커피')[1]]
        if r['n']=='뉴에라':r['s']['xz']=mid(XY('우지엔'),XY('나이키') if any(p['n']=='나이키' for p in P) else XY('우지엔'))
except StopIteration:print('자리 못 찾음')
json.dump(dict(st=list(R.values()),zn=Z),open('/home/claude/v42/aud.json','w'),ensure_ascii=False,indent=0)
print('장소',len(R),'동네',len(Z),[z['n'] for z in Z])
