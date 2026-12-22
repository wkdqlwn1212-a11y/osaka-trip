# 여러 그림을 한 장에: mont.py 폴더 시작 개수 줄당 너비 → /tmp/m.png
import sys,glob
from PIL import Image,ImageDraw
d,a,n,per,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
F=sorted(glob.glob(d+'/*.png'))[a:a+n];I=[Image.open(f).convert('RGB') for f in F]
h=int(I[0].height*w/I[0].width);R=(len(I)+per-1)//per
o=Image.new('RGB',(per*(w+6),R*(h+22)),'#444');D=ImageDraw.Draw(o)
for i,im in enumerate(I):
  x=(i%per)*(w+6);y=(i//per)*(h+22);o.paste(im.resize((w,h),Image.LANCZOS),(x,y+18));D.text((x+3,y+3),F[i].split('/')[-1][:-4],fill='#fff')
o.save('/tmp/m.png');print(len(F),o.size)
