# 우리가 서 있는 자리에서 걸어서 몇 분인지 (70m = 1분)
import json,rt3
G=rt3.G('os_*');P3=json.load(open('pl3.json'))
A={'정류장(1/5)':(193.2,-547),'롯지 앞(1/7 점심)':tuple(P3['LODGE'][:2]),'다이마루(1/7)':(70.5,-332.9)}
C={'니시야 본점':(225,-415),'이마이야':tuple(P3['IMAIYA'][:2]),'규탄 요시지 우나기다니점':(417,-488),'부타야 아오이(샤부샤부)':(237,-242),'스시 하세가와':(237,-252),'규진(스키야키)':(440,-262),'모리모토(중식)':(207,-350),'뉴베이브(돈카츠)':(205,-800),'우사미테이 마쓰바야(우동)':(212,-884),'카도야 크리스타점':(462,-590),'하시모토야(카레)':(560,-905)}
o={}
for a,p in A.items():
  for c,q in C.items():
    try:r=G.path([p,q]);d=r['len'] if isinstance(r,dict) else r[0]
    except Exception as e:d=None;print('!',a,c,str(e)[:80])
    o.setdefault(c,{})[a]=d and (round(d),max(1,round(d/70)))
for c,v in o.items():print(c,v)
