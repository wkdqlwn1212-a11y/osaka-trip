/* ===== 안내 화면: 살아 있는 지도 위에 표지판과 카드 =====
 하루를 카드로 늘어놓고(cdL) 손으로 넘겨요. 안내는 단추를 눌러야만 다음 카드로 가요. 위치가 "도착한 것 같다"고 하면 알려 주기만 해요(PP).
 VI  넘겨 보고 있는 카드 번호. 지금 카드를 보고 있으면 null
 위쪽 #ln 하루 노선도, #pl 표지판 / 아래 #p3 카드, #ct 펼친 내용 / 뒤 #n3 지도 */
let VI=null,OV3=0,NU3=0,ASK3=0,P3U=0,PP=null,PPN=null,PPT=null,PPD='',P3K='',P3L=0,PLK='',LNK='',SCK='',N3X=0,PLH=0,UT=0;
const on3=()=>tab==='now'&&!!LI&&!(PV&&!SIM)&&!!DY;
/* ---- 하루의 카드 ---- */
function cdL(){const L=lvL(),k=LI.d+'|'+L.map(a=>a.gid+a.lg.length).join();if(cdL.k===k)return cdL.v;const o=[{t:'pre',a:L[0]}];for(const a of L){sgs(a).forEach((s,j)=>o.push({t:'go',a,j,s}));if(atDo(a).length)o.push({t:'at',a})}o.push({t:'end',a:L[L.length-1]});cdL.k=k;return cdL.v=o}
const cdI=()=>{const L=cdL();if(LI.end)return L.length-1;if(LI.ph==='pre')return 0;const a=lvA(),i=L.findIndex(c=>c.a===a&&c.t===LI.ph&&(c.t!=='go'||c.j===LI.j));return i<0?Math.max(0,L.findIndex(c=>c.a===a)):i};
const vc3=()=>{const L=cdL(),n=cdI(),i=VI!=null&&VI<L.length?VI:n;return{...L[i],i,cur:i===n}};
/* 이 카드가 시작되는 시각(계획) */
const pt3=c=>{const a=c.a;if(c.t==='at')return a.ar;if(c.t==='go'){let m=a.st;const S=sgs(a);for(let j=0;j<c.j;j++)m+=S[j].min;return m}return c.t==='end'?a.en:a.st};
/* 지금이 아닌 카드는 그 카드가 지금인 것처럼 잠깐 바꿔서 그려요 */
function asIf(c,f){if(c.cur)return f();const r=LI,g=GPS;LI={...lvMk(r.d,c.a.gid,c.t==='end'?'at':c.t),j:c.j||0,end:c.t==='end'?1:0,dn:r.dn,sn:r.sn,ar:c.a.ar,t0:pt3(c),as:1};GPS=null;try{return f()}finally{LI=r;GPS=g}}
/* 자리마다 도착한 시각과 끝낸 할 일을 기억해서, 뒤로 갔다 와도 그대로예요 */
const mmS=()=>{if(LI.ph==='at'&&!LI.end)(LI.mm=LI.mm||{})[LI.g]=[LI.ar,LI.k,LI.ex||0]},mmR=()=>{const q=LI.mm&&LI.mm[LI.g];if(!q)return 0;LI.ar=q[0];LI.k=q[1];LI.ex=q[2];return 1};
function cdGo(i){ASK3=0;const L=cdL(),c=L[i];if(!c)return;const p=cdI();VI=null;PP=PPT=null;if(i===p){render();to3(1);return}lvSnap();mmS();const A=lvL(),q=A.indexOf(c.a);A.forEach((b,k)=>{if(k<q)LI.dn[b.gid]=1;else delete LI.dn[b.gid]});
 if(c.t==='end'){LI.dn[c.a.gid]=1;Object.assign(LI,{g:c.a.gid,ph:'at',end:1})}else{Object.assign(LI,lvZ(),{g:c.a.gid,ph:c.t,j:c.j||0});if(c.t==='at'&&!mmR()){const m=lvNow();LI.ar=!SIM&&m>=c.a.ar&&m<=c.a.ar+c.a.dw?c.a.ar:m}}
 if(SIM){SIM.pl=0;SIM.m=pt3(c)+(SIM.lt||0)-(c.t==='go'&&c.s.k!=='walk'?4:0);if(c.t==='at')LI.ar=LI.mm&&LI.mm[LI.g]?LI.ar:SIM.m;LI.t0=SIM.m}PN=null;ANS='';lvKeep();lvR();lvSay();simGo()}
/* ---- 위치가 알려 주는 것: 넘기지 않고 물어만 봐요 ---- */
function prop(key,t,b,run,say_){if(window.__auto){run();return}PPN={key,t,b,run,s:say_}}
function ppEnd(){const o=PP,n=PPN;PPN=null;if(n){n.t0=o&&o.key===n.key?o.t0:Date.now();PP=n;if(PPD!==n.key){PPD=n.key;tell(n.s||n.t)}}else if(o&&Date.now()-(o.t1||(o.t1=Date.now()))>5000)PP=null;if(n)n.t1=0;if((o&&o.key)!==(PP&&PP.key))up3(1)}
const ppGo=()=>{const p=PP||PPT;PP=PPT=null;VI=null;if(p)p.run()};
/* ---- 길에서 지금 자리 ---- */
const sg3=()=>LI&&LI.ph==='go'&&!LI.end&&!LI.tg?sgs(lvA())[LI.j]:null;
/* 화면에 놓을 내 자리: 길에서 가까우면 길 위에 딱 붙여요 */
const me3=()=>{const p=lvMe();if(!p)return null;const s=sg3();if(s&&(s.k==='walk'?LI.off<26+Math.min(30,(GPS.a||0)*.5):LI.b&&LI.off<220))return onP(s.S,LI.pr||0);return p};
/* 길이 나아가는 쪽 */
function rh3(s,d,f=20){const n=s.n,a=onP(s.S,clp(d,0,Math.max(0,n-3))),b=onP(s.S,clp(d+f,Math.min(3,n),n));return hyp(a,b)<.5?0:brg(a,b)}
const wr3=x=>((x%360)+540)%360-180;
/* 카메라가 볼 쪽: 나침반이 있으면 휴대폰이 향한 쪽, 없으면 길 쪽. 연습에서는 길 쪽을 보다가 휴대폰을 돌리면 돌린 만큼 같이 돌아요 */
let HB3=null,HT3=0;
function hd3(s){const r=rh3(s,LI.pr||0);if(HD==null)return r;if(!SIM)return HD;const n=performance.now(),dt=Math.min(.5,(n-HT3)/1000);HT3=n;if(HB3==null)HB3=HD;HB3+=wr3(HD-HB3)*(1-Math.exp(-dt/3.2));return r+clp(wr3(HD-HB3)*1.4,-170,170)}
/* ===== 걸음 ===== 위치가 잘 안 잡히는 상점가 지붕 밑에서도, 집에서 연습할 때도 걸음을 세어 앞으로 가요 */
const SD={on:0,g:9.8,v:0,up:0,t:0,c:0,n:0,ok:0};
function sdF(e){const a=e.accelerationIncludingGravity;if(!a||a.x==null)return;SD.ok=1;const m=Math.hypot(a.x,a.y,a.z),t=performance.now();SD.g+=(m-SD.g)*.04;SD.v+=(m-SD.g-SD.v)*.3;if(!SD.up&&SD.v>.62){SD.up=1;const d=t-SD.t;if(d>260){SD.c=d<1700?SD.c+1:1;SD.t=t;if(SD.c>=3)sd1(SD.c===3?3:1)}}else if(SD.up&&SD.v<.12)SD.up=0}
async function sn3(){let ok=1;const M=window.DeviceMotionEvent;if(!M)ok=0;else if(M.requestPermission)try{ok=(await M.requestPermission())==='granted'?1:0}catch(e){ok=0}cmpOn();if(ok&&!SD.on){SD.on=1;addEventListener('devicemotion',sdF)}return ok}
function sd1(n){SD.n+=n;const s=sg3();if(!s||LI.b||s.k!=='walk'||VI!=null)return;if(SIM){if(SIM.ft){SIM.pl=0;w3To((LI.pr||0)+n*2)}return}
 /* 실제: 위치가 3초 안에 잘 잡혔으면 위치를 믿고, 아니면 걸음으로 이어 가요 */
 if(!GPS||LI.off>40)return;const old=Date.now()-(GPS.at||0);if(old<2600&&(GPS.a||99)<22)return;LI.pr=Math.min(s.n,(LI.pr||0)+n*.64);LI.sd=(LI.sd||0)+n*.64;up3();mv3()}
/* ===== 연습에서 움직이기 ===== */
function w3To(d){const s=sg3();if(!SIM||!s)return;INT3=0;d=clp(d,0,s.n);const p=onP(s.S,d);GPS={...(GPS||{}),x:p[0],z:p[1],tx:p[0],tz:p[1],t1:0,a:6,h:null};SIM.m=(SIM.m0??SIM.m)+s.min*d/s.n;LI.pr=d;lvPos();up3();mv3();if(d>=s.n-.5&&SIM.pl){SIM.pl=0;w3r();if(AP)apStep()}}
function w3P(){const s=sg3();if(!SIM||!s)return;SIM.pl=SIM.pl?0:1;SIM.ft=0;w3r();if(!SIM.pl)return;if((LI.pr||0)>=s.n-1)LI.pr=0;let l=performance.now();const K=LI.g+LI.j,v=(s.k==='walk'?clp(s.n/8,14,60):s.n/7)*(window.__sx||1),f=n=>{if(!SIM||!SIM.pl||!LI||LI.g+LI.j!==K||LI.ph!=='go')return;const dt=Math.min(.1,(n-l)/1000);l=n;w3To((LI.pr||0)+v*dt);if(SIM&&SIM.pl)requestAnimationFrame(f)};requestAnimationFrame(f)}
/* 이어서 재생: 한 번 누르면 걷기 → 타기 → 할 일 → 다음 곳까지, 멈출 때까지 이어져요. 넘겨 본 카드는 그 카드만 한 번 움직여요 */
let AP=null,APW=0;function apStop(){if(!AP)return;clearTimeout(AP.t);AP=null;if(SIM)SIM.pl=0;w3r()}
function apGo(o){if(AP&&!o){apStop();return}if(!SIM||!LI)return;AP=o||{};apStep()}
function apStep(){if(!AP)return;clearTimeout(AP.t);if(!SIM||!LI||!on3()||MOB2()&&snap!=='peek'||document.hidden||LI.tg){apStop();return}w3r();const nx=(ms,c)=>{AP.t=setTimeout(()=>{if(!AP)return;lvDo(c);apStep()},ms/(window.__sx||1))};
 if(LI.end){apStop();return}if(LI.ph==='pre'){AP.one?apStop():nx(900,'start');return}if(LI.ph==='at'){if(AP.one){apStop();return}LI.k<atDo(lvA()).length?nx(1500,'ok'):nx(1200,'next');return}
 const s=sg3();if(!s){nx(300,'arr');return}if(s.k!=='walk'&&!LI.b){nx(AP.one?700:1300,'on');return}if((LI.pr||0)>=s.n-1){if(AP.one&&AP.mv){apStop();return}if(!AP.one){nx(600,s.k==='walk'?'arr':'off');return}}AP.mv=1;SIM.pl=0;w3P()}
/* ===== 표지판 ===== */
const AR3={s:'<path d="M32 60V22"/><path class="f" d="M32 3 52 29H12z"/>',l:'<path d="M46 60V36Q46 24 34 24H23"/><path class="f" d="M4 24 28 5v38z"/>',r:'<path d="M18 60V36q0-12 12-12h11"/><path class="f" d="M60 24 36 5v38z"/>',sl:'<path d="M44 60V42L25 23"/><path class="f" d="M9 7 38 11 13 36z"/>',sr:'<path d="M20 60V42L39 23"/><path class="f" d="M55 7 26 11 51 36z"/>',u:'<path d="M5 57h13V44h13V31h13V18h15"/>',b:'<path d="M46 60V26a14 14 0 0 0-28 0v10"/><path class="f" d="M18 60 2 36h32z"/>',e:'<circle cx="32" cy="32" r="23"/><circle class="f" cx="32" cy="32" r="10"/>',k:'<path d="m9 34 16 16 30-34"/>'};
const ar3=(k,d=0)=>`<svg class="a3" viewBox="0 0 64 64" aria-hidden="true"${d?` style="transform:rotate(${Math.round(d)}deg)"`:''}>${AR3[k]||AR3.s}</svg>`;
const br3=b=>`<svg class="a3" viewBox="0 0 64 64" aria-hidden="true" data-br="${Math.round(b/3)*3}">${AR3.s}</svg>`;
const brU=h=>{for(const e of document.querySelectorAll('#pl [data-br]'))e.style.transform=`rotate(${Math.round(wr3(+e.dataset.br-h))}deg)`};
const tk3=t=>/비스듬히 왼/.test(t[2])?'sl':/비스듬히 오/.test(t[2])?'sr':t[1];
const mm3=v=>v>=1000?`${(v/1000).toFixed(1)}<small>km</small>`:`${v<30?Math.max(1,Math.round(v)):Math.round(v/10)*10}<small>m</small>`;
/* 역 이름을 일본어로 */
const sj3=n=>{if(!BASE||!n)return'';const k=n.replace(/\(.*?\)|역$| [MK]\d+/g,'').replace(/^(난카이|JR|게이한) /,'').trim(),p=BASE.st.find(p=>p[0]===k);return p?p[4]:({'기온시조':'祇園四条','다마쓰쿠리':'玉造','모리노미야':'森ノ宮'}[k]||'')};
const JQ=/[ぁ-んァ-ヶ一-龥]/;
const dr3=(t,r)=>{if(r&&r.sg)return r.sg;const q=t&&/["“]([^"”]+)["”]/.exec(t.dir||'');if(q&&JQ.test(q[1]))return q[1];return r?r.ja+(/라피트/.test(t&&t.l||'')?' 行き':' 方面'):''};
const kd3=(t,g)=>!/^[A-Z]/.test(t.code||'')?'':t.code==='A'?'新快速':t.code==='KH'?'特急':t.code==='NK'?'特急':/M/.test(t.code)?'':'普通';
/* 전광판: 글자를 작은 점으로 찍어요 */
const LC3=document.createElement('canvas');
function led3(e,R){const W0=e.clientWidth||320,P=2.15,H0=17,cols=Math.floor(W0/P),rows=R.length*H0+3,dp=Math.min(devicePixelRatio||1,3);e.width=W0*dp;e.height=rows*P*dp;e.style.height=rows*P+'px';const x=LC3.getContext('2d',{willReadFrequently:true});LC3.width=cols;LC3.height=rows;x.fillStyle='#000';x.fillRect(0,0,cols,rows);x.textBaseline='middle';const F=`600 14px "Hiragino Sans","Hiragino Kaku Gothic ProN","Noto Sans JP","Noto Sans CJK JP",${FF}`;x.font=F;
 R.forEach((r,i)=>{const y=i*H0+H0/2+1.5;let l=3;for(const[t,c,al]of r){x.fillStyle=c;if(al==='r'){x.textAlign='right';x.fillText(t,cols-3,y);x.textAlign='left'}else{let q=t;while(q.length>1&&l+x.measureText(q).width>cols-3)q=q.slice(0,-1);x.fillText(q,l,y);l+=x.measureText(q).width+6}}});
 const D1=x.getImageData(0,0,cols,rows).data,g2=e.getContext('2d');g2.setTransform(dp,0,0,dp,0,0);g2.fillStyle='#12161a';g2.fillRect(0,0,W0,rows*P);const ox=(W0-cols*P)/2+P/2;for(let b=0;b<rows;b++)for(let a=0;a<cols;a++){const i=(b*cols+a)*4,v=Math.max(D1[i],D1[i+1],D1[i+2]);if(v<70){if((a+b)&1)continue;g2.fillStyle='#20262b';g2.fillRect(ox+a*P-.45,b*P+P/2-.45,.9,.9);continue}const k=Math.min(1,v/150);g2.globalAlpha=k;const m=255/Math.max(1,v);g2.fillStyle=`rgb(${D1[i]*m|0},${D1[i+1]*m|0},${D1[i+2]*m|0})`;g2.beginPath();g2.arc(ox+a*P,b*P+P/2,P*.47,0,7);g2.fill();g2.globalAlpha=1}}
let LED=null;
/* 도착한 곳 간판 */
const gj3=a=>{const g=G.sgn[a.gid];return g||(a.y==='eat'?['noren',(lvX(a).ja||[''])[0].slice(0,4)]:['kan',(lvX(a).ja||[nmL(a)])[0]])};
function sign3(a,sm){const[k,t,c]=gj3(a),ko=E(nmL(a)),s=`style="--sc:${c||'#1b4fa0'}"`;
 if(k==='noren')return`<div class="nor">${[...t].map(q=>`<i lang="ja">${E(q)}</i>`).join('')}</div>`;
 if(k==='gaku')return`<div class="gak"><b lang="ja">${E(t)}</b></div>`;
 if(k==='machi')return`<div class="mac"><b lang="ja">${E(t)}</b><span>${ko}</span></div>`;
 if(k==='fes')return`<div class="fes"><b lang="ja">${E(t)}</b></div>`;
 if(k==='kuko')return`<div class="kuk"><svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" stroke="none" d="M21.200 2.800c-1-1-2.700-.7-3.800.4L14 6.600 5.300 4.300 3.800 5.800l7 4L7.300 13.300l-2.600-.4L3.500 14.100l3.700 2.700 2.700 3.700 1.200-1.200-.4-2.600 3.500-3.500 4 7 1.500-1.500L17.400 10l3.400-3.400c1.100-1.100 1.400-2.800.4-3.800z"/></svg><b lang="ja">${E(t)}</b><span>${ko}</span></div>`;
 if(k==='eki')return`<div class="eks" ${s}><b lang="ja">${E(t)}</b><span>${ko}</span></div>`;
 if(k==='yado')return`<div class="yad">${I('moon')}<b lang="ja">${E(t)}</b></div>`;
 return`<div class="kan" ${s}><b lang="ja">${E(t)}</b></div>`}
/* 사진이 없으면 작은 간판으로 */
const ph3=a=>(G.pht[a.gid]||[])[0];
function til3(a){const p=ph3(a);if(p)return`<span class="th" style="background-image:url(img/${p[0]}.jpg)"></span>`;const[k,t,c]=gj3(a),n=[...t.replace(/[ ・]/g,'')].slice(0,8),f=n.length>6?15:n.length>4?18:n.length>2?22:30;return`<span class="th tl-${k}" lang="ja" style="--sc:${c||'#1b4fa0'};font-size:${f}px"><i>${E(n.join(''))}</i></span>`}
const ln3b=t=>`<span class="th lnb" style="--lc:${t.c||'#23456b'}"><b>${E(/^[A-Z]+$/.test(t.code||'')?t.code:'')||I({limo:'bus'}[t.k]||'train')}</b></span>`;
/* 표지판 하나 */
function pl3(c){const a=c.a,X=lvX(a),cur=c.cur;
 if(cur&&LI.tg){const t=LI.tg,h=lvMe();return['p-go',`<div class="rs"><span class="ra">${h?br3(brg(h,[t.x,t.z])):ar3('s')}</span><div><b>${h?mm3(hyp(h,[t.x,t.z])*1.2):''}</b><p>${E(t.n)}</p>${t.ja?`<small lang="ja">${E(t.ja)}</small>`:''}</div></div>`]}
 if(c.t==='pre'){const v=G.lvd[LI.d],d=DN[LI.d];return['p-cl',`<div class="cl"><div class="cd"><small>1월</small><b>${d[0].split('/')[1]}</b><span>${d[1]}요일</span></div><div class="ct_"><b>${E(v.h)}</b>${v.t.length?`<ul>${v.t.map(t=>`<li><b>${t[0]}</b>${E(t[1])}</li>`).join('')}</ul>`:'<p>꼭 지킬 시각이 없는 날이에요.</p>'}</div></div>`]}
 if(c.t==='end'){let m=0;for(const b of lvL())for(const s of sgs(b))if(s.k==='walk')m+=s.n;return['p-cl',`<div class="cl"><div class="cd"><small>1월</small><b>${DN[LI.d][0].split('/')[1]}</b><span>끝</span></div><div class="ct_"><b>오늘 일정이 끝났어요</b><p>길에서 걸은 거리는 ${(m/1000).toFixed(1)}km예요.</p></div></div>`]}
 if(c.t==='go'){const S=sgs(a),s=S[c.j],nx=S[c.j+1],t=s.tr||{},r=s.rj;
  if(s.k==='walk'){const pos=cur&&(SIM||GPS)&&!LI.gx,pr=cur?LI.pr||0:0,left=Math.max(0,s.n-pr),T=s.T,to=nx?(nx.tr?nx.tr.f:'택시 타는 곳'):nmL(a),sj=nx?(nx.k==='bus'?'タクシーのりば':sj3((nx.tr||{}).f)):(X.ja||[''])[0];
   if(cur&&PP&&/^seg/.test(PP.key))return['p-ok',`<div class="rs"><span class="ra">${ar3('k')}</span><div><b class="tx">${nx?'타는 곳에 왔어요':'도착했어요'}</b><p>${E(to)}</p>${sj?`<small lang="ja">${E(sj)}</small>`:''}</div></div>`];
   if(cur&&LI.ov)return['p-no',`<div class="rs"><span class="ra">${GPS?br3(brg(lvMe(),onP(s.S,pr))):ar3('s')}</span><div><b class="tx">길에서 벗어났어요</b><p>파란 길까지 ${mt(LI.off)}. 화살표 쪽으로 가요</p></div></div>`];
   if(cur&&UT)return['p-no',`<div class="rs"><span class="ra">${ar3('b')}</span><div><b class="tx">반대로 가고 있어요</b><p>뒤로 돌아서 파란 길을 따라가요</p></div></div>`];
   let k=pos?T.findIndex(q=>q[0]>pr+3&&q[1]!=='k'):(cur&&LI.tn>0?LI.tn:0);if(k<0)k=T.length-1;const q=T[k],lk=T.find(q=>q[1]==='k'&&q[0]>pr+3);if(!q)return['p-go',`<div class="rs"><span class="ra">${ar3('s')}</span><div><b>${mm3(left)}</b><p>${E(to)}</p>${sj?`<small lang="ja">${E(sj)}</small>`:''}</div></div>`];
   /* 막 출발할 때는 첫 줄이 "어느 쪽으로" */
   const st=pr<6&&T[0]&&T[0][1]==='s',u=st?T[0]:q,m=u[2].split(' → '),n=T.slice(st?1:k+1).find(q=>q[1]!=='k'),d=st?0:q[0]-pr;let hd=m[0].replace(/ 도착.*$/,'').replace(/^(왼쪽|오른쪽)으로$/,'$1으로 꺾어요').replace(/^비스듬히 (왼쪽|오른쪽)으로$/,'비스듬히 $1으로').replace(/ 앞에서 ?(비스듬히 )?(왼쪽|오른쪽)$/,' 앞에서 $1$2').replace(/^[동서남북]+쪽으로 출발/,m=>pos?'이쪽으로 출발':m),sb=m.slice(1).join(' ');if(u[1]==='e'){hd=to;sb=sj?`<span lang="ja">${E(sj)}</span>`:''}else sb=E(lk&&!st&&lk[0]<q[0]?lk[2].replace('맞게 가는 중','맞아요'):sb);
   const big=st?`<b class="tx">${E(hd.split(' · ')[0])}</b>${hd.includes(' · ')?`<p>${E(hd.split(' · ').slice(1).join(' '))}</p>`:''}`:`<b>${d>=6?mm3(d):'<span class="tx">지금</span>'}</b><p>${E(hd)}</p>`;
   return['p-go',`<div class="rs"><span class="ra">${st?(pos?br3(rh3(s,pr,14)):ar3('s')):ar3(tk3(u))}</span><div>${big}${sb?`<small>${sb}</small>`:''}</div>${n?`<em>${ar3(tk3(n))}<i>${mm3(Math.max(1,n[0]-(st?0:q[0])))}</i></em>`:''}</div>`]}
  if(s.k==='bus')return cur&&LI.b?['p-tx',`<div class="tx1"><canvas data-led="tx1"></canvas><div><b>${E(dst(a))}까지</b><p id="p3x"></p></div></div>`]:['p-tx',`<div class="tx1"><canvas data-led="tx0"></canvas><div><b>빨간 글자가 빈 차예요</b><p>앞 유리 안쪽에 이렇게 켜져요</p></div></div>`];
  const lc=t.c||'#23456b',D=dr3(t,r);
  if(cur&&LI.b||c.ride){const st=(r&&r.st||[]).slice(),n=st.length,pq=stp3(s,st),i=Math.min(n-1,pq);return['p-ld',`<div class="lcd" style="--lc:${lc}"><div class="lc1"><small>${n>1&&i<n-1?'다음 역':'이번에 내려요'}</small><b>${E(n?st[i]:r?r.ko:dst(a))}</b><span lang="ja">${E(n?sj3(st[i])||(i===n-1?r.ja:''):r?r.ja:'')}</span><em>${n>1&&i<n-1?`${n-1-i}정거장 뒤에 내려요`:'짐을 챙겨요'}</em></div>${n>1?`<ol>${st.map((x,j)=>`<li class="${j<i?'ps':j===i?'cu':''}${j===n-1?' en':''}">${j===i||j===n-1?`<span>${E(x)}</span>`:''}</li>`).join('')}</ol>`:''}</div>`]}
  const f=sj3(t.f);return['p-ek',`<div class="ek" style="--lc:${lc}"><div class="ek1">${r&&/^\d+번/.test(r.pf||'')?`<i>${parseInt(r.pf)}<small>번</small></i>`:s.k==='limo'?`<i>${I('bus')}</i>`:''}<div><b lang="ja">${E(D)}</b><small>${E(t.l||'')}, ${E(r?r.ko:'')}까지 ${Math.round(s.min)}분</small></div></div></div><canvas data-led="dep"></canvas>`]}
 return['p-at',sign3(a)]}
/* 지금 어느 역 앞인지: 역 자리를 길에 맞춰 보고, 모르면 시간으로 */
function stp3(s,st){if(!st.length)return 0;let k=0;const n=st.length;if(LI.pr>0||SIM){const Q=st.map((x,i)=>{const p=BASE&&BASE.st.find(p=>p[0]===x);if(!p)return s.n*(i+1)/n;const q=prj(s.S,[p[1],p[2]]);return q[0]<400?q[1]:s.n*(i+1)/n});for(let i=1;i<n;i++)if(Q[i]<Q[i-1])Q[i]=Q[i-1]+1;Q[n-1]=s.n;k=Q.findIndex(q=>q>(LI.pr||0)+60);return k<0?n-1:k}const e=LI.bt?(lvNow()-LI.bt)/s.min:0;return clp(Math.floor(e*n),0,n-1)}
/* ===== 카드 ===== */
const seg_=(c)=>c.t==='go'?sgs(c.a)[c.j]:null;
function tm3(c,sh){/* 큰 숫자 줄 */const a=c.a,s=seg_(c),cur=c.cur,m=cur?lvNow():pt3(c);
 if(c.t==='go'&&s.k==='walk'){const f=cur?1-(LI.pr||0)/s.n:1,q=s.min*f;if(cur&&s.n*f<14&&(SIM||GPS))return'바로 앞이에요. 도착했으면 단추를 눌러요';return`<b>${Math.max(1,Math.round(q))}</b>분<i></i><b>${s.n*f>=1000?(s.n*f/1000).toFixed(1)+'</b>km':Math.max(0,Math.round(s.n*f/10)*10)+'</b>m'}<i></i>${hm(m+q)} 도착`}
 if(c.t==='go'){if(cur&&LI.b){const q=GPS&&LI.pr&&!LI.gx?s.min*(1-LI.pr/s.n):LI.bt?LI.bt+s.min-m:s.min;return`<b>${Math.max(1,Math.round(q))}</b>분 남음<i></i>${hm(m+Math.max(0,q))} 도착`}const dp=lvDep(a,m,c.j);if(dp!=null){const q=dp-m;return cur?(q>-.6?`<b>${hm(dp)}</b> 출발<i></i>${q>=1?du(Math.ceil(q))+' 남음':'지금 와요'}`:`<b>${hm(dp)}</b> 출발`):`<b>${hm(dp)}</b> 출발<i></i>${Math.round(s.min)}분`}return`약 <b>${Math.round(s.min)}</b>분<i></i>${hm(m+s.min)} 도착`}
 if(c.t==='at'){const n=lvN(a),x=lvX(a).nx;if(!n)return`${hm(a.ar)}부터`;const q=cur?lvLv():a.ar+a.dw,l=q-m;if(a.dw<3&&cur)return'';if(sh)return cur?(l>15?`<b>${hm(q)}</b>까지`:l>.5?`<b>${Math.ceil(l)}</b>분 남음`:`<b class="ht">나갈 시간</b>`):`<b>${hm(a.ar)}</b>부터 ${du(a.dw)}`;return cur?(l>.5?`<b>${hm(q)}</b>에 ${x||'나가요'}<i></i>${du(Math.ceil(l))} 남음`:`<b class="ht">${x?'이제 '+x:'이제 나갈 시간이에요'}</b>`):`<b>${hm(a.ar)}</b>부터 ${du(a.dw)}`}
 if(c.t==='pre'){const q=a.st-m;return cur&&q>0?`<b>${hm(a.st)}</b>에 나가요<i></i>${du(Math.ceil(q))} 남음`:`<b>${hm(a.st)}</b>에 나가요`}return''}
/* 아침 카드 아래: 그날 크게 볼 변수만 */
const vr3=d=>{const v=G.vr&&G.vr[d],H=v?v.s.flatMap(g=>g.v).filter(x=>x.x).slice(0,4):[];return H.length?`<h2 class="s3h">오늘 생길 수 있는 일</h2>${wxC(d)}<div class="vr3">${H.map(vrL).join('')}</div><button class="lkb" data-rt="day${d+1}/v"><span><b>오늘 변수 모두 보기</b></span>${I('cr')}</button><button class="lkb" data-rt="brief/${d+1}"><span><b>오늘 브리핑</b><small>가족에게 큰 글씨로 보여 주기</small></span>${I('cr')}</button>`:''};
const tt3=c=>{const a=c.a,s=seg_(c),S=sgs(a),nx=c.t==='go'&&S[c.j+1];if(c.t==='pre')return G.lvd[LI.d].g;if(c.t==='end')return'수고했어요';if(c.t==='at')return nmA(a);if(s.k==='walk')return nx?(nx.tr?nx.tr.f:'택시 타는 곳'):nmL(a);const r=s.rj,t=s.tr||{};if(c.cur&&LI.b)return`${r?r.ko:dst(a)}에서 내려요`;return s.k==='bus'?`${RO(dst(a))} 가는 택시`:s.k==='limo'?'공항버스를 타요':`${E(t.l||'열차').replace(/^JR /,'')}`};
/* 카드 위 한 줄: 가장 급한 것 하나 */
function nt3(){const p=PP||PPT;if(p&&!/^seg/.test(p.key))return{k:'g',t:p.t,b:`<button data-lv="pp">${E(p.b)}</button>`};if(LI.end||LI.tg)return null;const a=lvA(),n=lvN(a);if(LI.ph!=='pre'){if(lvGap())return{k:'y',t:'지금 어디예요?',b:'<button data-n3="up">고르기</button>'};const r=lvLate();if(r.bad.length)return{k:'r',t:lateT(r.bad[0]),b:r.now?'<button data-lv="next">지금 나가기</button>':'<button data-n3="up">줄이기</button>'};if(LI.ph==='at'&&n&&a.dw>3&&!lvX(a).nx&&!isGo(a)){const m=lvLv()-lvNow();if(m<=5)return{k:'y',t:m>0?`${Math.ceil(m)}분 뒤에 나가요`:'이제 나갈 시간이에요',b:n.lock?'':'<button data-lv="ex">10분 더</button>'}}}
 if(LI.by){const f=DY[LI.d].F.find(f=>f.key===LI.by.key);if(f)return{k:'f',t:`바로 옆에 ${nmS(f.v.n)}`,b:'<button data-n3="by">보기</button>'}}if(!SIM&&WXR&&WXR.r>=60)return{k:'b',t:`한 시간 안에 비 올 확률 ${WXR.r}%`,b:''};if(!SIM&&!GPS&&LI.ph!=='pre')return{k:'b',t:'위치를 켜면 지도가 따라와요',b:'<button data-loc="1">켜기</button>'};if(SIM&&!SIM.ft&&!SIM.pl&&!nt3.x&&!LS.g('osk-ft')&&LI.ph==='go'&&(sg3()||{}).k==='walk'&&window.DeviceMotionEvent&&matchMedia('(pointer:coarse)').matches&&(LI.pr||0)<9)return{k:'b',t:'폰을 들고 걸으면 지도가 따라와요',b:'<button data-n3="foot">해 보기</button>'};return null}
function bt3(c,full){const a=c.a,s=seg_(c),S=sgs(a),nx=s&&S[c.j+1],n=lvN(a);
 if(!c.cur)return`<button class="p" data-cg="${c.i}">${c.t==='pre'?'처음부터 다시':'여기부터 안내'}</button>${full?'<button data-cg="now">지금 카드로</button>':''}`;
 if(LI.tg)return LBT||`<button data-lv="back">그만 가기</button>`;
 if(c.t==='pre')return`<button class="p" data-lv="start">출발할게요</button>`;
 if(c.t==='end')return`<button data-lv="prev">앞 카드로</button>${SIM?(DY[LI.d+1]?`<button class="p" data-sim="${LI.d+1}">다음 날 보기</button>`:'<button class="p" data-lv="quit">연습 끝내기</button>'):''}`;
 if(s&&s.k==='walk')return`<button class="p${PP&&/^seg/.test(PP.key)?' ok':''}" data-lv="arr">${nx?'타는 곳에 왔어요':'도착했어요'}</button>${full?`<a target="_blank" rel="noopener" href="${gmap(s.S[s.S.length-1])}">${I('out')}구글 길찾기</a>`:''}`;
 if(s){const tx=s.k==='bus';return LI.b?`<button class="p${PP&&/^seg/.test(PP.key)?' ok':''}" data-lv="off">내렸어요</button>${tx?'':'<button data-lv="wrong">잘못 탔어요</button>'}`:`<button class="p" data-lv="on">탔어요</button><button data-lv="no">${tx?'안 잡혀요':'놓쳤어요'}</button>`}
 const T=atDo(a),k=Math.min(LI.k,T.length);return k>=T.length?`<button class="p" data-lv="next">${n?'다음으로 출발':'오늘 끝'}</button>`:`<button class="p" data-lv="ok">했어요${T.length>1?`<small>${k+1}/${T.length}</small>`:''}</button>${k===(lvX(a).ak||0)&&lvX(a).al?'<button data-lv="full">자리가 없어요</button>':n?'<button data-lv="next">다음 장소로</button>':''}`}
const cut3=t=>{if(t.length<13)return t;const W=t.split(' ');let o=W[0];for(const w of W.slice(1)){if((o+' '+w).length>12)break;o+=' '+w}return o};
/* 접힌 카드 한 장 */
function cd3(c){const a=c.a,s=seg_(c),cur=c.cur,at=c.t==='at',T=at?atDo(a):null,k=at?Math.min(cur?LI.k:0,T.length):0,n=lvN(a),tr=s&&s.k!=='walk',dn=at&&k>=T.length;let th;
 if(cur&&LI.tg)return`<div class="c1"><span class="th lnb" style="--lc:#0b4ea2"><b>${I(LI.tg.tx?'taxi':'pin')}</b></span><div class="c2"><h2>${E(LI.tg.n)}</h2><p class="tm" id="lvTg">${lvMe()?lvTgT(lvMe(),LI.tg):''}</p></div></div><div class="b3">${tgB3()}</div>`;
 if(c.t==='pre'){const q=G.dcv[LI.d];th=q?`<span class="th" style="background-image:url(img/${q}.jpg)"></span>`:til3(lvL()[2]||a)}else if(c.t==='end')th=`<span class="th tl-yado" lang="ja" style="font-size:20px"><i>おつかれ</i></span>`;else if(tr)th=s.k==='bus'?`<span class="th lnb" style="--lc:#2b2f36"><b>${I('taxi')}</b></span>`:ln3b({...s.tr,k:s.k});else{const nx=s&&sgs(a)[c.j+1];th=nx?(nx.k==='bus'?`<span class="th lnb" style="--lc:#2b2f36"><b>${I('taxi')}</b></span>`:ln3b({...nx.tr,k:nx.k})):til3(a)}
 const h=at?`${cur?(dn?`<h2>${n?`다음은 ${E(nmL(n))}`:'할 일을 다 했어요'}</h2>`:`<h2 class="${T[k][0].length>50?'xs':T[k][0].length>34?'sm':''}">${E(T[k][0])}</h2>`):`<h2 class="${T[0][0].length>50?'xs':'sm'}">${E(T[0][0])}</h2>`}`:c.t==='pre'?`<h2 class="sm">${E(G.lvd[LI.d].g)}</h2>`:c.t==='end'?`<h2>${LI.d<4?`내일은 ${E(IE(G.lvd[LI.d+1].h))}`:'여행이 끝났어요. 수고했어요'}</h2>`:`<h2>${E(tt3(c))}</h2>`;
 return`<div class="c1">${th}<div class="c2">${at?`<p class="tm"><u>${E(cut3(nmA(a).split(' · ')[0]))}</u>${tm3(c,1)}</p>${h}`:`${h}<p class="tm">${tm3(c)}</p>`}</div></div><div class="b3">${bt3(c)}<button class="mr3" data-n3="up" aria-label="자세히">${I('list')}</button></div>`}
const tgB3=()=>{const t=LI.tg,me=lvMe(),far=me&&hyp(me,[t.x,t.z])>1500;return t.alt&&t.ok?`<button class="p" data-lv="next">다 먹었어요</button><button data-lv="back">원래 일정으로</button>`:`<button class="p" data-lv="tgok">${t.tx?'내렸어요':t.ok?'다 봤어요':'도착했어요'}</button><button data-lv="back">그만 가기</button>`};
/* 카드 줄: 하루치를 옆으로 넘겨요 */
function p3r(){const e=$('#p3'),L=cdL(),n=cdI(),K=cdL.k+'|'+(SIM?1:0);if(P3K!==K||e.children.length!==L.length){P3K=K;e.innerHTML=L.map((c,i)=>`<article class="k3" data-i="${i}"></article>`).join('');P3L=0;p3r.v={}}const V=p3r.v||(p3r.v={}),v=VI??n;
 L.forEach((c,i)=>{const q={...c,i,cur:i===n},near=Math.abs(i-v)<3||i===n;if(!near&&V[i])return;const h=near?asIf(q,()=>cd3(q)):'';if(V[i]!==h){V[i]=h;e.children[i].innerHTML=h;e.children[i].className='k3'+(c.t==='at'?' at_':'')}});}
function to3(sm){const e=$('#p3'),i=VI??cdI(),c=e.children[i];if(!c||e.hidden)return;const x=c.offsetLeft-(e.clientWidth-c.offsetWidth)/2;if(Math.abs(e.scrollLeft-x)<2)return;P3U=0;e.scrollTo({left:x,behavior:sm&&!RM?'smooth':'instant'})}
{const e=$('#p3');let t=0;for(const n of['touchstart','pointerdown','wheel'])e.addEventListener(n,()=>{P3U=1;if(AP){APW=!AP.one;apStop()}},{passive:true});e.addEventListener('scroll',()=>{clearTimeout(t);t=setTimeout(()=>{if(!P3U||!on3()||!e.clientWidth)return;const w=e.children[1]?e.children[1].offsetLeft-e.children[0].offsetLeft:e.clientWidth,i=clp(Math.round((e.scrollLeft)/w),0,e.children.length-1),n=cdI(),v=i===n?null:i;if(v===VI)return;if(SIM&&v!=null){const go=APW;APW=0;apStop();P3U=0;cdGo(i);apGo(go?{}:{one:1});return}VI=v;OV3=0;p3r();pl3r();ln3();sc3();w3r()},90)},{passive:true});
 let y0=0,x0=0;e.addEventListener('touchstart',q=>{y0=q.touches[0].clientY;x0=q.touches[0].clientX},{passive:true});e.addEventListener('touchend',q=>{const t=q.changedTouches[0];if(y0-t.clientY>44&&Math.abs(t.clientX-x0)<56)up3s()},{passive:true})}
/* 펼친 내용을 맨 위에서 아래로 당기면 다시 카드로 */
{const e=$('#ct');let y0=0,x0=0,ok=0;e.addEventListener('touchstart',q=>{ok=on3()&&MOB2()&&e.scrollTop<=0&&q.touches.length===1;y0=q.touches[0].clientY;x0=q.touches[0].clientX},{passive:true});e.addEventListener('touchend',q=>{const t=q.changedTouches[0];if(ok&&t.clientY-y0>84&&Math.abs(t.clientX-x0)<60&&e.scrollTop<=0){ok=0;setSnap('peek');render()}},{passive:true})}
const up3s=q=>{setSnap('full');render();$('#ct').scrollTop=0;if(q){const e=$(q);if(e)e.scrollIntoView({block:'start'})}};
/* 표지판 그리기 */
function pl3r(){const c=vc3(),[k,h]=asIf(c,()=>pl3(c)),e=$('#pl'),K=k+h;if(PLK===K)return;const k0=e.dataset.k,i0=e.dataset.i;PLK=K;e.className=k;e.innerHTML=h;brU(N3.cam.h||0);e.dataset.k=k;if(i0!==String(c.i)||k0!==k){e.dataset.i=c.i;if(!RM){e.classList.remove('in');void e.offsetWidth;e.classList.add('in')}}
 dl3(e,c);
 pb3()}
function dl3(e,c){for(const q of e.querySelectorAll('canvas[data-led]')){const g=q.dataset.led;if(g==='tx0')led3(q,[[['空車','#ff4a2e']]]);else if(g==='tx1')led3(q,[[['賃走','#53e06c']]]);else asIf(c,()=>{const a=c.a,s=sgs(a)[c.j],t=s.tr||{},r=s.rj,m=c.cur?lvNow():pt3(c),D=dr3(t,r).replace(/\s*(方面|行き)$/,''),w=s.k==='limo'?D:D.split(/[・、]/).pop(),z=s.k==='limo'?'':/行き$/.test(dr3(t,r))?'行':'方面',O=[];let d=lvDep(a,m,c.j);for(let i=0;i<2&&d!=null;i++){O.push([[hm(d).padStart(5,' '),'#ffb21a'],[kd3(t),'#6be07b'],[(w+z).slice(0,9),i?'#e88f10':'#ffb21a'],...(r&&/^\d+번/.test(r.pf||'')?[[parseInt(r.pf)+'番','#ff6a3d','r']]:[])].filter(q=>q[0].trim()));d=lvDep2(a,c.j,d)}if(!O.length)O.push([[(w+z),'#ffb21a']]);led3(q,O)})}}
const pb3=()=>{const e=$('#pl'),b=e.offsetTop+e.offsetHeight;if(b>0&&b!==PLH){PLH=b;document.documentElement.style.setProperty('--plb',b+'px')}};
/* ===== 하루 노선도 ===== */
const sn_=a=>nmL(a).split(' · ')[0].replace(/ \(.*/,'').replace(/(가게들|구경)$/,'').slice(0,9);
function ln3(){const L=cdL(),S=[];L.forEach((c,i)=>{if(c.t==='at')S.push([c.a,i])});const n=cdI(),v=VI??n,e=$('#ln');let ps=0;{let q=-1;S.forEach(([,i],j)=>{if(i<=n)q=j});const i0=q<0?0:S[q][1],i1=q+1<S.length?S[q+1][1]:i0+1,s=sg3(),fr=n>i0?(n-i0-1+(s?(LI.pr||0)/s.n:0))/Math.max(1,i1-i0-1):0;ps=q+clp(fr,0,.92);if(LI.end)ps=S.length-1}
 const K=cdL.k+'|'+(SIM?1:0);if(LNK!==K){LNK=K;e.innerHTML=`<button id="dyb" data-n3="days">${DN[LI.d][0]}<small>${DN[LI.d][1]}</small>${I('stairs','hidden')}</button><div id="lns"><div id="lnt" style="width:${S.length*96}px"><i id="lnb"></i><i id="lnf"></i>${S.map(([a,i],j)=>`<button data-c3="${i}" style="left:${j*96}px"><span>${E(sn_(a))}</span></button>`).join('')}<b id="lnm"></b></div></div>`;$('#lnt').style.setProperty('--c',DC[LI.d]);ln3.v=null}
 const m=$('#lnm'),x=48+ps*96;m.style.left=x+'px';$('#lnf').style.width=Math.max(0,x)+'px';const B=e.querySelectorAll('#lnt>button');let vj=0;S.forEach(([,i],j)=>{if(i<=v)vj=j;B[j].className=(i<n||LI.end?'d':'')+(i===v||L[v].a===S[j][0]?' v':'')});const at_=S.findIndex(q=>q[0]===L[v].a),k=v+'|'+Math.round(ps);if(ln3.v!==k){ln3.v=k;const w=$('#lns');w.scrollTo({left:48+(VI==null?ps:at_>=0?at_:vj)*96-w.clientWidth/2,behavior:RM?'instant':'smooth'})}}
/* ===== 연습 막대 · 지금 카드로 ===== */
function w3r(){const e=$('#w3'),s=sg3(),w=SIM&&!LI.tg&&!LI.end,mv=s&&(s.k==='walk'||LI.b),N=!w||mv?0:LI.ph==='at'?atDo(lvA()).length:0,on=!!AP||!!(SIM&&SIM.pl);const h=VI!=null?`<button class="nowb" data-cg="now">${I('follow')}지금 카드로</button>`:w?`<button data-n3="play" aria-label="${on?'멈추기':'이어서 재생'}" aria-pressed="${on}">${on?'<svg class="i" viewBox="0 0 24 24"><path d="M8 5v14M16 5v14" stroke-width="3.4"/></svg>':'<svg class="i" viewBox="0 0 24 24"><path d="M7 4.5v15l12.5-7.5z" fill="currentColor"/></svg>'}</button>${mv?`<input type="range" id="w3i" min="0" max="1000" value="${Math.round((LI.pr||0)/s.n*1000)}" aria-label="길에서 움직이기">`:`<span class="w3t">${LI.ph==='pre'?'이날을 처음부터 재생해요':N?`할 일 ${Math.min(N,LI.k+1)} / ${N}<i style="width:${Math.round(Math.min(N,LI.k+1)/N*100)}%"></i>`:'재생하면 타고 가요'}</span>`}${mv&&s.k==='walk'?`<button class="ft" data-n3="foot" aria-pressed="${!!SIM.ft}">${I('walk')}내 걸음</button>`:''}`:'';if(w3r.h!==h){w3r.h=h;e.innerHTML=h;e.hidden=!h;e.className=VI!=null?'nw3':'';document.body.classList.toggle('w3on',!!h&&VI==null)}}
document.addEventListener('input',e=>{if(e.target.id!=='w3i')return;const s=sg3();if(!SIM||!s)return;apStop();SIM.pl=0;w3To(+e.target.value/1000*s.n)});
/* ===== 1초마다, 움직일 때마다: 달라진 것만 ===== */
let UPT=0;
function up3(f){if(!on3())return;const n=performance.now();if(!f&&n-UPT<120){clearTimeout(up3.t);up3.t=setTimeout(()=>up3(1),130);return}UPT=n;pl3r();const V=p3r.v||{},i=cdI(),L=cdL(),e=$('#p3').children[i];if(e){const c={...L[i],i,cur:true},h=cd3(c);if(V[i]!==h){V[i]=h;e.innerHTML=h}}ln3();const r=$('#w3i'),s=sg3();if(r&&s&&document.activeElement!==r)r.value=Math.round((LI.pr||0)/s.n*1000);else if(!!r!==!!(SIM&&s&&(s.k==='walk'||LI.b)&&VI==null))w3r();const x=$('#x3');if(x){const t=vc3(),h=tm3(t);if(t.cur&&x._x!==h){x._x=h;x.innerHTML=h}}gp3();nt3r()}
function nt3r(){const e=$('#nt3'),N=on3()&&VI==null&&MOB2()&&snap==='peek'?nt3():null,h=N?N.k+`<span>${E(N.t)}</span>${N.b}`:'';if(e._h===h)return;e._h=h;e.hidden=!N;if(N){e.className=N.k;e.innerHTML=h.slice(N.k.length)}sc3()}
/* 위치 상태 */
function gp3(){const e=$('#g3');let t='',k='';if(SIM)t='';else if(!GPS)t='';else{const o=Date.now()-(GPS.at||0);if(o>20000){t='위치가 끊겼어요';k='w'}else if((GPS.a||0)>45){t=`위치 오차 ${Math.round(GPS.a)}m`;k='w'}else if(LI.sd>4&&o>2600)t='걸음으로 따라가요'}if(e._t!==t){e._t=t;e.textContent=t;e.hidden=!t;e.className=k}}
/* ===== 지도 장면 ===== */
const DRK=()=>innerWidth>=820;
function fit3(P,h,p,mx=1e9,mn=120){const H=innerHeight,W=DRK()?innerWidth-410:innerWidth,t=N3.st.t||0,b=N3.st.b||0,a=h*Math.PI/180,c=Math.cos(a),s=Math.sin(a);let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(const q of P){const u=q[0]*c+q[1]*s,v=-q[0]*s+q[1]*c;x0=Math.min(x0,u);x1=Math.max(x1,u);y0=Math.min(y0,v);y1=Math.max(y1,v)}const u=(x0+x1)/2,v=(y0+y1)/2,vh_=Math.max(120,H-t-b),sp=Math.sin(p*Math.PI/180);return{x:u*c-v*s,z:u*s+v*c,h,p,d:clp(Math.max((x1-x0)/Math.max(80,W-90),(y1-y0)*sp/Math.max(70,vh_-86))*H/.89*1.08,mn,mx),cy:(t+vh_*.54)/H}}
const NV3=m=>m>=1012||m<405;
function sc3(jump){if(!on3()||!N3.ok)return;const c=vc3(),a=c.a,s=seg_(c),K=[LI.d,c.i,c.cur,LI.b,LI.tg&&LI.tg.n+(lvMe()||[0,0]).map(v=>Math.round(v/18)).join(),OV3,LI.end].join('|'),H=innerHeight,st=N3.st;pb3();st.t=PLH+6;st.b=DRK()?20:vh+($('#w3').hidden?6:60)+($('#nt3').hidden?0:56);st.m=c.cur?null:pt3(c);if(SCK!==K||jump){SCK=K;INT3=0;if(c.cur&&s&&s.k==='walk'&&s.n>70&&(LI.pr||0)<12&&!RM&&!window.__auto){INT3=performance.now()+1700;setTimeout(()=>mv3(),1720)}asIf(c,()=>set3(c,a,s))}mv3(jump)}
const rib=(s,c,o)=>({S:s.S,c,...o});
const CC3=s=>s.k==='walk'?'#1b6bff':s.k==='bus'?'#f08a24':s.k==='limo'?'#8a5cc0':(s.tr&&s.tr.c)||'#23456b';
function pin3(a,o){const p=ph3(a);return{x:a.w[0],z:a.w[1],y:{d3_cas:52,d4_tow:47}[a.gid]||0,big:1,ph:p?p[0]:'',t:nmL(a).split(' · ')[0],c:'#e0312b',...o}}
/* 장면 꾸미기: 길 · 핀 · 들어갈 건물 */
function set3(c,a,s){const st=N3.st;let R=[],P=[],hl=null;st.sq=0;N3.orbit(0);const pl=b=>HB0&&b.w&&HB0.at[b.at]!=null?HB0.p[HB0.at[b.at]]:null;
 if(c.cur&&LI.tg){const q=lvMe()||a.w;if(q){const l=hyp(q,[LI.tg.x,LI.tg.z]);R.push({S:[[q[0],q[1],0],[LI.tg.x,LI.tg.z,l]],c:LI.tg.tx?'#f08a24':'#1b6bff',pr:0,on:1})}P.push({x:LI.tg.x,z:LI.tg.z,big:1,t:LI.tg.n,c:'#e0312b'})}
 else if(c.t==='pre'||c.t==='end'){for(const b of lvL()){for(const q of sgs(b))R.push(rib(q,q.k==='walk'?DC[LI.d]:CC3(q),{ch:0,see:0,w:null,th:1}));if(b.w&&b.no)P.push({x:b.w[0],z:b.w[1],n:b.no,t:'',c:DC[LI.d]})}}
 else if(c.t==='go'){const S=sgs(a);S.forEach((q,i)=>{if(i!==c.j)R.push(rib(q,q.k==='walk'?'#8fb4f5':CC3(q),{ch:0,see:0}))});R.push(rib(s,CC3(s),{pr:c.cur?LI.pr||0:0,on:1}));R.reverse();if(s.k==='walk'){st.sq=1;for(const t of s.T)if(t[1]!=='s'&&t[1]!=='e'&&t[1]!=='k')P.push({x:t[3],z:t[4],dot:1})}
  const nx=S[c.j+1];if(nx)P.push({x:nx.S[0][0],z:nx.S[0][1],big:1,t:nx.tr?nx.tr.f.replace(/ 승강장$/,''):'택시 타는 곳',c:'#f08a24'});else if(a.w){P.push(pin3(a));hl=pl(a)}else{const z=s.S[s.S.length-1];P.push({x:z[0],z:z[1],big:1,t:s.rj?s.rj.ko:dst(a),c:'#e0312b'})}if(s.k!=='walk'&&!(c.cur&&LI.b))P.unshift({x:s.S[0][0],z:s.S[0][1],big:1,t:s.tr?s.tr.f.replace(/ 승강장$/,''):'타는 곳',c:'#f08a24'})}
 else{hl=pl(a);if(a.w)P.push(pin3(a,/^d3_cas|d4_tow$/.test(a.gid)?{lab:1}:0));for(const v of spots(a))if(Math.hypot(v.x-a.w[0],v.z-a.w[1])<330)P.push({x:v.x,z:v.z,n:'',dot:v.n!==LI.spot,on:v.n===LI.spot,t:v.n,c:'#1f7a4d',v});for(const f of a.F)if(f.v.xz&&hyp(f.v.xz,a.w||f.v.xz)<330)P.push({x:f.v.xz[0],z:f.v.xz[1],n:f.c,c:F0,f})}
 N3.route(R);N3.pins(P);N3.hi(hl&&!/^d3_cas|d4_tow$/.test(a.gid)?[hl]:null,TYC[a.y]&&c.t!=='pre'?TYC[a.y][2]:'#c4501b');set3.P=P;/* 다음 카드 자리의 지도를 미리 받아 둬요 */const q=cdL()[c.i+1],T=[];if(q){const s2=seg_(q);if(s2){T.push(s2.S[0],s2.S[s2.S.length-1])}if(q.a.w)T.push(q.a.w)}for(const w of T)for(const[dx,dz]of[[0,0],[260,0],[-260,0],[0,260],[0,-260]])want('t',Math.floor((w[0]+dx)/1000)+'_'+Math.floor((w[1]+dz)/1000))}
const w3=a=>{if(a.w)return a.w;const L=lvL(),i=L.indexOf(a),f=b=>b&&(sgs(b)[0]?sgs(b)[0].S[0]:b.w);for(let k=i+1;k<L.length;k++)if(f(L[k]))return f(L[k]);for(let k=i-1;k>=0;k--)if(L[k].w)return L[k].w;return G.hotel.xz};
/* 카메라와 내 자리: 움직일 때마다 */
function mv3(jump){if(!on3()||!N3.ok)return;const c=vc3(),a=c.a,s=seg_(c),st=N3.st,H=innerHeight,m=c.cur||SIM&&0?me3():null,vh_=Math.max(120,H-st.t-st.b);let v=null,ob=0;
 const hd=m&&s&&s.k==='walk'&&!LI.b?hd3(s):HD!=null&&!SIM?HD:m&&s?rh3(s,LI.pr||0,60):null;N3.me(m?{x:m[0],z:m[1],h:hd??0,a:SIM?0:GPS.a||0,jump}:null);
 if(c.cur&&LI.tg){const t=[LI.tg.x,LI.tg.z],q=m||a.w||t;v=fit3([q,t],hyp(q,t)>5?brg(q,t):0,46,30000,150)}
 else if(c.t==='go'&&s.k==='walk'){if(m&&!OV3&&performance.now()>=INT3){const pr=LI.pr||0;N3.pr(pr,0);const T=s.T.find(t=>t[0]>pr+2),d=T?T[0]-pr:99;v={x:m[0],z:m[1],h:hd,p:52,d:d<28||s.n-pr<45?118:158,cy:(st.t+vh_*.76)/H};st.sx=m[0];st.sz=m[1];
   /* 거꾸로 가고 있는지 */
   if(!SIM&&HD!=null&&LI.ph==='go'&&LI.off<40&&pr>4){const w=Math.abs(wr3(HD-rh3(s,pr,26)))>125;if(!w){UT0=0;if(UT){UT=0;up3(1)}}else if(!UT0)UT0=Date.now();else if(!UT&&Date.now()-UT0>5000&&Date.now()-SD.t<2500){UT=1;tell('반대로 가고 있어요. 뒤로 돌아요.');up3(1)}}else UT=0}
  else{const e=onP(s.S,s.n);v=fit3(s.S,hyp(s.S[0],e)>8?brg(s.S[0],e):0,44,4000,150);st.sx=null}}
 else if(c.t==='go'){if(c.cur&&LI.b){const e=s.S[s.S.length-1],q=m||s.S[0];if(m)N3.pr(LI.pr||0,0);v=hyp(q,e)<1100?fit3([q,e],0,42,5000,300):fit3([...s.S.filter((_,i)=>i%5===0),e],0,34,60000,400)}else{const q=s.S[0];v={x:q[0],z:q[1],h:0,p:46,d:260,cy:(st.t+vh_*.56)/H};if(OV3)v=fit3([...s.S.filter((_,i)=>i%5===0),s.S[s.S.length-1]],0,34,60000,400);else ob=3.2}}
 else if(c.t==='at'){const w=w3(a),Q=[w];for(const p of set3.P||[])if(p.x!=null&&!p.big&&a.y!=='eat'&&(p.v||hyp([p.x,p.z],w)<120))Q.push([p.x,p.z]);const lm={d3_cas:[17,240],d4_tow:[15,155]}[a.gid];v=Q.length>2&&!lm?fit3(Q,20,44,900,190):{x:w[0],z:w[1],h:20,p:lm?lm[0]:42,d:lm?lm[1]:a.w?185:1300,cy:(st.t+vh_*(lm?.80:.58))/H};ob=lm?5:3}
 else{let Q=(set3.P||[]).map(p=>[p.x,p.z]);if(!Q.length)Q.push(G.hotel.xz);const md=k=>Q.map(q=>q[k]).sort((a,b)=>a-b)[Q.length>>1],c0=[md(0),md(1)],N=Q.filter(q=>hyp(q,c0)<3400);if(N.length>=Q.length*.6)Q=N;v=fit3(Q,0,46,60000,500)}
 if(ob){if(mv3.o===SCK)delete v.h;else mv3.o=SCK}else mv3.o='';if(NU3){ob=0;mv3.o='';v.h=0;v.p=82}N3.orbit(RM?0:ob,SCK);N3.view(v,jump)}
let UT0=0,INT3=0;
/* 화면을 켤 때 */
function lv3(){const o=on3(),b=document.body;b.classList.toggle('live',o);b.classList.toggle('home',tab==='now'&&!LI&&MOB2()&&nowJ().d<0||hdS());if(!o)b.classList.remove('up3');for(const i of['#ln','#pl','#b3'])$(i).hidden=!o;const pk=!MOB2()||snap!=='peek';$('#p3').hidden=!o||pk;if(o)$('#pk').hidden=true;if(!o){$('#n3').hidden=true;$('#w3').hidden=$('#g3').hidden=$('#nt3').hidden=true;$('#nt3')._h='';document.body.classList.remove('w3on');w3r.h='';N3.show(0);VI=null;PLK=LNK=P3K=SCK='';return}
 if(!SIM&&!sn3.d&&!(window.DeviceMotionEvent||{}).requestPermission){sn3.d=1;sn3()}if(!N3X){N3X=1;if(N3.init($('#n3g'),$('#n3o'))){N3.st.on=v=>{$('#b3').classList.toggle('mv',!!v)};N3.st.fr=h=>{brU(h);$('#cp3').firstElementChild.style.transform=`rotate(${-h}deg)`};N3.st.tap=tap3}}
 const f=$('#n3').hidden;$('#n3').hidden=!N3.ok;if(N3.ok){N3.show(1);if(f)N3.size()}else{day=LI.d;sel=lvA().i;lvl=2;follow=true;marks();goStep()}
 if(VI!=null&&VI===cdI())VI=null;b.classList.toggle('up3',MOB2()&&snap!=='peek');pl3r();if(!$('#ct').hidden)dl3($('#ct'),vc3());p3r();ln3();w3r();gp3();nt3r();to3(lv3.k===LI.d&&!f);lv3.k=LI.d;sc3(f)}
function tap3(x,y){if(DRK())x-=410;let B=null;for(const p of set3.P||[]){const q=N3.pj(p.x,p.y||0,p.z);if(!q)continue;const d=Math.hypot(q[0]-x,q[1]-(p.big?38:0)-y);if(d<34&&(!B||d<B[0]))B=[d,p]}if(!B){untip();return}const p=B[1];if(p.v)tip({n:p.v.n,ja:'',x:p.x,z:p.z,c:'t',h:'',o:p.v.d});else if(p.f)tip({n:nmS(p.f.v.n),ja:p.f.v.ja,x:p.x,z:p.z,c:'f',h:'',o:[p.f.v.s,p.f.v.y,p.f.v.t].filter(Boolean).join(' · ')});else if(p.big||p.n)up3s()}
/* ===== 단추 ===== */
function n3Do(k){switch(k){case'up':up3s();break;case'try':{const p=sn3();simStart(2);cdGo(cdL().findIndex(c=>c.a.gid==='d3_gli'));p.then(ok=>{if(!SIM)return;SIM.ft=ok?1:0;LS.s('osk-ft',1);HB3=null;w3r();nt3r();say(ok?'걸어 보세요. 제자리걸음도 돼요. 폰을 돌리면 지도도 돌아요.':'걸음을 셀 수 없어요. 재생을 누르거나 막대를 밀어 보세요.')});break}
 case'play':nt3.x=1;apGo();nt3r();break;case'foot':if(SIM.ft){SIM.ft=0;w3r();break}sn3().then(ok=>{if(!SIM)return;SIM.pl=0;SIM.ft=ok?1:0;HB3=null;LS.s('osk-ft',1);w3r();nt3r();say(ok?'폰을 들고 걸어 보세요. 제자리걸음도 돼요. 폰을 돌리면 지도도 돌아요.':'이 기기는 걸음을 셀 수 없어요. 막대를 밀거나 재생을 눌러요.');if(ok)setTimeout(()=>{if(SIM&&SIM.ft&&!SD.ok){SIM.ft=0;w3r();say('이 기기는 걸음을 셀 수 없어요. 막대를 밀거나 재생을 눌러요.')}},2500)});break;
 case'all':OV3=OV3?0:1;$('#b3 [data-n3=all]').setAttribute('aria-pressed',!!OV3);N3.rec();sc3();break;case'nup':NU3=NU3?0:1;$('#cp3').setAttribute('aria-pressed',!!NU3);N3.rec();sc3();break;case'me':N3.rec();break;case'ask':ASK3=1;up3s();break;case'askx':ASK3=0;ANS='';if(MOB2())setSnap('peek');render();$('#ct').scrollTop=0;break;case'askb':ASK3=0;ANS='';render();$('#ct').scrollTop=0;break;case'by':if(LI.by)lvDo('byo');break;
 case'days':{const e=$('#dm');if(!e.hidden){e.hidden=true;break}e.innerHTML=(SIM||nowJ().d<0?DN.map((d,i)=>`<button data-sd3="${i}" aria-pressed="${i===LI.d}"><b>${d[0]} ${d[1]}</b><span>${E(DY[i].w)}</span></button>`).join(''):'')+(SIM?'<button class="q" data-lv="late"><b>20분 늦어 보기</b></button><button class="q" data-lv="quit"><b>연습 끝내기</b></button>':'<button class="q" data-n3="up"><b>오늘 할 일 펼치기</b></button><button class="q" data-tab="day"><b>전체 일정 보기</b></button>');e.hidden=false;break}}}
document.addEventListener('click',()=>{if(!SIM&&on3()&&!sn3.d){sn3.d=1;sn3()}},true);
document.addEventListener('click',e=>{const m=$('#dm');if(!m.hidden&&!e.target.closest('#dyb'))setTimeout(()=>m.hidden=true,0)},true);
/* ===== 펼친 내용 ===== */
const LIC3={by:'CC BY','by-sa':'CC BY-SA','by-nc':'CC BY-NC','by-nc-sa':'CC BY-NC-SA'};
const pcr3=f=>{const q=G.pcr[f];return q?`<a target="_blank" rel="noopener" href="${E(q[3])}">${/^그림 /.test(q[0])?'':'사진 '}${E(q[0])}, ${q[4]?'위키미디어 공용':'Flickr'}, ${pcL(q)}</a>`:''};
const hero3=a=>{const L=G.pht[a.gid];return L?`<div class="h3p${L.length>1?' m':''}">${L.map(([f,t])=>`<figure><img src="img/${f}.jpg" alt="${E(t)}" loading="lazy"><figcaption><b>${E(t)}</b>${pcr3(f)}</figcaption></figure>`).join('')}</div>`:`<div class="h3s">${sign3(a)}</div>`};
/* 말풍선: 누르면 크게, 스피커는 소리 */
const say3=x=>`<button class="sp3" data-big="${E(x[1])}" data-bs="${E(x[0]+(x[2]?' · '+x[2]:''))}"><small>${E(x[0])}</small><b lang="ja">${E(x[1].split('<br>')[0])}</b>${x[2]?`<i>${E(x[2])}</i>`:''}</button>`;
const doS3=(a,o)=>o?[...(o.s||[]).map(i=>(a.q.say||[])[i]),...(o.g||[]).map(gS),...(o.j||[]),...(o.h?[['숙소 주소',G.hotel.ja+'<br>'+G.hotel.a,'']]:[])].filter(Boolean).map(say3).join(''):'';
/* 차림표: 벽에 거는 종이 메뉴처럼 세로로. 누르면 크게 떠서 그대로 보여 주고 시켜요 */
const mn3=L=>`<p class="p3 sb">누르면 일본어가 크게 떠요. 그대로 보여 주고 시켜요.</p><div class="tz">${L.map(e=>`<button data-big="${E(e[1])}をください" data-bs="${E(e[0])} 주세요"><span lang="ja"><i${e[1].length>9?' class="s"':''}>${E(e[1].replace(/[()（）]/g,' ').trim())}</i></span><em>${E(e[2]||'')}</em><b>${E(e[0])}</b></button>`).join('')}</div>`;
/* 층 안내판처럼: 층이 같으면 한 번만 */
const fl3=t=>{const m=/^(지하 )?(\d+)층$/.exec(t||'');return m?(m[1]?'B'+m[2]:m[2]+'F'):''};
function shU3(R){let p=null;const F=R.some(r=>fl3(r[0]));return`<ul class="sf${F?' f':''}">${R.map(r=>{const f=fl3(r[0]),n=f&&f!==p;if(f)p=f;return`<li${n?' class="n"':''}>${F?`<i>${n?f:''}</i>`:''}<div><b>${E(r[1])}</b>${r[4]?`<em>${E(r[4])}</em>`:''}<p>${r[0]&&!f?`<u>${E(r[0])}</u> `:''}${E(r[2])}</p></div></li>`}).join('')}</ul>`}
const li3=L=>L&&L.length?`<ul class="u3">${L.map(t=>`<li>${E(t)}</li>`).join('')}</ul>`:'';
function bd3(c){const a=c.a,s=seg_(c),S=sgs(a),X=lvX(a),nx=s&&S[c.j+1],cur=c.cur;
 if(c.t==='pre'){const v=G.lvd[LI.d];return`<h2 class="s3h">나가기 전에 챙겨요</h2><div class="ck3">${v.p.map((x,i)=>ckL('p'+LI.d+i,x)).join('')}</div>${vr3(LI.d)}${SIM||nowJ().d<0?`<h2 class="s3h">다른 날 보기</h2><div class="dd3">${DN.map((d,i)=>i===LI.d?'':dcv3(i,1)).join('')}</div>`:''}`}
 if(c.t==='end'){const v=G.lvd[LI.d];return v.n.length?`<h2 class="s3h">자기 전에</h2><div class="ck3">${v.n.map((x,i)=>ckL('n'+LI.d+i,x)).join('')}</div>${LI.d<4?`<button class="lkb" data-rt="brief/${LI.d+2}"><span><b>내일 일정 설명하기</b><small>자기 전에 가족에게 내일을 설명해요</small></span>${I('cr')}</button>`:''}`:''}
 if(s&&s.k==='walk'){const pr=cur?LI.pr||0:-1;let hit=0;const T=s.T.length?s.T:[[0,'s','파란 길을 따라가요'],[s.n,'e',nmL(a)+' 도착']];const Q=(X.ja||[])[0];return`${li3(X.go)}${cur?`<p class="tr3" id="lvTr">${lvTr()}</p>`:''}<h2 class="s3h">길 순서</h2><ol class="r3">${T.map((t,i)=>{const p=i?t[0]-T[i-1][0]:0,m=t[2].split(' → '),nw=pr>=0&&!hit&&t[0]>pr+3?(hit=1):0;return`<li class="${pr>=0&&t[0]<=pr+3?'ps':nw?'cu':''}"><span>${ar3(tk3(t))}</span><div><b>${E(m[0])}</b>${m[1]?`<small>${E(m.slice(1).join(' '))}</small>`:''}</div>${p>=8?`<em>${mt(p)}</em>`:''}</li>`}).join('')}</ol>${nx?'':Q?`<h2 class="s3h">길을 물을 때</h2>${say3([`${IGA(X.ja[2]||nmL(a))} 어디예요?`,`${Q}はどこですか？`,X.ja[1]?X.ja[1]+'와 도코데스카':''])}`:''}`}
 if(s){const t=s.tr||{},r=s.rj,tx=s.k==='bus',on=cur&&LI.b,home=tx&&/숙소/.test(dst(a)),st=r&&r.st||[];
  const sy=tx?[home?['숙소로 가 주세요',G.hotel.ja+'<br>'+G.hotel.a,'']:X.rj1||(a.q.say||[])[0]||gS('1-0'),...(/^d1c_tx|d5_tx$/.test(a.gid)?[gS('1-2')]:[]),...(on?[gS('1-1')]:[])]:r?[r.q]:[];
  return`${li3([...(X.ride||[]),...(X.on||[])])}${t.tip&&![...(X.ride||[]),...(X.on||[])].some(x=>x.includes(t.tip.slice(0,6)))?`<div class="ti3">${E(t.tip)}</div>`:''}${st.length>1?`<h2 class="s3h">${st.length}정거장</h2><ol class="ls3" style="--lc:${t.c||'#23456b'}"><li class="f"><b>${E((t.f||'').replace(/ [MK]\d+/,''))}</b><span lang="ja">${E(sj3(t.f))}</span></li>${st.map((x,i)=>`<li class="${i===st.length-1?'en':''}"><b>${E(x)}</b><span lang="ja">${E(sj3(x)||(i===st.length-1?r.ja:''))}</span>${i===st.length-1?'<em>내려요</em>':''}</li>`).join('')}</ol>`:''}${t.exit?`<h2 class="s3h">내려서</h2><p class="p3">${E(t.exit)}</p>`:''}${t.fare?`<p class="p3 sb">${E(t.fare)}</p>`:''}${sy.length?`<h2 class="s3h">${tx?'기사님께':'확인할 때'}</h2>${sy.map(say3).join('')}`:''}`}
 const T=atDo(a),k=cur?Math.min(LI.k,T.length):-1,M=cur?lvMt():null,v=cur&&LI.spot&&spots(a).find(v=>v.n===LI.spot),n=lvN(a);
 return`${v?`<div class="ti3 g"><b>지금 여기는 ${E(v.n)}</b>${E(v.d)}${v.x2?' '+E(v.x2):''}</div>`:''}<ol class="t3">${T.map((t,i)=>`<li class="${i<k?'d':i===k?'n':''}"><button data-lvk="${i}" aria-label="${i<k?'되돌리기':'했어요'}"${cur?'':' disabled'}>${i<k?I('ok'):i+1}</button><div><p>${E(t[0])}</p>${doS3(a,t[1])}</div></li>`).join('')}</ol>${M?`<div class="ti3"><b>${hm(M.t)}에 ${E(M.n)}에서 만나요</b><button data-lv="meet">가족에게 보내기</button></div>`:''}${cur&&k>=T.length&&n&&!isGo(a)&&a.y!=='bed'&&lvLv()-lvNow()>=20?`<div class="ti3"><b>${du(Math.floor(lvLv()-lvNow()))} 남아요</b><button data-lvq="주변에 뭐 있어요">가까운 곳 보기</button></div>`:''}`}
/* 날짜 표지 */
function dcv3(i,sm){const f=G.dcv[i],D0=DY[i];return`<button class="dc3${sm?' sm':''}${f?'':' np'}" ${sm?'data-sd3':'data-sim'}="${i}"${f?` style="background-image:url(img/${f}.jpg)"`:''}><span>${DN[i][0]} <i>${DN[i][1]}</i></span>${!sm&&wxS(i)?`<em class="wx">${wxS(i)}</em>`:''}<b>${E(D0.w)}</b>${sm?'':`<small>${D0.C.map(c=>E(c.tx)).join(', ')}</small>`}</button>`}
function rLive(){LBT='';if(PV&&!SIM)return rNow();if(LI&&!SIM&&!lvL().some(a=>a.gid===LI.g))LI=null;if(!LI)lvInit();if(!LI)return hm3();const c=vc3(),a=c.a,cur=c.cur;if(ANS)ASK3=1;if(ASK3)return`<div class="d3v ask"><div class="ah3"><h1>${ANS?'':'무엇을 도와줄까요?'}</h1><button data-n3="askx" aria-label="닫기">${I('x')}</button></div>${ask3()}</div>`;
 if(cur&&LI.tg){const h=lvCard();return`<div class="d3v">${h}${ask3()}</div><div class="lvb">${LBT}</div>`}
 const body=asIf(c,()=>{const s=seg_(c),tr=s&&s.k!=='walk',nx=s&&sgs(a)[c.j+1];
  const top=c.t==='pre'||c.t==='end'?`<div class="h3q">${pl3(c)[1]}</div>`:tr?`<div class="h3q ${pl3(c)[0]}">${pl3(c)[1]}</div>`:nx?'':hero3(a);
  const tl=c.t==='pre'?G.lvd[LI.d].g:c.t==='at'?nmA(a):c.t==='end'?'':tr&&s.k==='limo'?'공항버스를 타요':tt3(c);
  return`${top}${tl?`<h1>${E(tl)}</h1>`:''}<p class="tm" id="x3">${tm3(c)}</p>${cur?`<div id="lvAl">${lvAl()}</div>${byC()}`:''}${cur?`<button class="lkb fmb3" data-fmo="1"><span><b>가족에게 할 말</b><small>읽어 주거나, 소리로 말하거나, 카톡으로 보내요</small></span>${I('say')}</button>`:''}${bd3(c)}${vrS(c)}${c.t==='pre'||c.t==='end'?'':lvPan()}`});
 return`<div class="d3v">${body}${LI.end||!cur?'':ask3()}</div><div class="lvb">${asIf(c,()=>bt3(c,1))}</div>`}
const ask3=()=>`<section id="q3">${ASK3?'':'<h2 class="s3h">도움이 필요하면</h2>'}${ANS?`<div class="lan" id="lvAn">${ANS}</div><h2 class="s3h">다른 도움</h2>`:''}<div class="qs3">${qsL().map(q=>`<button data-lvq="${q}">${q}</button>`).join('')}</div><div class="lq"><form id="lvF"><input id="lvI" placeholder="무엇이든 물어보세요" value="${E(LVQ)}" enterkeyhint="send" autocomplete="off">${SRC?`<button type="button" data-lv="mic" aria-label="말로 묻기">${I('say')}</button>`:''}<button class="p">묻기</button></form><div class="bt"><button data-lv="voice" aria-pressed="${!!VO}">${VO?'소리 안내 끄기':'소리로 안내 듣기'}</button>${'speechSynthesis'in window?'<button data-lv="pocket">주머니에 넣고 듣기</button>':''}<button data-lv="claude">클로드에게 묻기</button></div></div></section>`;
/* 여행 전 첫 화면: 다섯 날 표지 */
function hm3(){const n=nowJ();if(n.d>=0)return rNow();const dd=Math.ceil((Date.parse(DD[0]+'T00:00:00+09:00')-Date.now())/864e5);if(dd<=0)return rNow();const left=G.todo.filter(t=>!CK()[t.id]);
 return`<div class="hm3"><h1>${dd}일 남았어요</h1><p>여행 날 아침에 이 칸을 열면, 지금 할 일과 가는 길을 하나씩 알려 줘요.</p>${left.length?(g=>`<h2 class="s3h">${g[0]}</h2>${g[1].filter(t=>!CK()[t.id]).slice(0,6).map(ckRow).join('')}`)(tdG().find(g=>g[1].some(t=>!CK()[t.id])))+`<div class="lks">${lkR('help/todo','ok','할 일 전부 보기',`모두 ${left.length}가지`)}</div>`:'<h2 class="s3h">할 일</h2><p>다 끝났어요.</p>'}<h2 class="s3h">여행 날을 미리 해 보기</h2><p>날짜를 누르면 그날 화면이 어떻게 나오는지 빨리 돌려 보여 줘요.</p><div class="dyr">${DN.map((x,i)=>`<button data-sim="${i}" aria-label="${x[0]} 미리 해 보기"><b>${x[0].split('/')[1]}</b>${x[1]}</button>`).join('')}</div>${window.DeviceMotionEvent&&matchMedia('(pointer:coarse)').matches?`<div class="lks"><button class="lkb" data-n3="try">${I('walk')}<span><b>폰을 들고 걸어 보기</b><small>걸으면 도톤보리 밤길이 따라와요</small></span>${I('cr')}</button></div>`:''}<div class="bt"><a href="data/osaka.ics">${I('clock')}휴대폰 달력에 넣기</a></div></div>`}
function lvAfter(){lv3();const e=$('#lvYen');if(e)lvYen(e.value)}
