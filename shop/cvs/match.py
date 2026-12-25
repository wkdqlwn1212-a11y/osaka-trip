import json,re,unicodedata,sys
O={k:json.load(open(f'/tmp/cvs/{f}.json')) for k,f in(('S','sej'),('L','law'),('F','fam'))}
def nz(s):
    s=unicodedata.normalize('NFKC',s).lower()
    s=re.sub(r'(おにぎり|ファミマル|セブンプレミアム|ゴールド|ウチカフェ|uchi ?café|uchi ?cafe|7プレミアム|まちかど厨房|ローソン)','',s)
    return re.sub(r'[\s　・･\-‐－ー~〜！!？?（）()\[\]【】「」『』、。,．.×x&＆/／]','',s)
def bg(s):return {s[i:i+2] for i in range(len(s)-1)} or {s}
def rows():
    st=None
    for f in('cv','nm'):
        for l in open(f'/home/claude/v42/prod_{f}.txt',encoding='utf8'):
            l=l.rstrip('\n')
            if l.startswith('@'):st=l[1];continue
            if not l or l[0]=='#':continue
            q=l.split('|')
            if len(q)<4:continue
            nm,ja,y,me=q[:4];fl=q[4] if len(q)>4 else '';sh=q[5] if len(q)>5 else (st if f=='cv' else 'SFL')
            yield f,st,nm,ja,int(re.sub(r'\D','',y) or 0),me,fl,sh
def best(ja,y,k):
    a=nz(ja);A=bg(a);B=[]
    for i,o in O[k].items():
        b=nz(o['n']);C=bg(b);j=len(A&C)/max(1,len(A|C));inc=len(A&C)/max(1,min(len(A),len(C)))
        s=j*.6+inc*.4+(.18 if abs(int(o['p'])-y)<=1 else (-.05 if y and o['p'] and abs(o['p']-y)/max(y,1)>.35 else 0))
        if a==b:s+=.5
        B.append((s,i,o))
    B.sort(key=lambda t:-t[0]);return B[:3]
if __name__=='__main__':
    R=[]
    for f,st,nm,ja,y,me,fl,sh in rows():
        for k in (sh if f=='nm' else st):
            if k not in O:continue
            b=best(ja,y,k)
            R.append((f,k,nm,ja,y,fl,[(round(s,2),i,o['n'],o['p'],o['l'],o['r'][:60]) for s,i,o in b]))
    json.dump(R,open('/tmp/cvs/match.json','w'),ensure_ascii=False)
    for k in 'SLF':
        q=[r for r in R if r[0]=='cv' and r[1]==k];print(k,len(q),'확실',sum(r[6][0][0]>=.95 for r in q),'애매',sum(.55<=r[6][0][0]<.95 for r in q),'없음',sum(r[6][0][0]<.55 for r in q))
