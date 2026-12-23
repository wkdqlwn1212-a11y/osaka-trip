# 글 하나에 들어간 사진 목록(설명까지)을 한 번에. 쉬라는 만큼 쉬면서 천천히
import json,time,urllib.parse,urllib.request,urllib.error,os,sys
UA='osaka-family-trip-map/1.0 (personal family trip page; https://github.com/wkdqlwn1212-a11y/osaka-trip)'
O='/tmp/ph/ml';os.makedirs(O,exist_ok=True)
A='大阪城 道頓堀 ユニバーサル・スタジオ・ジャパン 大阪城公園 円山公園_(京都府) 京都ゑびす神社 十日戎 法善寺 大丸心斎橋店 御堂筋 京都タワー なんばグランド花月 心斎橋筋商店街 戎橋 かに道楽 くいだおれ 金龍ラーメン 大阪農林会館 豊國神社_(大阪市) 関西国際空港 神戸空港 清州国際空港 南海50000系電車 心斎橋パルコ アメリカ村 高台寺 通天閣 新世界_(大阪) 黒門市場 あべのハルカス 梅田スカイビル 鹿苑寺 嵐山 伏見稲荷大社 錦市場 海遊館 奈良公園'.split()
def get(u):
  for t in range(60):
    try:return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=40).read()
    except urllib.error.HTTPError as e:
      if e.code in(429,503):
        w=max(4,int(e.headers.get('retry-after') or 10)+2);time.sleep(min(w,90));continue
      print('   ',e.code,u[-60:],flush=True);return None
    except Exception as e:time.sleep(6)
  return None
if __name__=='__main__':
  for a in A:
    f=O+'/'+a.replace('/','_')+'.json'
    if os.path.exists(f):continue
    t=time.time();b=get('https://ja.wikipedia.org/api/rest_v1/page/media-list/'+urllib.parse.quote(a,safe=''))
    if b:open(f,'wb').write(b);print(a,len(json.loads(b).get('items',[])),round(time.time()-t),'초',flush=True)
    else:print(a,'없음',flush=True)
    time.sleep(3)
  print('끝',flush=True)
