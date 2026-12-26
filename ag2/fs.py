# 원본에서 찾기: python3 /tmp/ag2/fs.py '정규식' [앞 글자] [뒤 글자] [줄 수]
import re,sys,os
q=re.compile(sys.argv[1]);b=int(sys.argv[2]) if len(sys.argv)>2 else 50;a=int(sys.argv[3]) if len(sys.argv)>3 else 100;n=int(sys.argv[4]) if len(sys.argv)>4 else 12;c=0
for f in('guide.py','live.py','pl1.py','pl2.py','pl3_.py','pl4.py','places.py','shop.py','zone_d.py','zone.py','brief.py','var.py','store44.py','goods.txt','prod_nm.txt','plan42.py','plan43.py','edit43.py'):
    p='/home/claude/v42/'+f
    if not os.path.exists(p):continue
    for i,l in enumerate(open(p,encoding='utf8'),1):
        for m in q.finditer(l):
            c+=1
            if c<=n:print(f'{f}:{i}:',l[max(0,m.start()-b):m.end()+a].strip())
print('모두',c)
