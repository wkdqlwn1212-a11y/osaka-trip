import sys;sys.path.insert(0,'/tmp/ph')
import cat,time
for c in open('/tmp/ph/catq.txt').read().split('\n'):
  if not c:continue
  t=time.time();r=cat.members(c);print(c,'|','없음' if r is None else (sum(x.startswith('Category:') for x in r),sum(x.startswith('File:') for x in r)),round(time.time()-t),'초',flush=True);time.sleep(1)
print('끝',flush=True)
