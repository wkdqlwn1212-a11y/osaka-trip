# 고른 사진을 앱 크기로 줄이고 찍은 사람 · 쓰는 조건을 적어 둔다 → plan/img/w_*.jpg, cphotos.json
import json,os,sys,re
from PIL import Image,ImageOps,ImageCms
import io
sys.path.insert(0,'/home/claude/v42')
M=json.load(open('/tmp/ph/pick.json'));L=json.load(open('/tmp/ph/lic.json'));O='/home/claude/osaka-trip/plan/img/'
f='/home/claude/v42/cphotos.json';C=json.load(open(f)) if os.path.exists(f) else {}
OKL=re.compile(r'^(CC BY(-SA)? [\d.]+|CC0|Public domain|CC BY-SA 1\.0|No restrictions|CC-BY-SA-3\.0.*)',re.I)
FIX={}
CROP={'chi_bud':(72,70,900,712),'shin_n':(0,0,922,1440)}
BY={'ken_fuji':'그림 다와라야 소타쓰','chi_bud':'구사카베 긴베이, 뉴욕 공공도서관','cas_st2':'Fg2','kix_chk':'Kirakirameister'}
def name(b):
  b=re.sub(r'^(by |User:|photo by )','',b.strip(),flags=re.I);b=re.sub(r'^(ja|日|en):','',b);b=re.sub(r'( from | at Japanese Wikipedia|~commonswiki).*$','',b);b=re.sub(r' jawp$','',b);b=re.sub(r',? Flickr user.*$','',b);b=re.sub(r'\s*\((talk|토론|talk ·.*?)\)','',b);return b[:44].strip()
def one(k):
  m=M[k];r=L[m['t'].replace('_',' ')];l=r['lic'];assert OKL.match(l),(k,l)
  by=BY.get(k) or name(r['by']) or FIX.get(k,'')
  assert by or l in('Public domain','CC0','No restrictions'),(k,'찍은 사람 없음')
  im=ImageOps.exif_transpose(Image.open(f'/tmp/ph/p/{k}.jpg'));icc=im.info.get('icc_profile')
  if icc:
    try:im=ImageCms.profileToProfile(im.convert('RGB'),ImageCms.ImageCmsProfile(io.BytesIO(icc)),ImageCms.createProfile('sRGB'))
    except Exception:pass
  im=im.convert('RGB');im=im.crop(CROP[k]) if k in CROP else im;im=ImageOps.autocontrast(im,cutoff=(0,1),preserve_tone=True).point(lambda v:int(255*(v/255)**.72)) if k=='chi_bud' else im;w,h=im.size;W=min(w,800 if w>=h else 620);im=im.resize((W,round(h*W/w)),Image.LANCZOS) if W<w else im
  im.save(O+'w_'+k+'.jpg',quality=74,progressive=True,optimize=False)
  C['w_'+k]=dict(f='img/w_'+k+'.jpg',c=by or '지은이 표시 없음',l={'Public domain':'퍼블릭 도메인','No restrictions':'퍼블릭 도메인'}.get(l,l),v='',u=r['u'],t=m['t'])
if __name__=='__main__':
  import pics
  use={pics.base(v)[2:] for d in[*pics.IT.values(),pics.CV,pics.FM] for v in d.values() if pics.base(v).startswith('w_')}
  for k in sorted(use):one(k)
  for k in list(C):
    if k[2:] not in use:
      C.pop(k)
      if os.path.exists(O+k+'.jpg'):os.remove(O+k+'.jpg')
  json.dump(C,open(f,'w'),ensure_ascii=False,indent=0)
  print(len(use),'장',sum(os.path.getsize(O+k+'.jpg') for k in C)//1024,'KB')
