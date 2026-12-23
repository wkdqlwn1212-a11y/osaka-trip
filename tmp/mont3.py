import sys
from PIL import Image
o=sys.argv[1];F=sys.argv[2:];I=[Image.open(f).convert('RGB') for f in F];h=900;I=[i.resize((int(i.width*h/i.height),h)) for i in I];W=sum(i.width+10 for i in I);m=Image.new('RGB',(W,h),(120,120,120));x=0
for i in I:m.paste(i,(x,0));x+=i.width+10
m.save(o)
