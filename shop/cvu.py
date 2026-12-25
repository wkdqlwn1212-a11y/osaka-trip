# 편의점 물건 → 공식 누리집 주소 (이름이 맞는 것만)
import json
R=json.load(open('/tmp/cvs/match.json'))
O={k:json.load(open(f'/tmp/cvs/{f}.json')) for k,f in(('S','sej'),('L','law'),('F','fam'))}
OK={('F','味付海苔 海老マヨネーズ'),('F','クリームたっぷり！ダブルシュー'),('F','ダブルクリームエクレア'),('F','紳士・婦人 発熱・保温インナー「REHEAT」'),('S','オハヨー ジャージー牛乳プリン'),('S','グリコ プッチンプリン')}
U={}
for r in R:
    b=r[6][0];k=(r[1],r[3])
    if b[0]>=.95 or k in OK:U[r[1]+'|'+r[3]]=O[r[1]][b[1]]['u']
json.dump(U,open('/home/claude/v42/cvurl.json','w'),ensure_ascii=False,indent=0);print('공식 주소',len(U))
