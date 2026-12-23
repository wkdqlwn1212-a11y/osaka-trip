/* ===== 위는 지도, 아래는 글 (휴대폰) =====
   글을 내리면 지도가 그 자리로 따라가고, 앞 자리에서 어떻게 가는지 점이 길을 따라 움직여 보여 줘요.
   snap: half = 위 지도 · 아래 글(기본) / full = 글만 / peek = 지도만 */
let BMd='half',DRG=0,WR=null,FO={},FOS=0;
const spP=()=>innerHeight>=480&&(tab==='day'?!vf:tab==='place'&&(!!INS||/^(eat|shop|near|fam)$/.test(seg)));
const spO=()=>MOB2()&&snap==='half'&&!nav&&!on3()&&spP(),BS=()=>MOB2()?spP()?BMd:'full':snap;
const mapH=()=>Math.round(Math.max(196,Math.min(330,innerHeight*.345)))+sat();
/* 지도 그림판도 보이는 만큼만: 휴대폰이 덜 바빠서 더 매끄러워요 */
function spH(){return spO()&&!DRG?mapH()+8:innerHeight}
function sizeH(){const h=spH();if(h===H)return;const q=(h-H)/2;H=h;cv.height=Math.round(H*D);cv.style.height=H+'px';V.z+=q/V.s;if(an&&an.f){const f=an.f;an.f=k=>{const p=f(k);return p&&[p[0],p[1]+q/p[2],p[2]]};if(an.z1!=null)an.z1+=q/an.s1}if(hop)hop.z+=q/hop.s;far.old=1;dirty()}
function sizeQ(){clearTimeout(sizeQ.t);if(spH()>=H)sizeH();else sizeQ.t=setTimeout(sizeH,300)}
/* ---- 글의 줄 ---- */
const foRows=()=>{if(vf&&tab==='day')return[];const q=ALL&&tab==='day'?'.dyx':'.plc:not(.off),.it>[data-io],.sx:not(.skip),.st[data-fi]:not(.skip),.rw.kr,.rw[data-fr],.fmr,.ir,.sp[data-p],details[open] .rw[data-p]';return[...$('#ct').querySelectorAll(q)].filter(e=>e.offsetHeight>0)};
const foK=e=>{const d=e.dataset;return e.classList.contains('dyx')?'d|'+e.firstElementChild.dataset.day:d.io?'i|'+d.io:d.in!=null?'n|'+d.in:d.fr!=null?'f|'+d.fr:d.fm2?'g|'+d.fm2:d.p?'k|'+d.p:e.classList.contains('sx')?'s|'+d.g:d.k?'t|'+d.k:d.gk?'t|'+d.gk+'-'+d.fi:d.rt?'p|'+d.rt.split('/')[1]:''};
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
function foD(k){const[t,id]=k.split('|');
 if(t==='p'){const q=plG(id);if(!q)return null;const L=foL(q.L);return{q,t:L.I.length?L.I[L.I.length-1]:q.m?q.m.i:null,L,w:foW(q,L),r:170}}
 if(t==='s'){const a=plG(pgP)&&plG(pgP).L.find(a=>a.gid===id);if(!a)return null;const L=foL([a]);return{s:id,L,w:foW({d:a.di,m:a,L:[a]},L),r:120}}
 if(t==='t'){const n=id.split('-').map(Number),A=DY[n[0]].L,a=A[n[n.length-1]];if(!a)return null;const L=foL(n.length>2?A.slice(n[1],n[2]+1):[a]);return{t:a.i,L,w:foW({d:n[0],m:a,L:[a]},L),r:120}}
 if(t==='i'){const x=plG(pgP)&&itL(plG(pgP).p,pgT).find(x=>x[0]===id);return x&&{i:id,L:[],w:x[1].w,r:80,m:1.15}}
 if(t==='n'){const v=INS&&INS.v[+id];return v&&{n:+id,L:[],w:INS.fl?null:[v.x,v.z],r:75,m:1.25}}
 if(t==='f'){const r=FR[+id];return r&&{L:[],w:[r[2],r[3]],r:75,m:1.25}}
 if(t==='k'){const v=/^t-/.test(id)?G.st.p[+id.slice(2)]:/^s-/.test(id)?G.shop.find(s=>s.k===id.slice(2)):(([a,b])=>G.eat[a].v[b])(id.split('-'));if(!v)return null;v.id=id;return{v,L:[],w:v.xz,r:95,m:1}}
 if(t==='g'){const[a,b]=id.split('-').map(Number),x=G.fam[a].v[b];return{g:id,L:[],w:x[3]||null,r:420,m:.28}}
 if(t==='d')return{d:+id,L:foDL(+id),w:null,day:1};return null}
const foHas=e=>{const o=foD(foK(e));return!!(o&&(o.w||o.L.length))};
function foSet(e,q){const k=foK(e),o=foD(k);FO.k=VK+k;foHi(e);if(!o)return;FO.L=o.L;FO.I=o.L.I||null;FO.w=o.w;FO.q=o.q||null;FO.s=o.s||'';FO.i=o.i||'';FO.d=o.d??null;FO.g=o.g||'';if(o.t!=null&&!ALL)sel=o.t;if(o.n!=null)isel=o.n;if(o.v)pv=o.v.xz?o.v:null;untip();marks();foPin();foCam(o,q);foCap(o.L,o.day);lay()}
/* 번호가 없는 자리(공항, 숙소)도 어디인지 찍어 줘요 */
function foPin(){if(!spO()||FO.vk!==VK)return;const P=(w,t,on)=>CUR.push({x:w[0],z:w[1],n:'●',t:t||'',c:'#4a5562',on,f(){}});if(FO.k&&FO.w&&!CUR.some(c=>c.on)){const e=foQ(FO.k.slice(VK.length)),k=foK(e||$('#ct')),a=FO.s&&plG(pgP).L.find(a=>a.gid===FO.s)||k[0]==='t'&&DY[+k[2]].L[sel];P(FO.w,a?short(a):FO.q?FO.q.p.s||FO.q.p.n:'',1)}else if(pgP&&tab==='day'&&!CUR.length&&!ROUTES.length){const q=plG(pgP),w=pgPt()[0];if(w)P(w,q.p.s||q.p.n,0)}}
function foCam(o,once){WR=null;WK=null;const{L,w,r}=o,n=L.reduce((a,s)=>a+s.l,0),P=[];
 if(o.day){const b=dayBox(o.d);if(b)fly(b,{max:1.7});beat();if(!RM&&L.length)wkGo(L,1,null,.42);return}
 for(const s of L)P.push(...s.p);if(w)P.push(w);if(!P.length)return;const f=GPS&&GPS.tx!=null&&nowJ().d>=0&&w&&Math.hypot(GPS.tx-w[0],GPS.tz-w[1])<1600&&(o.q?o.q===nwP(o.q.d):o.s&&$('#ct .sx.now.fo'));if(f)P.push([GPS.tx,GPS.tz]);
 if(n<28&&!f){if(w)at(w[0],w[1],r,{max:3,min:o.m});beat();return}
 fly(grow(bbox(P,n>3000?120:22),n>3000?400:80),{max:2.6});beat();if(RM||!L.length)return;
 const far=n>1300&&w;wkGo(L,once||far?1:2,far?()=>{if(spO()&&FO.w===w){at(w[0],w[1],r,{max:2.4});beat()}}:null,1)}
/* ---- 움직이는 점: 걷기 · 전철 · 택시마다 다른 그림 ---- */
function wkGo(L,times,cb,sp=1){let t=0;const S=L.map(s=>{const c=[0];for(let i=1;i<s.p.length;i++)c.push(c[i-1]+Math.hypot(s.p[i][0]-s.p[i-1][0],s.p[i][1]-s.p[i-1][1]));const d=Math.max(420,Math.min(2300,Math.sqrt(Math.max(.4,s.m))*560)*sp),o={p:s.p,c,k:s.k,t0:t,d,n:c[c.length-1]};t+=d;return o});WR={S,d:t,t:0,n:times,cb};req()}
const wkP=(s,d)=>{const c=s.c;let i=1;while(i<c.length-1&&c[i]<d)i++;const a=s.p[i-1],b=s.p[i],f=Math.max(0,Math.min(1,(d-c[i-1])/Math.max(.01,c[i]-c[i-1])));return[a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f]};
function wkStep(now){const R=WR;if(an||hop){R.t=0;return 1}if(!R.t)R.t=now+180;let t=now-R.t;if(t>=R.d+(R.n>1?0:500)){if(--R.n>0){R.t=now+650;t=0}else{WR=null;WK=null;if(R.cb)R.cb();return 1}}t=Math.max(0,t);const s=R.S.find(s=>t<s.t0+s.d)||R.S[R.S.length-1],u=Math.max(0,Math.min(1,(t-s.t0)/s.d)),e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2,m=Math.max(6,s.n*.02),p=wkP(s,s.n*e),q=wkP(s,Math.min(s.n,s.n*e+m)),o=wkP(s,Math.max(0,s.n*e-m));WK={x:p[0],z:p[1],r:Math.atan2(q[0]-o[0],-(q[1]-o[1])),k:s.k};return 1}
/* 아이콘을 지도 위 점에 그리려고 한 번만 바꿔 둬요 */
const icM={};function icP(n){if(icM[n])return icM[n];const P=new Path2D,s=document.getElementById('i-'+n);if(s)for(const e of s.children){const a=k=>+e.getAttribute(k)||0;if(e.tagName==='path')P.addPath(new Path2D(e.getAttribute('d')));else if(e.tagName==='circle'){P.moveTo(a('cx')+a('r'),a('cy'));P.arc(a('cx'),a('cy'),a('r'),0,7)}else if(e.tagName==='rect')P.roundRect(a('x'),a('y'),a('width'),a('height'),a('rx'))}return icM[n]=P}
/* ---- 지도 아래쪽 한 줄: 재생 · 어떻게 가는지 · 내 위치 ---- */
function foCap(L,day){const e=$('#cpt'),o=[];if(!day)for(const s of L){const k=s.k==='metro'?'train':s.k,l=o[o.length-1];if(l&&l[0]===k&&k==='walk')l[1]+=s.m;else o.push([k,s.m])}const V1=o.filter(x=>x[0]!=='walk'||x[1]>=.8),T=V1.length>4?[...V1.slice(0,2),0,V1[V1.length-1]]:V1,h=T.map(x=>x?`<span style="--c:${LC[x[0]][2]}">${I(LC[x[0]][0])}${Math.max(1,Math.round(x[1]))}분</span>`:'<i>…</i>').join('');if(e._h!==h){e._h=h;e.innerHTML=h}e.hidden=!h;capU()}
function capU(){const o=spO(),c=$('#cap');if(c.hidden===o)c.hidden=!o;if(!o)return;const b=$('#cpp'),n=foRows().filter(foHas).length,t=FO.au?'멈춤':$('#cpt').hidden&&!FO.k?ALL?'닷새 움직임 보기':tab==='day'&&!pgP?'하루 움직임 보기':'차례로 보기':'이어 보기',h=I(FO.au?'pause':'play')+`<b>${t}</b>`;b.hidden=n<2;b.classList.toggle('s',!$('#cpt').hidden);b.setAttribute('aria-pressed',!!FO.au);b.setAttribute('aria-label',t);if(b._h!==h){b._h=h;b.innerHTML=h}}
function foStop(){if(!FO.au)return;FO.au=0;clearInterval(FO.tm);capU()}
function foPlay(){if(FO.au){foStop();return}const R=foRows().filter(foHas);if(R.length<2)return;FO.au=1;let i=R.findIndex(e=>VK+foK(e)===FO.k),t0=0;if(i>=R.length-1)i=-1;
 const nx=()=>{const e=foRows().filter(foHas)[++i];if(!spO()||!e){foStop();return}foScr(e);foSet(e,1);t0=0};nx();if(FO.au)FO.tm=setInterval(()=>{if(!FO.au)return;if(!spO()){foStop();return}if(document.hidden||an||hop||WR||!bk.ok){t0=0;return}const n=performance.now();if(!t0)t0=n;else if(n-t0>(FO.L.length?900:1700))nx()},120)}
/* 맨 위에서는 전체를 보여 주고, 내리면 줄마다 따라가요 */
function foTop(){foStop();foHi(null);WR=null;WK=null;Object.assign(FO,{k:'',top:VK,L:[],I:null,w:null,q:null,s:'',i:'',d:null,g:''});if(tab==='day'&&!pgP)sel=-1;if(INS)isel=-1;if(tab==='place')pv=null;untip();marks();foPin();foCap([]);
 if(tab==='day'&&!pgP){lvl=0;follow=true;fly(ALL?allBox():dayBox()||allBox(),{max:1.7});if(!ALL&&!RM){const L=foDL(day);if(L.length)wkGo(L,1,null,.5)}}else mpFly({all:1});lay()}
function foGo(f){if(!DY||!spO())return;const c=$('#ct');if(c.scrollTop<18){if(f||FO.top!==VK||FO.k)foTop();return}const e=foPick();if(!e){if(f)foTop();return}if(!f&&VK+foK(e)===FO.k)return;foSet(e)}
/* 줄이나 지도 번호를 눌렀을 때 */
function foTap(k,y){const e=foQ(k);if(!e||!spO())return 0;foStop();clearTimeout(foAft.t);foSet(e);foHold(y??$('#ct').scrollTop);return 1}
function foTo(k){let e=foQ(k);if(!e&&k[0]==='k'){const x=$('#ct').querySelector(`[data-p="${CSS.escape(k.slice(2))}"]`),d=x&&x.closest('details');if(d){d.open=true;e=x}}if(!e||!spO())return 0;foStop();clearTimeout(foAft.t);foSet(e);foScr(e);return 1}
/* 화면을 그린 뒤마다 */
function foAft(nw){const o=spO();document.body.classList.toggle('spv',o);sizeQ();if(!o){if(FO.vk){foStop();WR=null;if(!nav)WK=null;FO={}}$('#cap').hidden=true;if(/^글을 내리면/.test($('#msg').textContent))$('#msg').hidden=true;return}
 if(!foAft.h&&!SIM){foAft.h=1;if(!LS.g('osk-sph')){LS.s('osk-sph',1);setTimeout(()=>{if(spO())say('글을 내리면 지도가 따라 움직여요')},1400)}}
 if(nw||FO.vk!==VK){foStop();FO={vk:VK};WR=null;WK=null;foCap([]);clearTimeout(foAft.t);const F=opP.f,S0=SC[VK]&&(hsB||tab==='day'&&!pgP);opP.f=0;FOS=performance.now()+150;foAft.t=setTimeout(()=>{if(!spO())return;const c=$('#ct'),td=nowJ().d,e=pgP&&tab==='day'?pgI&&foQ('i|'+pgI)||pgG&&(F||td===day&&!S0)&&foQ('s|'+pgG):tab==='day'&&td>=0&&!S0?ALL?foQ('d|'+td):td===day?c.querySelector('.plc.now')||c.querySelector('.st.now[data-fi]'):null:pv&&FO.pv===pv?foQ('k|'+pv.id):null;if(e){if(!F&&!pgI)foScr(e,1);else foHold(c.scrollTop);foSet(e)}else foGo(1);capU()},60)}
 else{if(FO.k){const e=foRows().find(e=>VK+foK(e)===FO.k);if(e)foHi(e)}capU()}}
{const c=$('#ct');let t=0,r=0;c.addEventListener('scroll',()=>{if(!spO()||FO.au||performance.now()<FOS)return;if(FO.y!=null){if(Math.abs(c.scrollTop-FO.y)<56)return;FO.y=null}if(!r)r=requestAnimationFrame(()=>{r=0;if(spO())foHi(c.scrollTop<18?null:foPick())});clearTimeout(t);t=setTimeout(()=>{if(!FO.au&&FO.y==null&&performance.now()>=FOS)foGo()},140)},{passive:true});
 for(const e of[c,$('#map')])for(const n of['pointerdown','wheel'])e.addEventListener(n,()=>foStop(),{passive:true});
 $('#cpp').addEventListener('click',()=>foPlay());$('#cpg').addEventListener('click',()=>{cmpOn();locate()})}
/* 크롬처럼 글자판이 화면을 덮기만 하는 폰: 덮인 만큼 글을 더 올릴 수 있게 */
if(window.visualViewport)visualViewport.addEventListener('resize',()=>{const k=typeof inI==='function'&&inI()?Math.max(0,innerHeight-visualViewport.height):0;document.documentElement.style.setProperty('--kb',(k>120?k:0)+'px')});
