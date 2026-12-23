# 갈래 하나 안의 갈래와 사진 이름: cat.py 갈래이름...
import sys,json,os;sys.path.insert(0,'/tmp/ph')
import sr
O='/tmp/ph/cat';os.makedirs(O,exist_ok=True)
def members(c):
  f=O+'/'+c.replace('/','_')+'.json'
  if os.path.exists(f):return json.load(open(f))
  j=sr.get(dict(action='query',list='categorymembers',cmtitle='Category:'+c,cmtype='subcat|file',cmlimit='500',format='json',formatversion='2'),c)
  if not j:return None
  r=[m['title'] for m in j.get('query',{}).get('categorymembers',[])];json.dump(r,open(f,'w'),ensure_ascii=False);return r
if __name__=='__main__':
  for c in sys.argv[1:]:
    r=members(c)
    if r is None:print('##',c,'없음',flush=True);continue
    s=[x[9:] for x in r if x.startswith('Category:')];p=[x[5:] for x in r if x.startswith('File:')];print('##',c,'갈래',len(s),'사진',len(p),flush=True);print('   갈래:',' | '.join(s)[:1800],flush=True);print('   사진:',' | '.join(p)[:int(os.environ.get('N','1500'))],flush=True)
