import sys,os,glob
from PIL import Image,ImageDraw,ImageFont,ImageOps
out=sys.argv[1];F=sys.argv[2:]
W=200;H=226;n=9
ft=ImageFont.truetype(next(f for f in glob.glob('/usr/share/fonts/**/*.tt*',recursive=True) if 'DejaVuSans.ttf' in f),13)
R=(len(F)+n-1)//n;S=Image.new('RGB',(W*n,H*R),'white');d=ImageDraw.Draw(S)
for i,f in enumerate(F):
    im=ImageOps.exif_transpose(Image.open(f)).convert('RGB');im.thumbnail((W-6,H-26));x=i%n*W;y=i//n*H
    S.paste(im,(x+(W-im.width)//2,y+(H-22-im.height)//2));d.text((x+4,y+H-20),os.path.basename(f)[:-4],fill='black',font=ft)
S.save(out,quality=86);print(S.size)
