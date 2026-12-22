# 고른 그림만: mont2.py 폴더 줄당 너비 이름...
import sys
from PIL import Image,ImageDraw
d,per,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);N=sys.argv[4:]
I=[Image.open(f'{d}/{f}.png').convert('RGB') for f in N];h=int(I[0].height*w/I[0].width);R=(len(I)+per-1)//per
o=Image.new('RGB',(per*(w+6),R*(h+22)),'#444');D=ImageDraw.Draw(o)
for i,im in enumerate(I):
  x=(i%per)*(w+6);y=(i//per)*(h+22);o.paste(im.resize((w,h),Image.LANCZOS),(x,y+18));D.text((x+3,y+3),N[i],fill='#fff')
o.save('/tmp/m.png');print(o.size)
