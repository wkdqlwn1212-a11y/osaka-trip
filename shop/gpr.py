# drug.json 의 한국 값 → gprice.json, 사진 도우미 → gphoto.json · gcred.json · img
import json,os,re,subprocess,shutil
O='/tmp/ag2/out/';V='/home/claude/v42/'
d=json.load(open(O+'drug.json')) if os.path.exists(O+'drug.json') else {}
names={}
for f in('prod_nm.txt','prod_cv.txt','prod_dk.txt'):
    for l in open(V+f):
        p=[x.strip() for x in l.split('|')]
        if len(p)>2:names[p[1]]=p
JN=json.load(open('/tmp/e/ja_new.json')) if os.path.exists('/tmp/e/ja_new.json') else {}
K={};miss=[]
for x in d.get('old',[])+d.get('new',[]):
    x['ja']=JN.get(x['ja'],x['ja'])
    if x['ja'] not in names:miss.append(x['ja']);continue
    if x.get('krw') or x.get('no'):K[x['ja']]=[int(x.get('krw') or 0),1 if x.get('no') else 0]
json.dump(K,open(V+'gprice.json','w'),ensure_ascii=False,indent=0)
print('한국 값',len(K),'이름 안 맞음',miss)
