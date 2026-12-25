# 사진 도우미 결과 → img/*.jpg, gcred.json, gphoto.json (ND 는 빼요)
import json,os,re,sys
from PIL import Image,ImageOps
O='/tmp/ag2/out/';V='/home/claude/v42/';IMG='/home/claude/osaka-trip/plan/img/';SRC='/tmp/ag2/ph/'
NO=set(open('/tmp/e/ph_no.txt').read().split()) if os.path.exists('/tmp/e/ph_no.txt') else set()
C={};M={};S={};sk=[]
DROP=set(l.strip() for l in open('/tmp/e/ph_drop.txt',encoding='utf8') if l.strip()) if os.path.exists('/tmp/e/ph_drop.txt') else set()
def lic(l):
    l=l.strip();m=re.match(r'CC (BY(?:-NC)?(?:-SA)?)[ -](\d\.\d)',l)
    return l,(m.group(1).lower(),m.group(2)) if m else None
P=[]
for f in('photoa','photob'):
    if not os.path.exists(O+f+'.json'):continue
    d=json.load(open(O+f+'.json'));P+=d if isinstance(d,list) else d.get('items',[])
for x in P:
    i=x['id']
    if 'ND' in x['l'] or i in NO:sk.append(i);continue
    s=SRC+i+'.jpg'
    if not os.path.exists(s) or not re.fullmatch(r'\w+',i):sk.append(i+'?');continue
    L,p=lic(x['l']);fl='flickr.com' in x['u']
    C[i]=[x['a'],p[0],p[1],x['u']] if fl and p else [x['a'],'퍼블릭 도메인' if re.search('public|PDM|퍼블릭',L,re.I) else 'CC0' if L.startswith('CC0') else L,'',x['u'],1]
    im=ImageOps.exif_transpose(Image.open(s)).convert('RGB')
    if max(im.size)>520:im.thumbnail((480,520),Image.LANCZOS)
    q=84
    while True:
        im.save(IMG+i+'.jpg',quality=q,progressive=True)
        if os.path.getsize(IMG+i+'.jpg')<=36000 or q<=52:break
        q-=5
    sm=set(x.get('sim') or [])
    for n in list(x.get('for',[]))+[q for q in sm if q not in x.get('for',[])]:
        if n in DROP:continue
        z=x.get('ok')!='딱 맞음' or n in sm
        if n not in M or (S.get(n) and not z):M[n]=i;S[n]=z
# 손으로 맞춘 것: 이름 = 사진 [~]
if os.path.exists('/tmp/e/phmap.txt'):
    for l in open('/tmp/e/phmap.txt'):
        if '=' not in l or l[0]=='#':continue
        a,b=[t.strip() for t in l.split('=',1)];sim=b.endswith('~');b=b.rstrip('~').strip()
        if b.split('@')[0] in C or os.path.exists(IMG+b.split('@')[0]+'.jpg'):M[a]=b;S[a]=sim
json.dump(C,open(V+'gcred.json','w'),ensure_ascii=False,indent=0)
json.dump({k:[v,1 if S.get(k) else 0] for k,v in M.items()},open(V+'gphoto.json','w'),ensure_ascii=False,indent=0)
print('사진',len(C),'이름',len(M),'뺀 것',sk)
