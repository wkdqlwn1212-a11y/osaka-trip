# 앱에 이미 있는지 찾기: python3 /tmp/ag2/ap.py '정규식' [최대 줄 수]
import json,re,sys
q=re.compile(sys.argv[1],re.I);n=int(sys.argv[2]) if len(sys.argv)>2 else 25;c=0;seen=set()
def w(o,p):
    global c
    if isinstance(o,dict):
        for k,v in o.items():w(v,p+'.'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o):w(v,p+f'[{i}]')
    elif isinstance(o,str):
        m=q.search(o)
        if m and o not in seen:
            seen.add(o);c+=1
            if c<=n:print(p[:46],'|',o[max(0,m.start()-110):m.end()+150].replace('\n',' '))
for f in('guide','plans'):
    w(json.load(open(f'/home/claude/osaka-trip/plan/data/{f}.json')),f)
print('모두',c)
