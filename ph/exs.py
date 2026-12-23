import sys
from PIL import Image,ImageDraw,ImageFont
fn=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
L=sys.argv[2:];w=5;h=(len(L)+w-1)//w;S=Image.new('RGB',(w*300,h*222),'#222');d=ImageDraw.Draw(S)
for i,k in enumerate(L):
  im=Image.open(f'/home/claude/osaka-trip/plan/img/{k}.jpg').convert('RGB');im.thumbnail((296,200));x,y=(i%w)*300,(i//w)*222;S.paste(im,(x,y));d.text((x+3,y+202),k,fill='#fff',font=fn)
S.save(sys.argv[1])
