# 가격닷컴 검색: 이름과 값만 짧게
import sys,re,subprocess,urllib.parse,html,time,statistics,os,hashlib
D='/tmp/ag2/drug_work/dl/'
def get(q):
    f=D+'kk_'+hashlib.md5(q.encode()).hexdigest()[:10]+'.html'
    if not os.path.exists(f):
        time.sleep(1.1)
        c=subprocess.run(['curl','-sS','-m','30','-o',f,'-w','%{http_code}','https://search.kakaku.com/'+urllib.parse.quote(q)+'/'],capture_output=True,text=True).stdout
        if c!='200':
            print('HTTP',c,q)
            if os.path.exists(f):os.remove(f)
            return ''
    return open(f,'rb').read().decode('cp932','ignore')
def items(t):
    out=[]
    for b in re.split(r'(?=<div class="c-list1_cell p-resultItem)',t)[1:]:
        n=re.search(r'<p class="p-item_name">(.*?)</p>',b,re.S)
        p=re.findall(r'p-item_priceNum[^>]*>([\d,]+)',b)
        if not n or not p:continue
        nm=html.unescape(re.sub(r'<[^>]+>','',n.group(1))).strip();nm=re.sub(r'\s+',' ',nm)
        sh=re.search(r'p-resultItem_quote.*?</div>',b,re.S);sh=re.sub(r'<[^>]+>|\s+',' ',sh.group(0)) if sh else ''
        out.append((nm,[int(x.replace(',','')) for x in p[:3]],re.sub(r'\s+',' ',html.unescape(sh))[-40:]))
    return out
if __name__=='__main__':
    n=int(os.environ.get('N','8'))
    for q in sys.argv[1:]:
        t=get(q);it=items(t)
        print('##',q,len(it))
        for nm,p,s in it[:n]:print('  ',nm[:62],p,s)
