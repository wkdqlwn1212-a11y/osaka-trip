# 도우미들이 모은 물건 → goods.txt (묶음 이름을 짧게, 위치 열쇠, 표시)
import json,re,sys,os
O='/tmp/ag2/out/';RT=8.3
def load(f):
    p=O+f+'.json'
    if not os.path.exists(p):return []
    s=open(p).read()
    try:d=json.loads(s)
    except Exception:
        d=[]
        for l in s.split('\n'):
            l=l.strip().rstrip(',')
            if l.startswith('{'):
                try:d.append(json.loads(l))
                except Exception as e:print('줄 못 읽음',f,l[:60])
    if isinstance(d,dict):d=d.get('items',[])
    return [x for x in d if isinstance(x,dict) and x.get('name')]
PL=[('포켓몬센터','dai'),('닌텐도 월드','uni'),('1UP','uni'),('마리오 모터스','uni'),('해리포터','uhp'),('쥬라기','umi'),('시네마 4-D','uhw'),('정문 안','unt'),('비벌리힐스','uhw'),('스누피 스튜디오','unt'),('난바 파크스','yak'),('난바파크스','yak'),('파르코','par'),('다이마루','dai'),('농림회관','nor'),('빌리스','nor'),('쿼츠','nor'),('꼼데','nor'),('미나미센바','nor'),('패시네이트','big'),('시플라','arc'),('빅스텝','big'),('오사카성','cas'),('천수각','cas'),('미라이자','cas'),('혼진','cas'),('시노비야','cas'),('가이요도','cas'),('도톤보리','dot'),('에비스바시','dot'),('호젠지','dot'),('돈키','nmb'),('이치비리안','dot'),('간사이공항','kix'),('1터미널','kix'),('유니클로','arc'),('지유','arc'),('상점가','arc'),('청수','kiy san'),('산넨','san'),('니넨','san'),('비탈길','san'),('시치미야','san'),('고다이지','san'),('기온','ysk'),('하나미코지','ysk'),('지온인','chi'),('후루몬젠','chi'),('겐닌지','ken'),('켄닌지','ken'),('야사카','ysk'),('551','dot')]
def wh(t):
    t=t or ''
    if '빌리스 미나미센바' in t:return '빌리스 미나미센바 (꼼데에서 3분)'
    if '패트릭 라보' in t:return '패트릭 라보: 쿼츠 신사이바시 4층 (꼼데에서 1분)'
    if '플레이 박스' in t:return '난바 파크스 2층 플레이 박스'
    if '포터 익스체인지' in t:return '신사이바시 파르코 1층 포터 익스체인지'
    t=t.replace('다이마루 신사이바시 남관','다이마루 남관').replace('신사이바시 상점가 유니클로 · 지유 건물','상점가 유니클로 · 지유 건물')
    t=re.sub(r', 10~20시$|, 12~20시$','',t)
    t=re.sub(r'\((?:[^()]*?\d{1,2}(?::\d\d)?\s*[~–-]\s*\d{1,2}(?::\d\d)?\s*시?[^()]*?)\)','',t or '')
    t=re.sub(r'\((?:신사이바시역 북서쪽|화요일 쉼|목 쉼|21시까지)[^()]*\)','',t)
    P=[p.strip() for p in re.split(r'\s*·\s*(?![^(]*\))|\s*/\s*',t) if p.strip()]
    return ' · '.join(P[:2])
def keys(x):
    k=[];w_=x.get('where','')
    if '빌리스 미나미센바' in w_ or '패트릭 라보' in w_:return 'nor'
    if '포터 익스체인지' in w_:return 'par'
    for a,b in PL:
        if a in x.get('where',''):
            for c in b.split():
                if c not in k:k.append(c)
    if '일정 밖' in x.get('route',''):k=[]
    return ' '.join(k)
def mm(x):
    """값 차이는 초록 글씨로 따로 보여 주니 메모에서 같은 말을 빼요"""
    t=str(x.get('memo') or '')
    if not(x.get('yen') and x.get('krw')):return t
    P=[p.strip() for p in re.split(r'(?<=[요다]) ?\.\s*|(?<=[요다])\.\s*',t) if p.strip()]
    if len(P)==1:P=[p.strip() for p in t.split('. ') if p.strip()]
    K=[p for p in P if not re.search(r'(\d만|\d천 원|\d%|절반|3분의 1).*(싸요|값|안 돼요)|^절반 값$|한국의 (절반|3분의)|^한국보다 .*싸요',p) or re.search('세일|정가',p)]
    return '. '.join(p.rstrip('.') for p in K)
def gain(x):
    y,w=x.get('yen') or 0,x.get('krw') or 0
    if isinstance(w,str):return None
    return (w-y*RT)/w if y and w else None
def place(f,x):
    """칸, 묶음"""
    c=x.get('cat','');w=x.get('who','');n=x['name'];r=gain(x);t=n+' '+x.get('memo','')
    if x.get('to'):return tuple(x['to'])
    if '사지 마세요' in n:return 'H','안 사도 돼요'
    if '사지 않' in c or (r is not None and r<.05 and f in('shoes','wear')):return('H' if f=='shoes' else 'W'),'안 사도 돼요'
    if f=='shoes':
        if not re.search('[mb]',w):return'H','편한 신발'
        if re.search('빌리스 한정|일본 한정|가게에서만|한정색',t):return'H','한정판'
        if r is not None:return'H','한국보다 싸요'
        return'H','일본 신발'
    if f=='wear':
        if c in('가방','지갑'):return'O','가방 · 지갑'
        if c in('모자','양말','목도리'):return'O','모자 · 양말'
        if c in('배지','열쇠고리','팔찌'):return'O','쇠 장식'
        if c in('문구','시계','생활','안경'):return'O','문구 · 시계'
        if c in('겉옷','가디건','후드'):return'W','겉옷 · 후드'
        if c=='바지':return'W','바지'
        return'W','티 · 니트'
    if f=='parents':
        k='M' if 'e' in w else 'P'
        if c=='술':return'P','술'
        if c in('플리츠 플리즈',):return'M','주름 옷'
        if c in('바오바오','가벼운 가방','양산·우산'):return'M','가방 · 양산'
        if c=='옴므 플리세':return'P','옷'
        if c=='옷':return k,'따뜻한 옷'if k=='M' else'옷'
        if c in('화장품',):return'M','화장품'
        if c in('부엌','차','향'):return'M','차 · 향 · 부엌'
        if c in('모자·장갑','지갑·벨트','양말','손톱깎이·면도기','신발'):return('P','모자 · 지갑') if 'a' in w else('M','모자 · 신발')
        return k,c
    if f=='spots':
        return'T',{'신사이바시':'캐릭터 가게','간사이공항':'공항','청수사 길':'청수사 길','기온·지온인':'기온','도톤보리·난바':'도톤보리','일정 밖(좋은 것)':'일정 밖'}.get(c,c)
    return'T',c
ORD=dict(H=['한정판','조던','한국보다 싸요','일본 신발','편한 신발','안 사도 돼요'],W=['겉옷 · 후드','티 · 니트','바지','안 사도 돼요'],O=['가방 · 지갑','모자 · 양말','쇠 장식','문구 · 시계'],M=['주름 옷','가방 · 양산','따뜻한 옷','화장품','차 · 향 · 부엌','모자 · 신발'],P=['옷','모자 · 지갑','술'],T=['유니버설','오사카성','캐릭터 가게','도톤보리','청수사 길','기온','공항','일정 밖'])
GH={'H조던':'파르코 지하 1층이 조던 전문 매장이에요. 인기 신발을 예고 없이 다시 풀 때가 있으니 파르코에서 여기부터 봐요','H안 사도 돼요':'한국과 값이 비슷하거나 한국이 더 싸요','W안 사도 돼요':'같은 품번이 한국이 더 싸요','P술':'한 사람 2리터, 400달러까지예요. 병은 옷으로 싸서 부치는 짐에 넣어요','T공항':'출국 심사 뒤에 있는 가게예요','T청수사 길':'1월 8일에 내려오면서 봐요','T캐릭터 가게':'1월 7일 낮, 신사이바시예요'}
# 손으로 고친 것: 이름 → 바꿀 것 (None 이면 빼요)
OV={}
if os.path.exists('/tmp/e/ov.py'):exec(open('/tmp/e/ov.py').read())
def build():
    R={}
    seen=set()
    for f in('shoes','wear','parents','spots','mine'):
        for x in load(f):
            v=OV.get(x['name'],{})
            if v is None:continue
            x={**x,**v};k,g=v.get('to') or place(f,x)
            key=(k,x['ja']);
            if key in seen:continue
            seen.add(key);R.setdefault(k,{}).setdefault(g,[]).append((f,x))
    return R
def main(out):
    R=build();o='';cl=lambda t:re.sub(r'\s*\|\s*',' / ',str(t or '')).replace('\n',' ').strip()
    for k in'HWOMPT':
        if k not in R:continue
        o+=f'= {k}\n';gs=sorted(R[k],key=lambda g:ORD[k].index(g) if g in ORD[k] else 99)
        for g in gs:
            if g not in ORD[k]:print('묶음 순서 없음',k,g)
            o+=f"- {g}{' | '+GH[k+g] if k+g in GH else ''}\n"
            for f,x in R[k][g]:
                w=x.get('who','');fl=('*' if x.get('star') else '')+('m' if 'm' in w and k in'HWOT' else '')+('b' if 'b' in w and k in'HWOT' else '')+('p' if k in'TH' and re.search('[ea]',w) else '')
                at=wh(x.get('where'));at=('일정 밖 · ' if '일정 밖' in x.get('route','') and not re.search('빌리스|패트릭|포터 익스체인지',at) and '일정 밖' not in at else '')+at
                u=x.get('url') or next((q for q in(x.get('src') or []) if re.match(r'https?://[^/]+/.+',q) and not re.search(r'/about|store-info|shoplist|/access',q)),'')
                if not re.match(r'https?://',u or '') or 'youtube' in u or 'ssfshop' in u:u=''
                o+=' | '.join([cl(x['name']),cl(x['ja']),str(int(x.get('yen') or 0)),'-' if x.get('no') else str(int(x.get('krw') or 0)),fl,cl(mm(x)),cl(at),x.get('pl') if x.get('pl') is not None else keys(x),u])+'\n'
    open(out,'w').write(o)
    print({k:{g:len(v) for g,v in G.items()} for k,G in R.items()})
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else '/tmp/e/goods_auto.txt')
