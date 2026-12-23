# 글을 통째로 받아 사진 이름 · 설명 · 주소를 모은다 (ml/*.html). 설명이 있어야 무엇을 찍은 것인지 확실하다
import json,time,urllib.parse,os,sys,re,html
sys.path.insert(0,'/tmp/ph')
import ml
A='ユニバーサル・スタジオ・ジャパン 大阪城公園 道頓堀 京都ゑびす神社 十日戎 法善寺 大丸心斎橋店 御堂筋 豊國神社_(大阪市) くいだおれ なんばグランド花月 京都タワー 円山公園_(京都府) かに道楽 金龍ラーメン 大阪農林会館 心斎橋筋商店街 心斎橋パルコ アメリカ村 関西国際空港 神戸空港 清州国際空港 南海50000系電車 戎橋 知恩院 八坂神社 建仁寺 高台寺 通天閣 新世界_(大阪) 黒門市場 あべのハルカス 梅田スカイビル 鹿苑寺 嵐山 伏見稲荷大社 錦市場 海遊館 奈良公園'.split()
cl=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',s))).strip()
def items(a):
  h=open(f'/tmp/ph/ml/{a}.html',encoding='utf8').read();o=[];seen=set()
  for m in re.finditer(r'<(figure|li class="gallerybox"|span)[^>]*typeof="mw:File[^"]*"[^>]*>.*?</(?:figure|span)>|<li class="gallerybox".*?</li>',h,re.S):
    s=m.group(0);t=re.search(r'resource="\./(?:ファイル|File|画像):([^"]+)"',s);u=re.search(r'<img[^>]* src="([^"]+)"',s)
    if not t or not u:continue
    n=urllib.parse.unquote(html.unescape(t.group(1)))
    if n in seen or not re.search(r'\.jpe?g$',n,re.I):continue
    c=re.search(r'<figcaption[^>]*>(.*?)</figcaption>',s,re.S) or re.search(r'<div class="gallerytext"[^>]*>(.*?)</div>',s,re.S);al=re.search(r' alt="([^"]*)"',s)
    seen.add(n);o.append((n,cl(c.group(1)) if c else (html.unescape(al.group(1)) if al else ''),'https:'+html.unescape(u.group(1)).split('?')[0]))
  return o
if __name__=='__main__':
  for a in A:
    f=f'/tmp/ph/ml/{a}.html'
    if os.path.exists(f):continue
    t=time.time();b=ml.get('https://ja.wikipedia.org/api/rest_v1/page/html/'+urllib.parse.quote(a,safe=''))
    if b:open(f,'wb').write(b);print(a,len(items(a)),round(time.time()-t),'초',flush=True)
    else:print(a,'없음',flush=True)
    time.sleep(2)
  print('끝',flush=True)
