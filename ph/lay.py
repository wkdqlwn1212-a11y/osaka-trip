# 받은 후보를 늘어놓기: lay.py 낼파일 칸수 열쇠...
import sys,json
from PIL import Image,ImageDraw,ImageFont,ImageOps
fn=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',14)
M=json.load(open('/tmp/ph/pick.json'));w=int(sys.argv[2]);L=sys.argv[3:] or list(M);h=(len(L)+w-1)//w;W=1860//w;H=int(W*.68)
S=Image.new('RGB',(w*W,h*(H+22)),'#222');d=ImageDraw.Draw(S)
for i,k in enumerate(L):
  im=ImageOps.exif_transpose(Image.open(f'/tmp/ph/p/{k}.jpg')).convert('RGB');s0=im.size;im.thumbnail((W-4,H));x,y=(i%w)*W,(i//w)*(H+22);S.paste(im,(x,y));d.text((x+3,y+H+1),f'{k} {s0[0]}x{s0[1]} {M[k]["cap"][:14]}',fill='#fff',font=fn)
S.save(sys.argv[1]);print(S.size)
