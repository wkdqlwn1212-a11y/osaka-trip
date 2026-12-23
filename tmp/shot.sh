# shot.sh WxH js... → /tmp/dn/mN.png (다섯 장씩)
S=$1; rm -f /tmp/dn/*.png; timeout 116 python3 -u /tmp/dn.py "$@" > /tmp/dn.out 2>&1; grep -v "\[\]$\|agent-proxy\|local:443\|README\|^$" /tmp/dn.out | cut -c1-260
python3 - $S <<'P'
import sys,glob
from PIL import Image
w,h=map(int,sys.argv[1].split('x'));F=sorted(glob.glob('/tmp/dn/[0-9]*.png'))
n=5 if w<500 else 2
for k in range(0,len(F),n):
  S=Image.new('RGB',(n*(w+10),h+10),'#888')
  for i,f in enumerate(F[k:k+n]):S.paste(Image.open(f).convert('RGB').resize((w,h)),(i*(w+10),5))
  S.save(f'/tmp/dn/m{k//n}.png')
print(len(F),'장')
P
