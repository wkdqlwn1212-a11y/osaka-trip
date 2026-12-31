/* ===== 위는 지도, 아래는 글 (휴대폰) =====
   글을 내리면 지도가 그 자리로 따라가고, 앞 자리에서 어떻게 가는지 점이 길을 따라 움직여 보여 줘요.
   snap: half = 위 지도 · 아래 글(기본) / full = 글만 / peek = 지도만 */
let BMd='half',DRG=0,WR=null,FO={},FOS=0;
const spP=()=>innerHeight>=480&&(tab==='day'?!vf&&(pgP?pgT!=='t'&&pgP!=='cjj':!ALL&&pgV!=='v'&&pgV!=='s'||!MOB2()):tab==='place'&&(!!INS||/^(eat|shop|near|fam|zone)$/.test(seg)));
const spO=()=>MOB2()&&snap==='half'&&!nav&&!on3()&&spP(),BS=()=>MOB2()?spP()?BMd:'full':snap;
/* 글과 지도가 함께 보이는 화면: 휴대폰은 위아래로 나눴을 때, 큰 화면은 늘 */
const foO=()=>spO()||!MOB2()&&!nav&&!on3()&&spP();
const znOv=()=>tab==='place'&&seg==='zone'&&!INS&&((znQ(zk)||{}).ov&&zs<0||(znQ(zk)||{}).at===2),mapH=()=>Math.round(znOv()?Math.min(560,innerHeight*.62):(atQ()||{}).at===1?Math.min(420,innerHeight*.44):Math.max(214,Math.min(330,innerHeight*.34)))+sat();
/* 지도 그림판도 보이는 만큼만: 휴대폰이 덜 바빠서 더 매끄러워요 */
function spH(){return spO()&&!DRG?mapH()+8:innerHeight}
function sizeH(){const h=spH();if(h===H)return;const q=(h-H)/2;H=h;cv.height=Math.round(H*D);cv.style.height=H+'px';V.z+=q/V.s;if(an&&an.f){const f=an.f;an.f=k=>{const p=f(k);return p&&[p[0],p[1]+q/p[2],p[2]]};if(an.z1!=null)an.z1+=q/an.s1}if(hop)hop.z+=q/hop.s;far.old=1;dirty()}
function sizeQ(){clearTimeout(sizeQ.t);if(spH()>=H)sizeH();else sizeQ.t=setTimeout(sizeH,300)}
/* ---- 글의 줄 ---- */
const foRows=()=>{if(vf&&tab==='day')return[];const q=ALL&&tab==='day'?'.dyx':'.plc:not(.off),.dsx:not(.off),.it>[data-io],.sx:not(.skip),.st[data-fi]:not(.skip),.rw.kr,.rw[data-fr],.fmr,.zh,.zr,.ir,.sp[data-p],details[open] .rw[data-p]';return[...$('#ct').querySelectorAll(q)].filter(e=>e.offsetHeight>0)};
const foK=e=>{const d=e.dataset;return e.classList.contains('dyx')?'d|'+(d.day??e.firstElementChild.dataset.day):d.io?'i|'+d.io:d.in!=null?'n|'+d.in:d.fr!=null?'f|'+d.fr:d.fm2?'g|'+d.fm2:d.zh!=null?'z|'+d.zh:d.zi?'y|'+d.zi:d.p?'k|'+d.p:e.classList.contains('sx')?'s|'+d.g:d.k?'t|'+d.k:d.gk?'t|'+d.gk+'-'+d.fi:d.rt?'p|'+d.rt.split('/')[1]:''};
const foB=e=>e.matches('.ith')?e.parentNode:e;
const foQ=k=>foRows().find(e=>foK(e)===k);
/* 읽는 줄: 맨 위에서는 첫 줄, 맨 아래에서는 마지막 줄이 되게 조금씩 내려와요 */
function foPick(){const c=$('#ct'),R=foRows();if(!R.length)return null;const b=c.getBoundingClientRect(),m=c.scrollHeight-c.clientHeight,q=m>4?Math.min(1,c.scrollTop/m):0,y=b.top+24+(b.height-64)*q;let B=R[0];for(const e of R){if(foB(e).getBoundingClientRect().top<=y)B=e;else break}return B}
function foScr(e,now){const c=$('#ct'),b=c.getBoundingClientRect(),m=c.scrollHeight-c.clientHeight,t=foB(e).getBoundingClientRect().top-b.top+c.scrollTop;if(m<4)return;const s=Math.max(0,Math.min(m,(t-20)/(1+(b.height-64)/m)));foHold(s);c.scrollTo({top:s,behavior:now||RM?'instant':'smooth'})}
const foHold=y=>{const c=$('#ct');FOS=performance.now()+750;FO.y=Math.max(0,Math.min(c.scrollHeight-c.clientHeight,y))};
function foHi(e){const b=e&&foB(e);for(const x of $('#ct').querySelectorAll('.fo'))if(x!==b)x.classList.remove('fo');if(b)b.classList.add('fo')}
/* ---- 그 줄이 지도에서 어디이고, 거기까지 어떻게 가는지 ---- */
const foL=L=>{const o=[];o.I=[];for(const b of L){if(b.skip)continue;o.I.push(b.i);for(const id of b.lg){const r=RT.legs[id];if(r.p.length>1)o.push({p:r.p,k:lt(id),m:mn(r),l:r.len||0})}if(!isGo(b))break}return o};
/* 닿는 자리: 길이 있으면 길 끝, 그 자리에 핀이 있으면 핀 */
const foW=(q,L)=>{const a=DY[q.d].L[L.I[L.I.length-1]]||q.m,w=a&&a.w,e=L.length?L[L.length-1].p.slice(-1)[0]:null;return e&&!(w&&Math.hypot(e[0]-w[0],e[1]-w[1])<500)?e:w||(q.L.find(a=>a.w&&!a.skip)||{}).w||null};
const foDL=d=>{const b=dayBox(d),o=[];if(!b)return o;for(const a of DY[d].L)if(!a.skip)for(const id of a.lg){const r=RT.legs[id];if(r.p.length>1&&r.p.every(p=>inB(b,p,260)))o.push({p:r.p,k:lt(id),m:mn(r),l:r.len||0})}return o};
/* 줄 제목처럼 짧은 장소 이름. 가는 길만 있는 묶음은 닿는 곳 이름 */
const plN=q=>{const V=q.L.filter(a=>!a.skip);if(V.length&&V.every(isGo)&&(V[V.length-1].lg.length||V.length<3))return mpN(V[V.length-1]);if(q.k==='uso')return'USJ 입장';return/[·→]/.test(q.p.n)||q.p.n.length>9?q.p.s||q.p.n:q.p.n};
/* 앞뒤로 이어지는 자리 */
const stB=(d,i,s)=>{const A=DY[d].L;for(i+=s;A[i];i+=s)if(!A[i].skip&&A[i].w)return A[i];return null};
/* 길을 토막으로 나눠요: 전철 · 택시로 멀리 가는 토막은 멀리서, 걷는 토막은 가까이서 보여요 */
function foF(d,a,b){const A=DY[d].L,F=[];let c=null,P=[],Q=[];const cut=()=>{let v=-1;P.forEach((s,j)=>{if(s.k!=='walk')v=j});if(v>=0){const L=P.slice(0,v+1),m=L[v].i;F.push({far:1,L,w:Q.filter(q=>q.i<=m).map(q=>q.w)});c=null;P=P.slice(v+1);Q=Q.filter(q=>q.i>m)}if(P.length||Q.length){if(!c)F.push(c={L:[],w:[]});c.L.push(...P);c.w.push(...Q.map(q=>q.w))}P=[];Q=[]};
 for(let i=a;i<=b;i++){const x=A[i];for(const id of x.lg){const r=RT.legs[id];if(r.p.length>1)P.push({p:r.p,k:lt(id),m:mn(r),l:r.len||0,i})}if(!x.skip){const w=foW({d,m:x,L:[x]},Object.assign(P.slice(),{I:[i]}));if(w)Q.push({w,i});if(!isGo(x))cut()}}
 cut();return F}
const foR=(d,a,b,o)=>({F:foF(d,a,b),I:Array.from({length:b-a+1},(_,j)=>a+j),L:foL(DY[d].L.slice(a,b+1)),fr:stB(d,a,-1),nx:stB(d,b,1),...o});
/* 안쪽 자리들을 잇는 길: 경내 길 자료가 있으면 그 길, 없으면 점선 */
let INX=null;const inX=w=>{if(!INX){INX=[];for(const q of G.in)if(!q.fl)q.v.forEach((v,j)=>INX.push([v.x,v.z,q,j]))}return INX.filter(e=>Math.hypot(e[0]-w[0],e[1]-w[1])<3)},wpP=w=>w.p||(w.p=(()=>{const p=[];for(let j=0;j<w[1].length;j+=2)p.push([w[1][j],w[1][j+1]]);return p})());
const cnP=(a,b)=>{for(const x of inX(a))for(const y of inX(b))if(x[2]===y[2]&&x[3]!==y[3]){const w=x[2].w,i=Math.min(x[3],y[3]),j=Math.max(x[3],y[3]);if(w.length<j)continue;const p=w.slice(i,j).flatMap(wpP);if(p.length>1)return{p:x[3]<y[3]?p:p.slice().reverse()}}const d=Math.hypot(a[0]-b[0],a[1]-b[1]);return d>6&&d<420?{p:[a,b],dot:1}:null};
const plL_=p=>{let n=0;for(let i=1;i<p.length;i++)n+=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);return n};
/* "걷는 순서대로"처럼 차례가 있는 묶음에서 바로 앞 자리 */
const itPv=(q,t,id)=>{const A=itL(q.p,t),i=A.findIndex(x=>x[0]===id),x=A[i];if(!x||!x[2]||!x[1].w||!/순서/.test(x[3].h||''))return null;for(let k=i-1;k>=0&&A[k][3]===x[3];k--)if(A[k][2]&&A[k][1].w)return A[k];return null};
const cnL=(a,b)=>{const c=cnP(a,b);if(!c)return[];const l=plL_(c.p)*(c.dot?1.25:1);return[{p:c.p,k:'walk',m:l/70,l,dot:c.dot}]};
function foD(k){const[t,id]=k.split('|');
 if(t==='p'){const q=plG(id);if(!q)return null;const R=q.rx||[q.m?q.m.i:0,q.m?q.m.i:0],o=foR(q.d,R[0],R[1],{q,grp:1,key:k,t:q.m?q.m.i:null,tn:plN(q),r:170}),W=o.F.length?o.F[o.F.length-1].w:[];o.w=W[W.length-1]||(q.m&&q.m.w)||null;/* 바로 앞에서 그 길을 봤으면 이 장소부터 */if(!o.fr&&q.d>0&&o.L.length)o.fn='숙소';if(q.tv){o.pk='p|'+q.tv.k;o.k0=Math.max(0,o.F.findIndex(f=>f.L.some(s=>s.i>=q.rg[0])||f.w.length&&f===o.F[o.F.length-1]))}return o}
 if(t==='s'){const a=plG(pgP)&&plG(pgP).L.find(a=>a.gid===id);if(!a)return null;const o=foR(a.di,a.i,a.i,{s:id,key:k,tn:mpN(a),r:120});o.w=foW({d:a.di,m:a,L:[a]},o.L);return o}
 if(t==='t'){const n=id.split('-').map(Number),A=DY[n[0]].L,a=A[n[n.length-1]];if(!a)return null;const o=foR(n[0],n.length>2?n[1]:a.i,a.i,{t:a.i,key:k,tn:mpN(a),r:120});if(n.length>2)o.L=foL(A.slice(n[1],n[2]+1));o.w=foW({d:n[0],m:a,L:[a]},o.L);return o}
 if(t==='i'){const q=plG(pgP),x=q&&itL(q.p,pgT).find(x=>x[0]===id),v=x&&itPv(q,pgT,id),L=v?cnL(v[1].w,x[1].w):[];return x&&{i:id,L,w:x[1].w,r:80,m:1.15,...(L.length?{fn:nmS(v[1].n),tn:nmS(x[1].n)}:{})}}
 if(t==='n'){const v=INS&&INS.v[+id],b=v&&+id&&!INS.fl&&INS.w[+id-1]?wpP(INS.w[+id-1]):null,l=b?plL_(b):0;return v&&{n:+id,L:b&&b.length>1?[{p:b,k:'walk',m:l/70,l}]:[],w:INS.fl?null:[v.x,v.z],r:75,m:1.25,...(b?{fn:nmS(INS.v[+id-1].n),tn:nmS(v.n)}:{})}}
 if(t==='f'){const r=FR[+id];return r&&{L:[],w:[r[2],r[3]],r:75,m:1.25}}
 if(t==='k'){const v=/^t-/.test(id)?G.st.p[+id.slice(2)]:/^s-/.test(id)?G.shop.find(s=>s.k===id.slice(2)):(([a,b])=>G.eat[a].v[b])(id.split('-'));if(!v)return null;v.id=id;return{v,L:[],w:v.xz,r:95,m:1}}
 if(t==='g'){const[a,b]=id.split('-').map(Number),x=G.fam[a].v[b];return{g:id,L:[],w:x[3]||null,r:420,m:.28}}
 if(t==='z'){const q=znQ(zk),s=q&&q.s[+id];return s?{zs:+id,L:[],w:null,bx:znB(s),key:k}:null}
 if(t==='y'){const[a,b]=id.split('-').map(Number),q=znQ(zk),x=q&&q.s[a]&&q.s[a].v[b];if(!x)return null;const w=znI(x).w||null,/* 건물까지 그린 칸이 아니면 둘레 길과 역이 보이게 조금 멀리서 */nd=w&&q.at&&have.size&&!have.has(Math.floor(w[0]/1000)+'_'+Math.floor(w[1]/1000));return{zs:a,zi:b,L:[],w,bx:w?null:znB(q.s[a]),r:nd?1000:62,m:nd?/^k[89]/.test(q.k)?.11:.19:1.1,key:k}}
 if(t==='d')return{d:+id,L:foDL(+id),w:null,day:1};return null}
const foHas=e=>{const o=foD(foK(e));return!!(o&&(o.w||o.bx&&o.zi==null||o.L.length||o.F&&o.F.length))};
const foFO=o=>{FO.L=o.L;FO.I=o.I||null;FO.grp=o.grp||0;FO.fr=o.fr||null;FO.nx=o.nx||null;FO.w=o.w;FO.q=o.q||null;FO.s=o.s||'';FO.i=o.i||'';FO.d=o.d??null;FO.g=o.g||'';FO.zs=o.zs??null;FO.zi=o.zi??null};
function foSet(e,q){const k=foK(e),o=foD(k);FO.k=VK+k;foHi(e);if(!o)return;foFO(o);if(o.t!=null&&!ALL)sel=o.t;if(o.n!=null)isel=o.n;if(o.v)pv=o.v.xz?o.v:null;untip();marks();foPin();foCap(o);foCam(o,q);lay()}
/* 번호가 없는 자리(공항, 숙소)도 어디인지 찍어 줘요 */
function foPin(){if(!foO()||FO.vk!==VK)return;const P=(w,t,on)=>CUR.push({x:w[0],z:w[1],n:'●',t:t||'',c:'#4a5562',on,f(){}});if(FO.w&&(FO.k||FO.grp)&&!CUR.some(c=>c.on||c.gp&&Math.hypot(c.x-FO.w[0],c.z-FO.w[1])<30)){const e=FO.k&&foQ(FO.k.slice(VK.length)),k=foK(e||$('#ct')),a=FO.s&&plG(pgP).L.find(a=>a.gid===FO.s)||k[0]==='t'&&DY[+k[2]].L[sel]||FO.grp&&FO.q&&DY[FO.q.d].L[FO.I[FO.I.length-1]];P(FO.w,FO.grp&&FO.q&&(!FO.L.length||a&&!a.no&&!a.lg.length)?plN(FO.q):a?mpN(a):FO.q?FO.q.p.s||FO.q.p.n:'',FO.grp&&FO.L.length?0:1)}else if(pgP&&tab==='day'&&!CUR.length&&!ROUTES.length){const q=plG(pgP),w=pgPt()[0];if(w)P(w,q.p.s||q.p.n,0)}}
/* ---- 지도가 앞 자리에서 이 자리까지 이어서 움직여요 ---- */
function foCam(o,once,hp){const{L,w,r}=o;if(o.bx){WR=null;WK=null;fly(o.bx,{max:2.2,hop:hp});beat();return}if(o.day){WR=null;WK=null;const b=dayBox(o.d);if(b)fly(b,{max:1.7});beat();if(!RM&&L.length)wkGo(L,1,null,.42,1);return}
 let F=(o.F||[]).filter(f=>f.L.length||f.w.length);if(!F.length){if(!L.length&&!w)return;F=[{L,w:w?[w]:[]}]}
 WR=null;const k0=o.pk&&FO.dn===o.pk?Math.min(o.k0||0,F.length-1):0;FO.dn=o.key||'';
 const f=GPS&&GPS.tx!=null&&nowJ().d>=0&&w&&Math.hypot(GPS.tx-w[0],GPS.tz-w[1])<1600&&(o.q?o.q===nwP(o.q.d):o.s&&$('#ct .sx.now.fo'));
 /* 표시는 앞에서 멈춘 자리에 그대로 서 있다가, 거기서부터 걸어요 */
 const s=F.slice(k0).find(f=>f.L.length),p=s&&s.L[0].p[0];if(WK&&(once===2||!p||Math.hypot(WK.x-p[0],WK.z-p[1])>70))WK=null;
 foRun(F,RM||once===2?F.length-1:k0,o,once,f,hp)}
function foRun(F,k,o,once,gps,hp){const f=F[k],end=k===F.length-1,n=f.L.reduce((a,s)=>a+s.l,0),P=f.L.flatMap(s=>s.p),W=f.w,a=W[W.length-1]||P[P.length-1];FO.F=F;if(end&&gps)P.push([GPS.tx,GPS.tz]);
 if(n<28&&!(end&&gps)&&W.every(q=>Math.hypot(q[0]-a[0],q[1]-a[1])<30))at(a[0],a[1],o.r||120,{max:3,min:o.m,ks:.72,hop:hp});else fly(grow(bbox([...P,...W],n>3000?120:22),n>3000?400:80),{max:2.6,ks:.72,hop:hp});beat();
 const nx=()=>{if(foO()&&FO.F===F)foRun(F,k+1,o,once,gps)};if(RM||once===2){if(once===2&&!RM&&f.L.length){const s=f.L[f.L.length-1],q=s.p[s.p.length-1];if(!foGD())WK={x:q[0],z:q[1],k:s.k,i:s.i,rt:1}}return}
 if(f.L.length)wkGo(f.L,end&&!once&&!o.grp?2:1,end?null:nx,f.far?.42:o.grp?.78:1);else if(!end)nx();if(!end&&f.L.length){const g=F[k+1],G_=g.L.flatMap(s=>s.p),W_=g.w,m=g.L.reduce((a,s)=>a+s.l,0),e=W_[W_.length-1]||G_[G_.length-1],pr=n=>{if(!foO()||FO.F!==F||n>60)return;if(an||hop||!bk.ok||job){setTimeout(()=>pr(n+1),50);return}prep(m<28&&W_.every(q=>Math.hypot(q[0]-e[0],q[1]-e[1])<30)?atV(e[0],e[1],o.r||120,{max:3,min:o.m}):boxV(grow(bbox([...G_,...W_],m>3000?120:22),m>3000?400:80),{max:2.6}))};setTimeout(()=>pr(0),60)}}
/* ---- 화면 밖에 있는 앞 장소 · 다음 장소: 길이 화면을 나가는 자리에 이름표 ---- */
let EG=[],EH=[];
function foEg(){EG=[];if(!DY||tab!=='day'||vf||nav||ALL)return;const o=foO()?FO.vk===VK&&FO.I&&FO.I.length?FO:null:pgP&&pgT==='o'?foD('p|'+pgP):null;if(!o||!o.I||!o.I.length)return;const d=pgP?plG(pgP).d:day,A=DY[d].L,a=o.I[0],b=o.I[o.I.length-1],pt=(i,j)=>{const q=[];for(;i<=j;i++)for(const id of A[i].lg)q.push(...RT.legs[id].p);return q},go_=x=>()=>{const k=x.P.k;if(pgP)rtGo(`p/${k}/o`);else if(!foTo('p|'+k)&&!foTo(`t|${d}-${x.i}`))rtGo(`p/${k}/o`)};
 if(o.fr)EG.push({w:o.fr.w,t:'앞: '+mpN(o.fr),p:pt(o.fr.i+1,b),f:go_(o.fr)});if(o.nx)EG.push({w:o.nx.w,t:'다음: '+mpN(o.nx),p:pt(b+1,o.nx.i).reverse(),nx:1,f:go_(o.nx)})}
/* 길을 바깥에서 안쪽으로 따라오다 처음 화면에 들어오는 자리 */
function egPos(){const o=[];if(!EG.length)return o;let CC_=null;const p=pad(),l=p.l-14,t=p.t-8,r=W-p.r+14,b=H-p.b+12,inn=(x,y)=>x>=l&&x<=r&&y>=t&&y<=b;for(const e of EG){const X=sx(e.w[0]),Y=sy(e.w[1]);if(inn(X,Y))continue;let c=null,q=null;for(const a of e.p){const x=sx(a[0]),y=sy(a[1]);if(inn(x,y)){if(!q)break;c=[q[0],q[1],x,y];break}q=[x,y]}if(!c)continue;
  /* 바깥 점과 안쪽 점 사이에서 가장자리에 닿는 자리 */
  let[ax,ay,bx,by]=c,k=0;for(const[v0,v1,m]of[[ax,bx,l],[ax,bx,r],[ay,by,t],[ay,by,b]])if((v0-m)*(v1-m)<0)k=Math.max(k,(m-v0)/(v1-v0));const x=ax+(bx-ax)*k,y=ay+(by-ay)*k,S0=spr(e.t,12.5,e.nx?'#fff':'#39424d',700,''),w=S0.w+19,h=24,vt=Math.min(x-l,r-x)>Math.min(y-t,b-y);CC_=CC_||clus();let L=0,T=0,m=1e9;
  for(const[i,d]of[0,w/2+20,-w/2-20,w*.8+20,-w*.8-20,w+34,-w-34].entries()){const X=Math.max(l,Math.min(r-w,(vt?x+d:x)-w/2)),Y=Math.max(t,Math.min(b-h,(vt?y:y+d*.42)-h/2));let c=i*2+Math.abs((vt?x+d:x)-w/2-X)*.05;for(const q of CC_){if(q.dot)continue;const R=(q.on?17:14)+(q.t?q.w/2-12:0),dx=Math.max(X-q.x,0,q.x-X-w),dy=Math.max(Y-q.y,0,q.y-Y-h),D_=Math.hypot(dx,dy);if(D_<R)c+=40+(R-D_)*4}for(const z of o)if(X<z.l+z.w+4&&X+w>z.l-4&&Y<z.t+h+4&&Y+h>z.t-4)c+=300;if(c<m){m=c;L=X;T=Y}}
  o.push({l:L,t:T,w,h,S0,nx:e.nx,f:e.f,a:Math.atan2(ay-by,ax-bx)})}return o}
function egDraw(){EH=an||hop?[]:egPos();for(const z of EH){g.beginPath();g.roundRect(z.l-1.5,z.t-.5,z.w+3,z.h+3,14);g.fillStyle='#0003';g.fill();g.beginPath();g.roundRect(z.l-1.5,z.t-1.5,z.w+3,z.h+3,14.5);g.fillStyle='#fff';g.fill();g.beginPath();g.roundRect(z.l,z.t,z.w,z.h,13);g.fillStyle=z.nx?'#1b2530':'#dfe4e9';g.fill();g.save();g.translate(z.l+13,z.t+z.h/2);g.rotate(z.a);g.strokeStyle=z.nx?'#fff':'#39424d';g.lineWidth=2.2;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(-4.5,0);g.lineTo(4.5,0);g.moveTo(.8,-3.7);g.lineTo(4.5,0);g.lineTo(.8,3.7);g.stroke();g.restore();g.drawImage(z.S0.c,z.l+18,z.t+z.h/2-z.S0.h/2,z.S0.w,z.S0.h)}}
/* 여행 날 위치를 켜 두면 진짜 내 위치 점이 있어서, 멈춘 뒤에는 표시를 지워요 */
const foGD=()=>GPS&&GPS.tx!=null&&nowJ().d>=0;
/* ---- 움직이는 점: 걷기 · 전철 · 택시마다 다른 그림 ---- */
function wkGo(L,times,cb,sp=1,dy=0){let t=0;const S=L.map(s=>{const c=[0];for(let i=1;i<s.p.length;i++)c.push(c[i-1]+Math.hypot(s.p[i][0]-s.p[i-1][0],s.p[i][1]-s.p[i-1][1]));const d=Math.max(420,Math.min(2300,Math.sqrt(Math.max(.4,s.m))*560)*sp),o={p:s.p,c,k:s.k,i:s.i,t0:t,d,n:c[c.length-1]};t+=d;return o});WR={S,d:t,t:0,n:times,cb,dy};req()}
const wkP=(s,d)=>{const c=s.c;let i=1;while(i<c.length-1&&c[i]<d)i++;const a=s.p[i-1],b=s.p[i],f=Math.max(0,Math.min(1,(d-c[i-1])/Math.max(.01,c[i]-c[i-1])));return[a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f]};
function wkStep(now){const R=WR;if(an||hop){R.t=0;return 1}if(!R.t)R.t=now+180;let t=now-R.t;if(t>=R.d+(R.n>1?0:R.cb?160:500)){if(--R.n>0){R.t=now+650;t=0}else{WR=null;if(R.dy||foGD())WK=null;else if(WK)WK.rt=now;if(R.cb)R.cb();return 1}}t=Math.max(0,t);const s=R.S.find(s=>t<s.t0+s.d)||R.S[R.S.length-1],u=Math.max(0,Math.min(1,(t-s.t0)/s.d)),e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2,m=Math.max(6,s.n*.02),p=wkP(s,s.n*e),q=wkP(s,Math.min(s.n,s.n*e+m)),o=wkP(s,Math.max(0,s.n*e-m));WK={x:p[0],z:p[1],r:Math.atan2(q[0]-o[0],-(q[1]-o[1])),k:s.k,i:s.i};return 1}
/* 아이콘을 지도 위 점에 그리려고 한 번만 바꿔 둬요 */
const icM={};function icP(n){if(icM[n])return icM[n];const P=new Path2D,s=document.getElementById('i-'+n);if(s)for(const e of s.children){const a=k=>+e.getAttribute(k)||0;if(e.tagName==='path')P.addPath(new Path2D(e.getAttribute('d')));else if(e.tagName==='circle'){P.moveTo(a('cx')+a('r'),a('cy'));P.arc(a('cx'),a('cy'),a('r'),0,7)}else if(e.tagName==='rect')P.roundRect(a('x'),a('y'),a('width'),a('height'),a('rx'))}return icM[n]=P}
/* ---- 지도 아래쪽 한 줄: 재생 · 어떻게 가는지 · 내 위치 ---- */
function foCap(q){const e=$('#cpt'),o=[],L=q&&!q.day&&q.L||[];for(const s of L){const k=s.k==='metro'?'train':s.k,l=o[o.length-1];if(l&&l[0]===k&&k==='walk')l[1]+=s.m;else o.push([k,s.m])}const V1=o.filter(x=>x[0]!=='walk'||x[1]>=.8),T=V1.length>(innerWidth<400?3:4)?[...V1.slice(0,2),0,V1[V1.length-1]]:V1,fn=q&&(q.fn||q.fr&&mpN(q.fr))||'',tn=q&&q.tn||'',c=T.map(x=>x?`<span style="--c:${LC[x[0]][2]}">${I(LC[x[0]][0])}${Math.max(1,Math.round(x[1]))}분</span>`:'<i>…</i>').join('')||(fn&&tn&&L.length?'<small>바로 옆이에요</small>':fn&&tn&&fn!==tn&&q.I?'<small>같은 자리예요</small>':''),s1=x=>(fn+tn).length>18?x.split(' · ')[0]:x,h=(tn?`<b>${fn&&fn!==tn&&(s1(fn)+s1(tn)).length<19?E(s1(fn))+' → ':''}${E(s1(tn))}</b>`:'')+(c?`<span class="cpr">${c}</span>`:'');if(e._h!==h){e._h=h;e.innerHTML=h}FO.cp=h;capU()}
function capU(){const o=foO(),c=$('#cap');if(c.hidden===o)c.hidden=!o;$('#cpt').hidden=!FO.cp||MOB2()&&!FO.au;$('#cpg').hidden=!!MOB2()&&nowJ().d<0&&wid==null;$('#cpx').hidden=!MOB2();if(!o)return;const b=$('#cpp'),n=foRows().filter(foHas).length,t=FO.au?'멈춤':'움직임 보기',h=I(FO.au?'pause':'play')+`<b>${t}</b>`;b.hidden=n<2||!!atQ();b.classList.toggle('s',FO.au||!!FO.k);b.setAttribute('aria-pressed',!!FO.au);b.setAttribute('aria-label',t);if(b._h!==h){b._h=h;b.innerHTML=h}}
function foStop(){if(!FO.au)return;FO.au=0;clearInterval(FO.tm);capU()}
function foPlay(){if(FO.au){foStop();return}const R=foRows().filter(foHas);if(R.length<2)return;FO.au=1;let i=R.findIndex(e=>VK+foK(e)===FO.k),t0=0;if(i>=R.length-1)i=-1;
 const nx=()=>{const e=foRows().filter(foHas)[++i];if(!foO()||!e){foStop();return}foScr(e);foSet(e,1);t0=0};nx();if(FO.au)FO.tm=setInterval(()=>{if(!FO.au)return;if(!foO()){foStop();return}if(document.hidden||an||hop||WR||!bk.ok){t0=0;return}const n=performance.now();if(!t0)t0=n;else if(n-t0>(FO.L.length?900:1700))nx()},120)}
/* 맨 위에서는 전체를 보여 주고, 내리면 줄마다 따라가요. 장소 쪽은 앞 장소에서 오는 길부터 보여요 */
function foTop(q,hp){foStop();foHi(null);const o=pgP&&tab==='day'&&pgT==='o'?foD('p|'+pgP):null,g=o&&(o.F.length||o.w)?o:null;if(!g){WR=null;WK=null}
 foFO(g||(tab==='place'&&seg==='zone'&&zs>=0?{L:[],w:null,zs}:{L:[],w:null}));Object.assign(FO,{k:'',top:VK,s:'',i:'',d:null,g:''});if(tab==='day'&&!pgP)sel=-1;if(INS)isel=-1;if(tab==='place')pv=null;untip();marks();foPin();foCap(g);
 if(g)foCam(g,q||1,hp);else if(tab==='day'&&!pgP){lvl=0;follow=true;fly(ALL?allBox():dayBox()||allBox(),{max:1.7,hop:hp});if(!ALL&&!RM){const L=foDL(day);if(L.length)wkGo(L,1,null,.5,1)}}else mpFly({all:1});lay()}
function foGo(f,hp){if(!DY||!foO())return;const c=$('#ct');if(c.scrollTop<18){if(f||FO.top!==VK||FO.k)foTop(0,hp);return}const e=foPick();if(!e){if(f)foTop(0,hp);return}if(!f&&VK+foK(e)===FO.k)return;foSet(e)}
/* 줄이나 지도 번호를 눌렀을 때 */
function foTap(k,y){const e=foQ(k);if(!e||!foO())return 0;foStop();clearTimeout(foAft.t);foSet(e);foHold(y??$('#ct').scrollTop);return 1}
function foTo(k){let e=foQ(k);if(!e&&k[0]==='k'){const x=$('#ct').querySelector(`[data-p="${CSS.escape(k.slice(2))}"]`),d=x&&x.closest('details');if(d){d.open=true;e=x}}if(!e||!foO())return 0;foStop();clearTimeout(foAft.t);foSet(e);foScr(e);return 1}
/* 화면을 그린 뒤마다 */
function foAft(nw){const o=foO();document.body.classList.toggle('spv',spO());document.body.classList.toggle('fow',o&&!MOB2());sizeQ();const lp=foAft.pg,hp=lp&&(tab==='day'&&!vf?(pgP?plG(pgP).d:day)!==lp.d||ALL!==lp.a:0)||!lp;foAft.pg=tab==='day'&&!vf?{k:pgP,d:pgP?plG(pgP).d:day,a:ALL}:null;if(!o){if(FO.vk){foStop();WR=null;if(!nav)WK=null;FO={}}$('#cap').hidden=true;return}
 if(nw||FO.vk!==VK){foStop();const dn=FO.dn;FO={vk:VK,dn};if(tab!=='day'||vf){WR=null;WK=null;FO.dn=''}foCap(null);clearTimeout(foAft.t);const F=opP.f,S0=SC[VK]&&(hsB||tab==='day'&&!pgP);opP.f=0;FOS=performance.now()+150;foAft.t=setTimeout(()=>{if(!foO())return;const c=$('#ct'),td=nowJ().d,bk_=lp&&tab==='day'&&!vf&&!pgP&&(ALL?!lp.a&&foQ('d|'+lp.d):lp.k&&lp.d===day&&foQ('p|'+lp.k))||null,e=bk_||(pgP&&tab==='day'?pgI&&foQ('i|'+pgI)||pgG&&(F||td===day&&!S0)&&foQ('s|'+pgG):tab==='day'&&td>=0&&!S0?ALL?foQ('d|'+td):td===day?c.querySelector('.plc.now')||c.querySelector('.st.now[data-fi]'):null:tab==='place'&&seg==='zone'&&zs>=0&&!hsB?foQ(zo?'y|'+zo:'z|'+zs):pv&&FO.pv===pv?foQ('k|'+pv.id):null);if(bk_){const r=foB(e).getBoundingClientRect(),b=c.getBoundingClientRect();if(r.top<b.top-4||r.bottom>b.bottom+4)foScr(e,1);else foHold(c.scrollTop);foSet(e,2)}else if(e){if(!F&&!pgI)foScr(e,1);else foHold(c.scrollTop);foSet(e)}else foGo(1,hp);capU()},60)}
 else{if(FO.k){const e=foRows().find(e=>VK+foK(e)===FO.k);if(e)foHi(e)}capU()}}
{const c=$('#ct');let t=0,r=0;c.addEventListener('scroll',()=>{if(!foO()||FO.au||performance.now()<FOS)return;if(FO.y!=null){if(Math.abs(c.scrollTop-FO.y)<56)return;FO.y=null}if(!r)r=requestAnimationFrame(()=>{r=0;if(foO())foHi(c.scrollTop<18?null:foPick())});clearTimeout(t);t=setTimeout(()=>{if(!FO.au&&FO.y==null&&performance.now()>=FOS)foGo()},140)},{passive:true});
 for(const e of[c,$('#map')])for(const n of['pointerdown','wheel'])e.addEventListener(n,()=>foStop(),{passive:true});
 $('#cpp').addEventListener('click',()=>foPlay());$('#cpg').addEventListener('click',()=>{cmpOn();locate()})}
/* 크롬처럼 글자판이 화면을 덮기만 하는 폰: 덮인 만큼 글을 더 올릴 수 있게 */
if(window.visualViewport)visualViewport.addEventListener('resize',()=>{const k=typeof inI==='function'&&inI()?Math.max(0,innerHeight-visualViewport.height):0;document.documentElement.style.setProperty('--kb',(k>120?k:0)+'px')});
