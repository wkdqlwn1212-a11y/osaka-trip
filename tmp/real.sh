S=$1; timeout 116 python3 -u /tmp/real.py "$@" 2>&1 | grep -v "agent-proxy\|local:443\|README\|^$" | cut -c1-260
python3 - $S <<'P'
import sys,glob
from PIL import Image
w,h=map(int,sys.argv[1].split('x'));F=sorted(glob.glob('/tmp/dn/[0-9]*.png'))
for k in range(0,len(F),5):
  S=Image.new('RGB',(5*(w+10),h+10),'#888')
  for i,f in enumerate(F[k:k+5]):S.paste(Image.open(f).convert('RGB').resize((w,h)),(i*(w+10),5))
  S.save(f'/tmp/dn/m{k//5}.png')
print(len(F),'장')
P
