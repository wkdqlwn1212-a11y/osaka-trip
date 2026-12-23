# 받은 목록에서 사진을 작게 받아 한 장에 늘어놓기: dl.py 글이름...
import json,os,re,sys,time,urllib.request,html
from PIL import Image,ImageDraw,ImageFont
UA='osaka-family-trip-map/1.0 (personal family trip page; https://github.com/wkdqlwn1212-a11y/osaka-trip)'
fn=ImageFont.truetype(next(f for f in('/usr/share/fonts/truetype/nanum/NanumGothic.ttf','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf') if os.path.exists(f)),13)
def key(t):return re.sub(r'\W+','_',t)[-60:]
def get(u,f):
  if os.path.exists(f):return 1
  for i in range(5):
    try:open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=30).read());time.sleep(.4);return 1
    except urllib.error.HTTPError as e:
      if e.code in(429,503):time.sleep(int(e.headers.get('retry-after') or 5)+1);continue
      return 0
    except Exception:time.sleep(2)
  return 0
def items(a):
  o=[]
  for x in json.load(open(f'/tmp/ph/ml/{a}.json'))['items']:
    t=x['title'].split(':',1)[1]
    if x.get('type')!='image' or not re.search(r'\.(jpe?g)$',t,re.I) or not x.get('srcset'):continue
    u='https:'+x['srcset'][0]['src'].split('?')[0];o.append((t,(x.get('caption') or {}).get('text','').strip(),u))
  return o
if __name__=='__main__':
  n=0
  for a in sys.argv[1:]:
    L=items(a);K=[]
    for t,c,u in L:
      f='/tmp/ph/c/'+key(t)+'.jpg'
      if get(re.sub(r'/\d+px-','/330px-',u),f) or get(u,f):K.append((t,c,f))
    w=8;h=(len(K)+w-1)//w;S=Image.new('RGB',(w*232,max(1,h)*206+22),'#222');d=ImageDraw.Draw(S);d.text((4,3),a+f' {len(K)}',fill='#fd6',font=fn)
    for i,(t,c,f) in enumerate(K):
      try:im=Image.open(f).convert('RGB')
      except Exception:continue
      im.thumbnail((228,160));x,y=(i%w)*232,(i//w)*206+22;S.paste(im,(x,y));d.text((x+2,y+162),f'{i} '+t[:30],fill='#fff',font=fn);d.text((x+2,y+180),c[:32],fill='#9cf',font=fn)
    S.save(f'/tmp/ph/s_{a}.png');print(a,len(K))
