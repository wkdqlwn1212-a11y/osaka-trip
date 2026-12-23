# 공용 자료실 찾기: 한 번 물을 때 50장까지, 쓰는 조건과 찍은 사람까지 같이. 쉬라는 만큼 쉰다
import json,time,urllib.parse,urllib.request,urllib.error,os,sys,re,html
UA='osaka-family-trip-map/1.0 (personal family trip page; https://github.com/wkdqlwn1212-a11y/osaka-trip)'
O='/tmp/ph/sr';os.makedirs(O,exist_ok=True)
B='https://commons.wikimedia.org/w/api.php?'
IP=dict(prop='imageinfo',iiprop='url|extmetadata|size|mime|user',iiurlwidth='960',iiextmetadatafilter='LicenseShortName|Artist|LicenseUrl|ImageDescription|DateTimeOriginal',format='json',formatversion='2',maxlag='5')
def get(q,tag=''):
  u=B+urllib.parse.urlencode(q)
  for t in range(80):
    try:
      b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=40).read();j=json.loads(b)
      ec=j.get('error',{}).get('code')
      if ec:
        if t%6==0:print('  바쁨',tag,ec,flush=True)
        time.sleep(12);continue
      return j
    except urllib.error.HTTPError as e:
      if e.code in(429,503):
        w=int(e.headers.get('retry-after') or 10);print('  쉼',tag,w,flush=True) if t%10==0 else 0;time.sleep(min(90,max(3,w+1)));continue
      print('   ',e.code,tag,flush=True);return None
    except Exception as e:time.sleep(5)
  return None
def tx(s):return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',s or ''))).strip()
def rows(j):
  o=[]
  for p in (j or {}).get('query',{}).get('pages',[]):
    i=(p.get('imageinfo') or [{}])[0];m=i.get('extmetadata',{});g=lambda k:tx((m.get(k) or {}).get('value',''))
    o.append(dict(t=p['title'][5:],ix=p.get('index',0),w=i.get('width'),h=i.get('height'),mime=i.get('mime'),th=i.get('thumburl'),u=i.get('descriptionurl'),lic=g('LicenseShortName'),by=(g('Artist')[:120] or i.get('user','')),ds=g('ImageDescription')[:260],dt=g('DateTimeOriginal')[:20]))
  return sorted(o,key=lambda r:r['ix'])
def search(k,s,n=50):
  f=f'{O}/{k}.json'
  if os.path.exists(f):return json.load(open(f))
  t=time.time();j=get(dict(action='query',generator='search',gsrsearch=s+' filetype:bitmap',gsrnamespace='6',gsrlimit=str(n),**IP),k)
  if j is None:return None
  r=rows(j);json.dump(r,open(f,'w'),ensure_ascii=False,indent=0);print(k,len(r),round(time.time()-t),'초',flush=True);time.sleep(2);return r
def titles(L):
  o=[]
  for i in range(0,len(L),50):
    j=get(dict(action='query',titles='|'.join('File:'+t for t in L[i:i+50]),**IP),'조건');o+=rows(j)
  return o
Q=[
('usj','"Universal Studios Japan"'),
('usj2','intitle:"Flying Dinosaur" OR intitle:"Hollywood Dream" OR intitle:"Super Nintendo World" Japan'),
('rare_k','"青龍苑" OR "一念坂" OR "Ichinenzaka" OR "京都ゑびす神社" OR "恵美須神社 京都"'),
('rare_o','"刻印石" 大阪城 OR "豊臣石垣館" OR "自刃の地" 秀頼 OR "山里丸" OR "御座船" 大阪城'),
('dai','"Daimaru Shinsaibashi" OR "大丸心斎橋" OR "Shinsaibashi PARCO" OR "心斎橋パルコ" OR "大阪農林会館" OR "Osaka Norin Kaikan"'),
('kui','"Kuidaore Taro" OR "くいだおれ太郎" OR "Kinryu Ramen" Dotonbori OR "金龍ラーメン" OR "コナモンミュージアム" OR "浮世小路" 大阪'),
('ngk','"なんばグランド花月" OR "Namba Grand Kagetsu"'),
('ken2','"建仁寺" 庭 OR "Fujinraijin" OR "Wind God and Thunder God" Kennin-ji'),
('maru','"Maruyama Park" Kyoto OR "円山公園" 京都'),
('fuku','"福笹" OR "十日戎"'),
('kixt','"Kansai International Airport" Terminal 1 departure'),
('kobe','"Kobe Airport" terminal OR "神戸空港" ターミナル'),
('cjj','"Cheongju International Airport" OR "청주국제공항"'),
('rap','"Nankai 50000" Rapi:t'),
('lv','"Louis Vuitton" Shinsaibashi OR "御堂筋" 心斎橋'),
('ame','"三角公園" アメリカ村 OR "Amerikamura" OR "Big Step" Shinsaibashi'),
('ojp','"Osaka Castle" view from observation deck'),
('hoko','"豊國神社" 大阪 OR "Hokoku Shrine" Osaka'),
('benk','"弁慶" 清水寺 OR "Benkei" Kiyomizu OR "放生池" 清水寺 OR "随求堂" 清水寺'),
('kuro','"Kuromon Market" OR "黒門市場"'),
('haru','"Abeno Harukas" exterior'),
('ume','"Umeda Sky Building"'),
('kin','"Kinkaku-ji" pavilion pond'),
('ara','Arashiyama bamboo grove'),
('kobn','"Port of Kobe" night OR "Hanshin Expressway" Bayshore night'),
]
if __name__=='__main__':
  for k,s in Q:search(k,s)
  print('끝',flush=True)
