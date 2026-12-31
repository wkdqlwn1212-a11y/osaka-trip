/* ===== 오사카 전체 · 교토 전체: 권역 9 → 구역 → 명소. 일정과 상관없는 지도 (12/31, 교토는 1/1) =====
   오사카는 G.at 와 쪽 oo · a1~a9, 교토는 G.ak 와 쪽 ko · k1~k9 (data/ak.json, 늦게 받아요). 지금 보는 쪽이 AT 예요
   색 하나 = 권역 하나. 진한 색은 이름난 구역, 옅은 색은 그 사이 동네. 선은 실제 동 · 구 · 시 경계 */
const ATS={a:{p:'a',all:'oo',nm:'오사카',cv:'at',ok:0,q:null,sel:'',o:null,oc:'',H:[],bx:[-10300,-10500,8700,9100],pc:[-900,-700]},k:{p:'k',all:'ko',nm:'교토',cv:'ak',ok:0,q:null,sel:'',o:null,oc:'',H:[],bx:[14300,-46400,33300,-27600],pc:[23300,-37600]}};let AT=ATS.a,ATP=null,ATK='';const ATS_=()=>AT;
/* 교토 자료는 늦게 받아요: 글과 선은 ak.json, 교토부 끝까지 넓힌 바탕은 m2/bk1.json (교토 쪽을 처음 열 때) */
let AKP=null,BKP=null;
const akLd=()=>AKP||(AKP=J('data/ak.json').then(j=>{if(G.ak)return;G.ak=j.at;G.zn.push(...j.zn);SIX=null;if(tab==='place'&&seg===''&&!sQ)render()}).catch(()=>{AKP=null})),
 bkLd=()=>BKP||(BKP=J('data/m2/bk1.json').then(bkIn).catch(()=>{BKP=null}));
function bkIn(j){if(!BASE){setTimeout(()=>bkIn(j),150);return}BASE.xs=j.xs;for(const k of['sea','mt'])BASE[k].push(...mkC(j[k],1,0,0,1e9));BASE.w.push(...mkC(j.w,1,0,0,2500));for(const k of['r0','r1','l'])BASE[k].push(...mkC(j[k],0,0,0,2500));BASE.st.push(...j.st);BASE.pl.push(...j.pl);for(const k of j.mid)haveM.add(k);for(const k of j.re){MX.add(k);MID.delete(k)}ATS.k.pl=null;far.old=1;pre.ok=0;md.ok=0;LAY=1;dirty()}
const atQ=()=>{if(!(tab==='place'&&seg==='zone'&&!INS&&G&&G.at))return null;const q=znQ(zk);if(!q||!q.at)return null;AT=ATS[q.k[0]==='k'?'k':'a'];if(AT.p==='k')bkLd();return q},atN='7',/* 7부터는 오사카시 밖 */
 atFar=z=>z<atN?.04:.0105;
function atI(AT_){const AT=AT_||ATS_();if(AT.ok)return AT;const q=G[AT.cv],a=dc(q.a),A=[];let i=0;while(i<a.length){const t=a[i++],n=a[i++],p=new Float32Array(n*2);let x=0,z=0;for(let j=0;j<n;j++){x+=a[i++];z+=a[i++];p[j*2]=x*2;p[j*2+1]=z*2}A.push({t,p,f:[]})}
 AT.F=q.f.map((f,k)=>{const r=dc(f.r),P=new Path2D;let j=0;while(j<r.length){const n=r[j++];let s=1;for(let u=0;u<n;u++){const v=r[j++],e=A[v>>1],p=e.p,m=p.length/2;e.f.push(k);for(let h=0;h<m;h++){const o=(v&1?m-1-h:h)*2;if(s){P.moveTo(p[o],p[o+1]);s=0}else if(h)P.lineTo(p[o],p[o+1])}}P.closePath()}return{...f,z:f.k[0],P,r:0}});
 AT.L=[0,1,2,3].map(t=>atP2(A.filter(e=>t&&e.t===t)));AT.A=A;AT.N={};for(const f of AT.F)AT.N[f.k]=(AT.N[f.k]||0)+1;AT.Z={};for(const z of q.z)AT.Z[z.k]=z;AT.S={};for(const z of G.zn)if(z.at===1&&z.k[0]===AT.p)z.s.forEach((s,i)=>{if(!s.xr)AT.S[s.u]=[s,i]});AT.ok=1;return AT}
const atP2=L=>{const P=new Path2D;for(const e of L){const p=e.p;P.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)P.lineTo(p[i],p[i+1])}return P};
/* 바탕 색이 바뀌면 지도를 다시 그려요. 색은 땅 바로 위에 깔려서 강 · 길 · 역은 그대로 보여요 */
function atPt(L,k){if(ATK===k)return;ATK=k;ATP=L;far.old=1;pre.ok=0;md.ok=0;PQ=[];if(job&&job.B!==nx)job=null;dirty()}
function atOff(){if(ATK&&!atQ()){AT.o=null;AT.q=null;atPt(null,'')}}
/* 그 자리가 든 면 */
const atAt=(x,z,T=ATS.a)=>{if(!G||!G.at)return null;const c=mxW();for(const f of atI(T).F)if(x>=f.b[0]-900&&x<=f.b[2]+900&&z>=f.b[1]-900&&z<=f.b[3]+900&&c.isPointInPath(f.P,x,z,'evenodd'))return f;return null},
 atNm=f=>{if(!f)return null;const s=atI(ATS.a).S[f.k];return s&&s[0].l||f.n||(s&&s[0].n)||null};
function atMk(q){const T=atI(),all=q.at===2,me=all?'':q.k.slice(1),o_=foO()&&FO.vk===VK,a=all?-1:o_&&FO.zs!=null?FO.zs:zs,zi=o_&&FO.zs!=null?FO.zi:zo&&+zo.split('-')[0]===a?+zo.split('-')[1]:null,S=a>=0&&q.s[a]?q.s[a]:null,sel=S?S.u:'';
 atPt(T.F.map(f=>{const b=!f.k.endsWith('-0');let k;if(all)k=b?[.5,.38,.62][f.h||0]:.19;else if(f.z!==me)k=.07;else if(!sel)k=b?[.52,.4,.64][f.h||0]:.2;else k=f.k===sel?.66:b?.24:.13;return{P:f.P,c:T.Z[f.z].c,a:k}}),q.k+'|'+sel);
 if(AT.sel!==sel||AT.q!==q){AT.sel=sel;AT.o=sel?atP2(T.A.filter(e=>e.t&&e.f.length&&e.f.filter(k=>T.F[k].k===sel).length===1)):null;AT.oc=S?T.Z[me].i:''}AT.q=q;ZAR=[{at:1}];
 if(all){for(const z of G[AT.cv].z){const m={x:z.l[0],z:z.l[1],n:+z.k,t:z.sh,c:z.i,min:.001,nb:1,f:()=>rtGo('z/'+AT.p+z.k)};CUR.push({...m,mx:atFar(z.k)});/* 시 밖은 작은 번호를 숨긴 배율에서도 큰 이름은 보여요 */if(z.k>=atN)CUR.push({...m,mn:.0145,mx:.03})}
  for(const k in T.S){const[s,i]=T.S[k],z=k[0],m={x:s.lb[0],z:s.lb[1],n:k,t:s.l||s.n,c:T.Z[z].i,min:.001,nb:1,f:()=>rtGo(`z/${AT.p}${z}/${i}`)};/* 시 전체를 볼 때는 시 밖 번호를 숨겨요 */if(z<atN)CUR.push({...m,mn:atFar(z)});else CUR.push({...m,mn:atFar(z),mx:.0145},{...m,mn:.03})}return}
 const go=i=>()=>atGo(i);
 q.s.forEach((s,i)=>{if(i===a||s.xr)return;CUR.push({x:s.lb[0],z:s.lb[1],n:s.u,t:s.l||s.n,c:T.Z[me].i,min:.001,nb:1,...(a>=0?{dm:1}:{}),f:go(i)})});
 if(S)S.v.forEach((x,b)=>{const o=znI(x);if(!o.w)return;CUR.push({x:o.w[0],z:o.w[1],n:zi===b?'●':'·',t:znS(o.n),c:ztO(o.c)[3],on:zi===b,zi:1,zp:1.5+Math.min(b,14)*.15,nb:1,min:.004,f:()=>{if(!foTo('y|'+a+'-'+b)){zo=a+'-'+b;setSnap(BS(),1);render();foTo('y|'+a+'-'+b)}}})})}
/* 선: 권역은 굵게, 구역은 가늘게, 구와 시는 아주 가늘게 */
function atAr(){const s=V.s,T=AT,m=T.sel?.5:1,k=s<.012?.62:s<.035?.8:s>.12?1.25:1,st=(P,c,w,a)=>{g.globalAlpha=a;g.strokeStyle=c;g.lineWidth=w*k/s;g.stroke(P)};if(!T.ok)return;g.lineJoin='round';g.lineCap='round';
 if(s>.0065)st(T.L[1],'#55616e',.9,.5*m);st(T.L[2],'#ffffff',3.8,.85*m);st(T.L[2],'#5b6673',1.5,m);st(T.L[3],'#ffffff',6.6,.95*m);st(T.L[3],'#1b2530',2.7,m);
 if(T.o){st(T.o,'#ffffff',8.4,1);st(T.o,T.oc,4.4,1)}g.globalAlpha=1}
/* 구 · 시 이름은 지도 글씨로 */
function atTx(txt,s){const T=atI(),q=T.q,me=q&&q.at===1?q.k.slice(1):'';for(const f of T.F){if(!f.n)continue;const own=T.S[f.k];if(me===f.z&&own&&!(T.N[f.k]>1))continue;if(!me&&own&&s>atFar(f.z)&&f.n===(own[0].l||''))continue;const w=Math.sqrt(f.a*1e4)*s;if(w<(f.z<atN?46:34)||w>900)continue;txt(f.l[0],f.l[1],f.n,w>120?14:12.5,own?'#2b3540':'#5b6673',700)}}
/* 오사카 밖의 도시 이름은 남겨 둬요 */
const atPl=()=>AT.pl||(AT.pl=BASE.pl.filter(p=>!atAt(p[1],p[2],AT)));
function atBx(q){if(q.at===2)return AT.bx;if(zs>=0&&q.s[zs])return znB(q.s[zs]);return grow(G[AT.cv].z.find(z=>AT.p+z.k===q.k).b,120)}
/* 색을 누르면 그 권역 · 구역으로 */
function atTap(px,py){const q=atQ();if(!q)return 0;for(const h of AT.H)if(px>h[0]-4&&px<h[2]+4&&py>h[1]-6&&py<h[3]+6){h[4]();return 1}
 const f=atAt(V.x+(px-W/2)/V.s,V.z+(py-H/2)/V.s,AT);if(!f)return 0;const s=AT.S[f.k];
 if(q.at===2){rtGo('z/'+AT.p+f.z+(s&&V.s>=(f.z<atN?atFar(f.z):V.s>.0145?.03:atFar(f.z))?'/'+s[1]:''));return 1}
 if(f.z!==q.k.slice(1)){rtGo('z/'+AT.p+f.z);return 1}if(!s||s[1]===zs)return 0;atGo(s[1]);return 1}
/* 지도에서 구역을 누르면 아래 글도 그 구역이 펼쳐져요 */
function atGo(i){zs=i;zo='';render();if(!foTo('z|'+i))mpFly()}
/* ---- 글 ---- */
const atR=(z,q)=>`<button class="atr" data-rt="z/${AT.p}${z.k}" style="--c:${z.c};--k:${z.i}"><i>${z.k}</i><span><b>${E(z.n)}</b><p>${E(z.t)}</p><small>${q.s.filter(s=>!s.xr).map(s=>E(s.l||s.n)).join(' · ')}</small></span>${I('cr')}</button>`;
function rAt(q){atQ();const R=f=>G[AT.cv].z.filter(f).map(z=>atR(z,znQ(AT.p+z.k))).join('');return`<p class="lead">${E(q.h)}</p><h3 class="ath">${AT.nm}시</h3>${R(z=>z.k<atN)}<h3 class="ath">${AT.nm}시 밖</h3>${R(z=>z.k>=atN)}<p class="nt">진한 색은 이름난 곳이 모인 구역이고, 옅은 색은 그 사이 동네예요. ${AT.p==='k'?'선은 실제 구와 시의 경계, 큰길과 산줄기예요.':'선은 실제 동네 경계예요.'}</p>`}
function rAtZ(q){atQ();const z=G[AT.cv].z.find(z=>AT.p+z.k===q.k),Z=G[AT.cv].z,nx=Z[(Z.indexOf(z)+1)%Z.length],h=q.s.map((s,i)=>{const on=zs===i;return`<section class="zs at_${on?' on':''}" style="--c:${z.i}"><button class="zh" data-zh="${i}" aria-expanded="${on}"><i>${s.xr?'＋':s.u}</i><span><b>${E(s.n)}</b><p>${E(s.t)}</p>${on||!s.v.length?'':`<small>${E(s.v.slice(0,5).map(x=>znS(x.n)).join(' · '))}</small>`}</span>${I('cd')}</button>${on?atB(s,i):''}</section>`}).join('');
 return`<p class="lead">${E(q.h)}</p>${h}${z.rest.length&&!q.s.some(s=>s.xr)?`<p class="nt">옅은 색은 구경거리가 적은 동네예요: ${E(z.rest.join(', '))}</p>`:''}<nav class="nxb one"><button class="nx_" data-rt="z/${AT.p}${nx.k}" style="--c:${nx.i}"><small>다음 권역</small><b>${E(nx.n)}</b></button></nav>`}
function atB(s,i){const L=[[s.m?'어느 시':'어디까지',s.m||s.e],['역',s.st]].filter(r=>r[1]).map(r=>`<div class="ln"><b>${r[0]}</b><span>${E(r[1])}</span></div>`).join('');
 return(L?`<div class="atd">${L}</div>`:'')+ZT.slice(1).map(t=>{const v=s.v.map((x,b)=>[x,b]).filter(r=>r[0].c===t[0]);return v.length?`<h3 class="kh" style="color:${t[2]}">${t[1]}</h3>${v.map(r=>znR(r[0],i,r[1])).join('')}`:''}).join('')+(s.go?`<button class="lkb" data-rt="z/${s.go[0]}">${I('map')}<span><b>${E(s.go[1])}</b><small>더 가까이에서 보는 지도</small></span>${I('cr')}</button>`:'')}
/* 찾기 화면의 작은 그림: 권역 색을 그대로 줄인 것 */
const atPic=(p='a')=>{const AT=ATS[p];if(AT.pic)return AT.pic;const T=atI(AT),c=document.createElement('canvas'),k=2;c.width=c.height=64*k;const x=c.getContext('2d');x.fillStyle=C.sea;x.fillRect(0,0,c.width,c.height);const s=64*k/21500;x.setTransform(s,0,0,s,32*k-AT.pc[0]*s,32*k-AT.pc[1]*s);for(const f of T.F){if(f.b[0]>AT.pc[0]+13900||f.b[2]<AT.pc[0]-13100||f.b[1]>AT.pc[1]+13700||f.b[3]<AT.pc[1]-13300)continue;x.fillStyle='#f4f1ea';x.fill(f.P,'evenodd');x.globalAlpha=f.k.endsWith('-0')?.3:.75;x.fillStyle=T.Z[f.z].c;x.fill(f.P,'evenodd');x.globalAlpha=1}for(const q of BASE&&BASE.sea||[]){x.save();x.scale(2,2);x.fillStyle=C.sea;x.fill(q.P,'evenodd');x.restore()}x.strokeStyle='#1b2530';x.lineWidth=1.6*k/2/s;x.stroke(T.L[3]);if(!BASE)return`<img alt="" src="${c.toDataURL()}">`;return AT.pic=`<img alt="" src="${c.toDataURL()}">`};
