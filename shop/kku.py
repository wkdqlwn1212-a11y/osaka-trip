# 사진이나 공식 쪽이 없는 물건 → 가격닷컴 찾기 쪽(사진과 일본 값이 나와요). 이름이 맞는 것만
import json,re,sys,importlib.util,unicodedata,urllib.parse
sp=importlib.util.spec_from_file_location('kk','/tmp/ag2/drug_work/kk.py');kk=importlib.util.module_from_spec(sp);sp.loader.exec_module(kk)
g=json.load(open('/home/claude/osaka-trip/plan/data/guide.json'));px=g['px'];Q={}
nz=lambda s:re.sub(r'[\s　・･\-‐－ー~〜！!？?（）()\[\]【】「」『』、。,．.×＆&／/＋+]','',unicodedata.normalize('NFKC',s).lower())
SK=re.compile(r'情熱価格|セブンプレミアム|７Ｐ|７プレミアム|コンビニエンスウェア|監修|ドン・キホーテ|おにぎり|大阪バナナ|ヒップケア|割れせんプレミアム|&nd by|みそ汁|抹茶 粉末|紅茶$')
for s in g['pr']:
    if s.get('gp'):continue
    for q in s['g']:
        for v in q['v']:
            x=px.get(v[0]) or [0,0,'','']
            if (x[0] and not(len(x)>5 and x[5])) or x[3] or SK.search(v[2]):continue
            Q[v[2]]=v[1]
ALT={'森永 ミルクキャラメル あまおう苺':'森永 ミルクキャラメル あまおう','森永 塩キャラメル 箱':'森永 塩キャラメル','カルビー かっぱえびせん マヨネーーーズ味':'かっぱえびせん マヨネーズ','有楽 ブラックサンダーインフィニティシュガーミルク':'ブラックサンダー インフィニティ','バンダイ ちいかわ ヤーッ！！グミ':'ちいかわ ヤーッ グミ','バンダイ ピクミン たべられるぅ～グミ':'ピクミン グミ','カルビー じゃがいも スナック':'カルビー ポテト スナック'}
out={}
print(len(Q))
for ja,n in Q.items():
    q=ALT.get(ja) or re.sub(r'\s*\d+(?:\.\d+)?\s*(?:g|mL|ml|枚|包|錠|粒|個|袋|本|ｍｌ).*$','',unicodedata.normalize('NFKC',ja)).strip()
    it=kk.items(kk.get(q))
    T=[t for t in re.split(r'[\s　]+',unicodedata.normalize('NFKC',q)) if len(t)>1];hit=0
    for nm,p,_ in it[:12]:
        z=nz(nm);hit+=sum(nz(t) in z for t in T)>=max(1,round(len(T)*.6))
    ok=hit>=2
    if ok:out[ja]='https://search.kakaku.com/'+urllib.parse.quote(q)+'/'
    print('O' if ok else 'X',n,'|',q,'|',len(it),hit,'|',it[0][0][:50] if it else '',flush=True)
json.dump(out,open('/tmp/e/kku.json','w'),ensure_ascii=False,indent=0);print('끝',len(out))
