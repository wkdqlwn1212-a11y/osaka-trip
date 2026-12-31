/* ===== 지도 엔진: 1km 타일(건물·길·가게)을 이어 그리고, 손가락으로 자유롭게 움직여요 ===== */
const $=s=>document.querySelector(s),E=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const A64='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_',DV=new Uint8Array(128);for(let i=0;i<64;i++)DV[A64.charCodeAt(i)]=i;
const dc=s=>{const o=[];let i=0;const n=s.length;while(i<n){let v=0,sh=0,c;do{c=DV[s.charCodeAt(i++)];v|=(c&31)<<sh;sh+=5}while(c&32);o.push(v&1?-((v+1)>>1):v>>1)}return o};
/* 점 묶음 → Path2D. pre=1이면 앞에 종류 숫자가 하나 더 있어요 */
function mk(str,close,pre,cls){const a=dc(str),out={};let i=0;while(i<a.length){const t=pre?a[i++]:0,n=a[i++];const k=cls?cls(t):0;const P=out[k]||(out[k]=new Path2D);let x=0,z=0;for(let j=0;j<n;j++){x+=a[i++];z+=a[i++];j?P.lineTo(x,z):P.moveTo(x,z)}if(close)P.closePath()}return out}
const one=(s,c)=>s?mk(s,c)[0]:null;
/* 125m 칸마다 묶고 범위를 적어 두어, 화면에 걸친 묶음만 그려요 */
function mkC(str,close,pre,cls,cw=250){const a=dc(str),M=new Map;let i=0;while(i<a.length){const t=pre?a[i++]:0,n=a[i++],k=cls?cls(t):0;const key=k+'|'+Math.floor(a[i]/cw)+'|'+Math.floor(a[i+1]/cw);let c=M.get(key);if(!c)M.set(key,c={k,P:new Path2D,b:[1e9,1e9,-1e9,-1e9]});const P=c.P,b=c.b;let x=0,z=0;for(let j=0;j<n;j++){x+=a[i++];z+=a[i++];j?P.lineTo(x,z):P.moveTo(x,z);if(x<b[0])b[0]=x;if(z<b[1])b[1]=z;if(x>b[2])b[2]=x;if(z>b[3])b[3]=z}if(close)P.closePath()}return[...M.values()]}
const C={sea:'#a9d2ec',land:'#f4f1ea',mt:'#d5e3c6',g:{1:'#bcd9ab',2:'#d2e7c3',3:'#efe8dc',4:'#d9d5cf',5:'#ece2d0'},w:'#a9d2ec',b:['#eae7e0','#ece7dd','#ebe4df','#e6e8eb','#e7e5ea','#ece9e2'],bs:['#dbd6cc','#ddd6c9','#dcd3cc','#d3d8dd','#d7d4dd','#dcd7cd']};
const cv=$('#cv'),g=cv.getContext('2d',{alpha:false});let W=1,H=1,D=1;
const V={x:20,z:-100,s:.5},SMIN=.0026,SMAX=11;
let BASE=null;const TL=new Map,MID=new Map;let have=new Set,haveM=new Set,MX=new Set,q=[],busy=0;
const MOB=matchMedia('(max-width:819px)').matches;
function want(kind,k){const M=kind==='t'?TL:MID;let t=M.get(k);if(t){t.u=performance.now();return t}
 if(!(kind==='t'?have:haveM).has(k))return null;t={k,st:0,u:performance.now()};M.set(k,t);q.push([kind,k,t]);pump();return t}
function pump(){while(busy<6&&q.length){const[kind,k,t]=q.pop();busy++;fetch(`data/m2/${kind==='t'?'':'m'}${k}${kind!=='t'&&MX.has(k)?'n':''}.json`).then(r=>r.json()).then(j=>{kind==='t'?parse(t,j):parseM(t,j);t.st=1;LAY=1;dirty();cmLate();if(window.N3up)N3up()}).catch(()=>{(kind==='t'?TL:MID).delete(k)}).finally(()=>{busy--;pump()})}
 if(TL.size>(MOB?90:200)){const L=[...TL.values()].sort((a,b)=>a.u-b.u);for(const t of L.slice(0,20))if(t.st)TL.delete(t.k)}}
function parse(t,j){const[a,b]=t.k.split('_').map(Number);t.ox=a*1000;t.oz=b*1000;
 if(j.g)t.g=mkC(j.g,1,1,c=>c,500);if(j.w)t.w=mkC(j.w,1,0,0,500);if(j.b){t.rb=j.b;t.b=mkC(j.b,1,1,v=>v&7);const O=[1,3,4,2,5,0];t.b.sort((a,b)=>O[a.k]-O[b.k])}t.r={};for(const c in j.r||{})t.r[c]=mkC(j.r[c],0,0,0,500);
 t.p=j.p||[];t.n=j.n||[];t.x=j.x||[];t.s=j.s||[]}
function parseM(t,j){const[a,b]=t.k.split('_').map(Number);for(const k of['r2','r3'])t[k]=j[k]?mkC(j[k],0,0,0,2000):null;for(const k of['w','pk'])t[k]=j[k]?mkC(j[k],1,0,0,2000):null;t.pl=[]}
/* ---- 그리기: 뒤에서 한 장을 다 그린 뒤 바꿔 끼워서 끊기지 않아요 ---- */
const mkc=()=>{const c=document.createElement('canvas');return{c,g:c.getContext('2d',{alpha:false}),ok:0}};
let bk=mkc(),nx=mkc(),sb=mkc(),far=mkc(),fx=mkc(),mb=mkc(),pre=mkc(),md=mkc(),PQ=[],mk0='',job=null,dt=0,fade=0,hop=null;
const MG=1.36,PR=document.createElement('canvas').getContext('2d');let LAY=0;/* PR: 그린 만큼 바로바로 마무리해서 한 번에 멈칫하지 않게 */
function dirty(){dt=1;req()}
function tilesOK(x,z,s){const w=W/2/s,h=H/2/s;let ok=1;if(s>=.17){for(let a=Math.floor((x-w)/1000);a<=Math.floor((x+w)/1000);a++)for(let b=Math.floor((z-h)/1000);b<=Math.floor((z+h)/1000);b++){const t=want('t',a+'_'+b);if(t&&!t.st)ok=0}}else if(s>=.045)for(let a=Math.floor((x-w)/8000);a<=Math.floor((x+w)/8000);a++)for(let b=Math.floor((z-h)/8000);b<=Math.floor((z+h)/8000);b++){const t=want('m',a+'_'+b);if(t&&!t.st)ok=0}return ok}
function* paint(B,vx,vz,s,w,h,lite){const c=B.g,S=s*D;B.c.width=Math.round(w*D);B.c.height=Math.round(h*D);const cw=B.c.width/2,ch=B.c.height/2;
 const X0=vx-w/2/s,X1=vx+w/2/s,Z0=vz-h/2/s,Z1=vz+h/2/s;let ux=0,uz=0,uu=1;
 const T=(u,ox=0,oz=0)=>{ux=ox;uz=oz;uu=u;c.setTransform(S*u,0,0,S*u,cw+(ox-vx)*S,ch+(oz-vz)*S)};
 const vis=b=>ux+b[2]*uu>X0-8&&ux+b[0]*uu<X1+8&&uz+b[3]*uu>Z0-8&&uz+b[1]*uu<Z1+8;
 const st=(L,col,m,px,cap)=>{if(!L)return;c.strokeStyle=col;c.lineWidth=Math.max(m,px/s)/uu;c.lineCap=cap||'round';c.lineJoin='round';for(const q of L)if(vis(q.b))c.stroke(q.P)};
 const fi=(L,col,r)=>{if(!L)return;c.fillStyle=col;for(const q of L)if(vis(q.b))c.fill(q.P,r||'nonzero')};
 c.setTransform(1,0,0,1,0,0);c.fillStyle=C.land;c.fillRect(0,0,B.c.width,B.c.height);if(!BASE)return;
 {const x=BASE.ex;if(x&&(X0<x[0]||Z0<x[1]||X1>x[2]||Z1>x[3])){/* 자료 바깥도 땅과 바다로 채워요 */c.fillStyle=C.sea;c.fillRect(0,0,B.c.width,B.c.height);T(2);fi(BASE.ol,C.mt);T(1);c.fillStyle=C.land;for(const q of[x,...BASE.xs||[]])c.fillRect(q[0],q[1],q[2]-q[0],q[3]-q[1])}}
 T(2);fi(BASE.mt,C.mt,'evenodd');if(ATP){T(1);/* 가까이 볼수록 색을 엷게 */const af=s<.1?1:s>.55?.2:1-(s-.1)/.45*.8;for(const q of ATP){c.globalAlpha=q.a*af;c.fillStyle=q.c;c.fill(q.P,'evenodd')}c.globalAlpha=1;T(2)}fi(BASE.sea,C.sea,'evenodd');fi(BASE.pk,C.g[2]);fi(BASE.w,C.w,'evenodd');yield;
 const det=!lite&&s>=.17,ms=[],ts=[];
 if(s>=.045){for(let a=Math.floor(X0/8000);a<=Math.floor(X1/8000);a++)for(let b=Math.floor(Z0/8000);b<=Math.floor(Z1/8000);b++){const t=want('m',a+'_'+b);if(t&&t.st)ms.push(t)}}
 if(det)for(let a=Math.floor(X0/1000);a<=Math.floor(X1/1000);a++)for(let b=Math.floor(Z0/1000);b<=Math.floor(Z1/1000);b++){const t=want('t',a+'_'+b);if(t&&t.st)ts.push(t)}
 T(1);for(const t of ms){fi(t.pk,C.g[2]);fi(t.w,C.w,'evenodd')}yield;
 for(const t of ts){T(.5,t.ox,t.oz);if(t.g)for(const q of t.g)if(vis(q.b)){c.fillStyle=C.g[q.k]||C.g[2];c.fill(q.P)}fi(t.w,C.w);yield}
 if(s>.02){T(2);c.setLineDash([Math.max(3,5/s/2),Math.max(3,5/s/2)]);st(BASE.u,'#b9b3cc',2,1.6,'butt');c.setLineDash([])}
 if(!det||s<.6){T(1);for(const t of ms){st(t.r3,'#dcd5c8',7,s>.12?2:1);st(t.r2,'#d8c79f',10,s>.1?2.6:1.2)}yield;for(const t of ms){st(t.r3,'#fff',5,s>.12?1.2:.5);st(t.r2,'#fff1c9',8,s>.1?1.8:.8)}yield;
  if(!ATP||s>.032){c.globalAlpha=ATP&&s<.08?.55:1;T(2);st(BASE.r1,'#e0cb9a',13,s>.06?3.2:1.3);st(BASE.r1,'#fff0c9',11,s>.06?2.2:.8);c.globalAlpha=1}}
 yield;
 if(ts.length){const W0={3:[7,'#ddd6ca','#fff',1.6],5:[4,'#e4ded3','#fdfcf9',.8],4:[7,'#ecd0bf','#fff3ec',1.8],2:[10,'#d8d0c2','#fffdf8',2.4],1:[17,'#e0d0a6','#fff4d8',3.4]};
  for(const t of ts){T(.5,t.ox,t.oz);if(s>1){st(t.r[6],'#e6ddcf',2.4,1);c.setLineDash([6/s,6/s]);st(t.r[8],'#a690d6',2.2,1.6,'butt');c.setLineDash([])}
   for(const k of[5,3,4,2,1])if(!(k==5&&s<.6))st(t.r[k],W0[k][1],W0[k][0]+1.4,W0[k][3]+1.2);yield}
  for(const t of ts){T(.5,t.ox,t.oz);for(const k of[5,3,4,2,1])if(!(k==5&&s<.6))st(t.r[k],W0[k][2],W0[k][0],W0[k][3]);yield}
  /* 건물 */
  if(s>=.25){let n=0;for(const t of ts){if(!t.b)continue;for(const q of t.b){T(.5,t.ox,t.oz);if(!vis(q.b))continue;const P=q.P,k=q.k;c.fillStyle=C.b[k];c.globalAlpha=k==5?.6:1;c.fill(P);c.globalAlpha=1;if(s>.7){c.lineJoin='round';c.strokeStyle=C.bs[k];c.lineWidth=Math.max(.24,.8/s)*2;c.stroke(P)}if(++n%4==0)yield}}yield}
  /* 횡단보도·계단 */
  if(s>1.3)for(const t of ts){T(.5,t.ox,t.oz);if(t.r[9]){c.setLineDash([1.2,1.2]);st(t.r[9],'#ffffff',3.4,3,'butt');c.setLineDash([])}if(t.r[7]){st(t.r[7],'#fff',4,4,'butt');c.setLineDash([1.6,1.6]);st(t.r[7],'#b0764a',3,3,'butt');c.setLineDash([])}}
  yield}
 T(2);c.globalAlpha=ATP&&s<.08?.42:1;st(BASE.l,'#8b919b',3,s>.25?2.6:1.3,'butt');if(s>.25){const d=3/Math.max(s,.5)*2;c.setLineDash([d,d]);st(BASE.l,'#f7f7f7',2,1.4,'butt');c.setLineDash([])}
 c.globalAlpha=det&&s>.6?.55:ATP&&s<.08?.35:1;st(BASE.r0,'#dbb98f',18,s>.05?3.4:1.4);st(BASE.r0,'#f8e0c0',15,s>.05?2.2:.8);c.globalAlpha=1;if(s>.05)st(BASE.tax,'#d3d7dc',20,1,'butt');st(BASE.run,'#c9cdd3',50,2,'butt');if(s>.04){fi(BASE.tm,C.b[2]||'#e4d8c6');st(BASE.tm,'#c3b49a',1,1,'butt')}}
const ease=k=>k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2,out3=k=>1-Math.pow(1-k,3);
function done(){const B=job.B;Object.assign(B,job.v,{ok:1,old:0});if(B===nx){[bk,nx]=[nx,bk];LAY=1;fade=(nx.ok||sb.use)&&!ges&&!vel?performance.now():0;if(hop){V.x=hop.x;V.z=hop.z;V.s=hop.s;hop=null}}else if(B===fx)[far,fx]=[fx,far];job=null}
function tick(now){raf=0;if(on3()&&N3X&&N3.ok)return;
 if(an){if(an.wait){if(an.md&&!job){const q=an.md;an.md=null;job={v:q,it:paint(md,q.x,q.z,q.s,q.w,q.h,1),B:md}}if(now-an.wait>(an.wm?480:260)||!an.md&&(!job||job.B!==fx&&job.B!==md)){an.wait=0;an.t=now}}
  if(!an.wait){const k=Math.max(0,Math.min(1,(now-an.t)/an.d)),p=(()=>{try{return an.f(an.lin?k:ease(k))}catch(e){return null}})();if(!p){an=null;req();return}V.x=p[0];V.z=p[1];V.s=p[2];if(k>=1){const cb=an.cb;an=null;settle();cb&&cb()}}req()}
 if(vel){V.x-=vel.x/V.s;V.z-=vel.z/V.s;vel.x*=.93;vel.z*=.93;if(Math.hypot(vel.x,vel.z)<.25){vel=null;settle()}req()}
 if(GPS&&GPS.t1){const k=Math.max(0,Math.min(1,(now-GPS.t1)/900)),e=ease(k);GPS.x=GPS.fx+(GPS.tx-GPS.fx)*e;GPS.z=GPS.fz+(GPS.tz-GPS.fz)*e;if(k>=1)GPS.t1=0;req()}
 /* 뒤에서 새 그림 준비 */
 const mv=ges||(an&&!an.wait)||vel;
 const hw=hop&&!tilesOK(hop.x,hop.z,hop.s)&&now-(hop.t||(hop.t=now))<900;if(hw)req();
 /* 날아가는 동안에는 도착할 화면을 미리 그려요 */
 const dv=an&&!an.wait&&an.s1&&!an.lin?an:null,same=(B,x,z,q)=>B.ok&&B.x===x&&B.z===z&&B.s===q;
 if(an&&!an.wait&&an.md&&!job){const q=an.md;an.md=null;job={v:q,it:paint(md,q.x,q.z,q.s,q.w,q.h,1),B:md}}
 const need=!hw&&hop||dt||!bk.ok||(dv?!same(bk,dv.x1,dv.z1,dv.s1):Math.abs(V.x-bk.x)*V.s>W*(MG-1)*.38||Math.abs(V.z-bk.z)*V.s>H*(MG-1)*.38||V.s/bk.s>1.5||V.s/bk.s<.72);
 if(need&&!job&&!fade&&dt!==2){dt=0;const v=hop?{x:hop.x,z:hop.z,s:hop.s}:dv?{x:dv.x1,z:dv.z1,s:dv.s1}:{x:V.x,z:V.z,s:V.s};v.w=Math.ceil(W*MG);v.h=Math.ceil(H*MG);
  if(!hop&&vel){v.x-=vel.x/V.s*8;v.z-=vel.z/V.s*8}
  job={v,it:paint(nx,v.x,v.z,v.s,v.w,v.h),B:nx}}
 if(job){const t0=performance.now();let r,n=0;do{r=job.it.next()}while(!r.done&&++n<(mv||WR?9:26)&&performance.now()-t0<(mv||WR?7:22));PR.drawImage(job.B.c,0,0,1,1,0,0,1,1);if(r.done){done();
   if(!an&&!ges&&(!far.ok||far.old||Math.abs(V.x-far.x)*V.s>W*1.1||Math.abs(V.z-far.z)*V.s>H*1.1||V.s/far.s>7||V.s/far.s<2)){const s=V.s/3.4,v={x:V.x,z:V.z,s,w:Math.ceil(W*1.1),h:Math.ceil(H*1.1)};job={v,it:paint(fx,v.x,v.z,s,v.w,v.h,1),B:fx}}}req()}
 else if(!mv&&PQ.length&&!an&&!hop&&!dt&&!fade){const q=PQ.shift();if(tilesOK(q.v.x,q.v.z,q.v.s)||q.n>40){job={v:q.v,it:paint(q.B,q.v.x,q.v.z,q.v.s,q.v.w,q.v.h,q.l),B:q.B}}else{q.n=(q.n||0)+1;PQ.unshift(q)}req()}
 else if(!mv&&MN&&MN.k!==mk0&&BASE){mk0=MN.k;const v={x:MN.x,z:MN.z,s:MN.s,w:MN.w,h:MN.h};job={v,it:paint(mb,v.x,v.z,v.s,v.w,v.h,1),B:mb};req()}
 if(LAY&&!ges&&!vel&&(!an||an.lin&&now-lat>900)){LAY=0;mini();lay()}
 g.setTransform(1,0,0,1,0,0);g.fillStyle=C.land;g.fillRect(0,0,cv.width,cv.height);
 const put=(B,a)=>{if(!B.ok)return;const k=V.s/B.s,w=B.c.width*k,h=B.c.height*k;g.globalAlpha=a;g.imageSmoothingEnabled=Math.abs(k-1)>1e-4;g.drawImage(B.c,cv.width/2+(B.x-V.x)*V.s*D-w/2,cv.height/2+(B.z-V.z)*V.s*D-h/2,w,h)};
 const fk=fade?Math.max(0,Math.min(1,(now-fade)/210)):1,al=B=>Math.max(0,Math.min(1,(V.s/B.s-.34)/.3));put(far,1);if(an&&md.ok&&V.s>md.s*.3&&V.s<md.s*9)put(md,al(md));
 if(sb.use&&sb.ok){const q=[[sb,1],[bk,fk]].filter(v=>v[0].ok).sort((a,b)=>a[0].s-b[0].s);q.forEach((v,i)=>put(v[0],v[1]*(i||q.length<2?al(v[0]):1)));if(!an&&bk.ok&&fk>=1)sb.use=0}
 else if(fk<1){put(nx,1);put(bk,fk)}else put(bk,1);
 if(fade){if(fk>=1){fade=0;if(dt||hop||need)req()}else req()}g.globalAlpha=1;
 over(now);mini()}
let raf=0,an=null,vel=null,ges=0;const req=()=>{if(!raf)raf=requestAnimationFrame(tick)};
let stm=0;function settle(){clearTimeout(stm);stm=setTimeout(()=>{LAY=1;if(!(bk.ok&&bk.x===V.x&&bk.z===V.z&&bk.s===V.s))dirty();else req()},60)}
function size(){W=innerWidth;H=spH();cv.style.height=H+'px';D=Math.min(devicePixelRatio||1,W*H>1.2e6?1.5:2);cv.width=Math.round(W*D);cv.height=Math.round(H*D);bk.ok=0;sb.use=0;far.ok=0;job=null;fade=0;dirty()}
/* ---- 보이는 곳(아래 판·옆 판에 안 가린 자리)에 맞춰 옮기기 ---- */
const shB=()=>H-innerHeight+visH();/* 아래 판이 지도판을 가린 높이 */
const pad=()=>MOB2()?spO()?{l:26,r:26,t:sat()+72,b:shB()+64}:{l:14,r:66,t:TH+10,b:shB()+20+(TIP&&!$('#tip').hidden?$('#tip').offsetHeight:0)}:{l:424,r:70,t:TH+10,b:30};
const MOB2=()=>innerWidth<820;
/* 부드러운 확대·이동 (van Wijk): 먼 곳은 살짝 물러났다가 다가가요 */
function path2(x0,z0,s0,x1,z1,s1){const r=1.25,r2=r*r,w0=W/s0,w1=W/s1,dx=x1-x0,dz=z1-z0,d2=dx*dx+dz*dz;if(d2<(w0*.002)**2){const S=Math.log(w1/w0)/r;return{S:Math.abs(S),f:t=>[x0+t*dx,z0+t*dz,W/(w0*Math.exp(r*t*S))]}}
 const d1=Math.sqrt(d2),b0=(w1*w1-w0*w0+r2*r2*d2)/(2*w0*r2*d1),b1=(w1*w1-w0*w0-r2*r2*d2)/(2*w1*r2*d1),r0=Math.log(Math.sqrt(b0*b0+1)-b0),r1=Math.log(Math.sqrt(b1*b1+1)-b1),S=(r1-r0)/r;
 return{S,f:t=>{const s=t*S,c=Math.cosh(r0),u=w0/(r2*d1)*(c*Math.tanh(r*s+r0)-Math.sinh(r0));return[x0+u*dx,z0+u*dz,W*Math.cosh(r*s+r0)/(w0*c)]}}}
function boxV(b,o={}){const p=pad(),w=Math.max(60,W-p.l-p.r),h=Math.max(60,H-p.t-p.b);let s=Math.min(w/Math.max(1,b[2]-b[0]),h/Math.max(1,b[3]-b[1]))*(o.k||.9);s=Math.max(SMIN,Math.min(o.max||3.2,s));if(o.min)s=Math.max(o.min,s);
 /* 지금 배율로도 다 들어오면 배율은 그대로 두고 옆으로만 옮겨요: 커졌다 작아졌다 하지 않게 */
 if(o.ks){const q=an&&an.s1||hop&&hop.s||V.s;if(q<=s*1.03&&q>=s*o.ks)s=q}
 const cx=(b[0]+b[2])/2,cz=(b[1]+b[3])/2;return[cx-((p.l+w/2)-W/2)/s,cz-((p.t+h/2)-H/2)/s,s]}
const mdV=(x,z,s0,s1)=>({x,z,s:Math.exp(Math.log(s0)*.42+Math.log(s1)*.58),w:Math.ceil(W*1.25),h:Math.ceil(H*1.6)});
/* 다음에 다가갈 화면을 멈춰 있는 동안 미리 그려 둬요 */
function prep([x,z,s]){PQ=[];if(RM)return;tilesOK(x,z,s);const v={x,z,s,w:Math.ceil(W*MG),h:Math.ceil(H*MG)};pre.ok=0;if(s/V.s>9){md.ok=0;PQ.push({v:mdV(x,z,V.s,s),B:md,l:1})}PQ.push({v,B:pre})}
function go([x1,z1,s],o={}){if(!isFinite(x1+z1+s))return;/* 잘못된 자리로는 안 움직여요: 지도가 사라지지 않게 */if(!isFinite(V.x+V.z+V.s)){V.x=x1;V.z=z1;V.s=s;an=null;bk.ok=0}vel=null;const px=Math.hypot(x1-V.x,z1-V.z)*Math.min(V.s,s),zr=Math.abs(Math.log(s/V.s));if(px<3&&zr<.015){if(an||hop){an=null;hop=null;V.x=x1;V.z=z1;V.s=s;dirty()}return}
 if(o.now||!bk.ok||matchMedia('(prefers-reduced-motion:reduce)').matches){V.x=x1;V.z=z1;V.s=s;an=null;hop=null;dirty();return}
 if(o.hop&&Math.hypot(x1-V.x,z1-V.z)>9000){an=null;hop={x:x1,z:z1,s};if(job&&job.B===nx)job=null;req();return}
 hop=null;tilesOK(x1,z1,s);if(bk.ok&&(!sb.use||V.s/bk.s>.5&&V.s/bk.s<2.2)){[sb,bk]=[bk,sb];sb.use=1;bk.ok=0;bk.use=0;fade=0;if(job&&job.B===nx)job=null}if(pre.ok&&Math.abs(pre.x-x1)<.01&&Math.abs(pre.z-z1)<.01&&Math.abs(pre.s/s-1)<1e-6){[bk,pre]=[pre,bk];pre.ok=0;bk.use=0}PQ=[];const P=path2(V.x,V.z,V.s,x1,z1,s);an={t:performance.now(),d:o.d||Math.max(460,Math.min(1250,P.S*600)),f:P.f,cb:o.cb,x1,z1,s1:s};
 /* 많이 다가갈 때는 가운데 배율 그림을 하나 더 그려 흐릿하지 않게 */
 {const r=s/V.s,I=r>1,x=I?x1:V.x,z=I?z1:V.z;if((r>7||r<1/7)&&!(md.ok&&Math.abs(md.x-x)*md.s<30&&Math.abs(md.z-z)*md.s<30&&md.s>Math.min(s,V.s)*2.5&&md.s<Math.max(s,V.s)*.4)){md.ok=0;an.md=I?mdV(x,z,V.s,s):mdV(x,z,s,V.s);an.wm=1;an.wait=performance.now();if(job&&job.B!==fx)job=null;tilesOK(x,z,an.md.s)}}
 /* 지나갈 곳을 먼저 옅게 그려 두어 빈 화면이 안 보이게 */
 let b=[1e9,1e9,-1e9,-1e9];for(let i=0;i<=8;i++){const[x,z,q]=P.f(i/8),w=W/2/q,h=H/2/q;b=[Math.min(b[0],x-w),Math.min(b[1],z-h),Math.max(b[2],x+w),Math.max(b[3],z+h)]}
 const c=far.ok&&far.x-far.w/2/far.s<=b[0]&&far.x+far.w/2/far.s>=b[2]&&far.z-far.h/2/far.s<=b[1]&&far.z+far.h/2/far.s>=b[3];
 if(!c&&!fade){const w=Math.ceil(W*1.1),h=Math.ceil(H*1.1),q=Math.min(w/(b[2]-b[0]),h/(b[3]-b[1]))*.98,v={x:(b[0]+b[2])/2,z:(b[1]+b[3])/2,s:q,w,h};job={v,it:paint(fx,v.x,v.z,q,w,h,1),B:fx};an.wait=an.wait||performance.now()}req()}
const fly=(b,o={})=>go(boxV(b,o),o);
const atV=(x,z,r=90,o)=>{if(have&&have.size&&!have.has(Math.floor(x/1000)+'_'+Math.floor(z/1000))){r=Math.max(r,620);o={...o,max:.42}}return boxV([x-r,z-r,x+r,z+r],o)},at=(x,z,r,o)=>go(atV(x,z,r,o),o);
const sx=x=>W/2+(x-V.x)*V.s,sy=z=>H/2+(z-V.z)*V.s;
function zoom(k,px=W/2,py=H/2){const s=Math.max(SMIN,Math.min(SMAX,V.s*k)),wx=V.x+(px-W/2)/V.s,wz=V.z+(py-H/2)/V.s;V.s=s;V.x=wx-(px-W/2)/s;V.z=wz-(py-H/2)/s;settle();req()}
function zoomA(k,px,py,d=300){const p=pad();if(px==null){px=p.l+(W-p.l-p.r)/2;py=p.t+(H-p.t-p.b)/2}const s0=V.s,s1=Math.max(SMIN,Math.min(SMAX,(an&&an.zs||V.s)*k)),wx=V.x+(px-W/2)/V.s,wz=V.z+(py-H/2)/V.s;vel=null;an={t:performance.now(),d,zs:s1,f:e=>{const s=Math.exp(Math.log(s0)+(Math.log(s1)-Math.log(s0))*e);return[wx-(px-W/2)/s,wz-(py-H/2)/s,s]}};req()}
/* ---- 손가락 ---- */
{const el=$('#map'),P=new Map;let mv=0,t0=0,lt=null,pd=0,hist=[];
 el.addEventListener('pointerdown',e=>{el.setPointerCapture(e.pointerId);P.set(e.pointerId,[e.clientX,e.clientY]);vel=null;an=null;hop=null;if(P.size===1){mv=0;t0=performance.now();hist=[]}pd=0;ges=1});
 el.addEventListener('pointermove',e=>{const p=P.get(e.pointerId);if(!p)return;const x=e.clientX,y=e.clientY;
  if(P.size===1){const dx=x-p[0],dy=y-p[1];mv+=Math.hypot(dx,dy);p[0]=x;p[1]=y;if(mv<6)return;V.x-=dx/V.s;V.z-=dy/V.s;hist.push([performance.now(),dx,dy]);if(hist.length>6)hist.shift();hand();req()}
  else if(P.size===2){const o=[...P.entries()].find(([k])=>k!==e.pointerId)[1];const d0=Math.hypot(p[0]-o[0],p[1]-o[1]),m0=[(p[0]+o[0])/2,(p[1]+o[1])/2];p[0]=x;p[1]=y;const d1=Math.hypot(x-o[0],y-o[1]),m1=[(x+o[0])/2,(y+o[1])/2];mv=99;V.x-=(m1[0]-m0[0])/V.s;V.z-=(m1[1]-m0[1])/V.s;if(d0>10&&d1>10){const k=d1/d0,s=Math.max(SMIN,Math.min(SMAX,V.s*k)),wx=V.x+(m1[0]-W/2)/V.s,wz=V.z+(m1[1]-H/2)/V.s;V.s=s;V.x=wx-(m1[0]-W/2)/s;V.z=wz-(m1[1]-H/2)/s}hand();req()}});
 const up=e=>{if(!P.has(e.pointerId))return;P.delete(e.pointerId);if(P.size)return;ges=0;const now=performance.now();
  if(mv<8&&now-t0<450&&e.type==='pointerup'){if(lt&&now-lt[0]<300&&Math.hypot(e.clientX-lt[1],e.clientY-lt[2])<30){lt=null;zoomA(2,e.clientX,e.clientY,320);hand();return}lt=[now,e.clientX,e.clientY];tap(e.clientX,e.clientY)}
  else if(mv<90&&0){}else{const h=hist.filter(q=>now-q[0]<90);if(h.length>1){vel={x:h.reduce((a,b)=>a+b[1],0)/h.length,z:h.reduce((a,b)=>a+b[2],0)/h.length};if(Math.hypot(vel.x,vel.z)<2)vel=null}settle()}req()};
 el.addEventListener('pointerup',up);el.addEventListener('pointercancel',up);
 el.addEventListener('wheel',e=>{e.preventDefault();an=null;zoom(Math.exp(-e.deltaY*(e.ctrlKey?.012:.0018)),e.clientX,e.clientY);hand()},{passive:false});
 for(const n of['gesturestart','gesturechange'])document.addEventListener(n,e=>e.preventDefault());}
/* ---- 글자와 표시 ---- */
const SP=new Map,FF='-apple-system,"Apple SD Gothic Neo","Noto Sans KR","Malgun Gothic",sans-serif';
function spr(t,sz,col,wt,halo='#fff',hw=3){const k=t+'|'+sz+col+wt+halo;let s=SP.get(k);if(s)return s;const c=document.createElement('canvas'),x=c.getContext('2d'),f=`${wt} ${sz*D}px ${FF}`;x.font=f;const w=Math.ceil(x.measureText(t).width)+8*D,h=Math.ceil(sz*1.45*D)+2*D;c.width=w;c.height=h;x.font=f;x.textBaseline='middle';x.lineJoin='round';if(halo){x.strokeStyle=halo;x.lineWidth=hw*D;x.strokeText(t,4*D,h/2)}x.fillStyle=col;x.fillText(t,4*D,h/2);s={c,w:w/D,h:h/D,k:t+col[2]};if(SP.size>1600)SP.clear();SP.set(k,s);return s}
const KC={f:'#c4501b',s:'#7a3fb0',t:'#1f7a4d',h:'#23669a',b:'#7a6a1e',m:'#c2263b',e:'#b3247a',w:'#96553a',g:'#3d7f36',T:'#0a7a86',L:'#5b6673',X:'#e08a00',V:'#5b6673',B:'#5b6673',C:'#c94f12',p:'#23456b',i:'#1d5fd1',c:'#7a3fb0'};
const KT={T:'화',L:'짐',V:'E',C:'택',i:'i',p:'경',m:'+',b:'₩'};
const AREA=[['신사이바시',150,-330],['아메리카무라',-170,-290],['호리에',-560,-60],['도톤보리',330,185],['난바',60,620],['구로몬시장',640,520],['덴덴타운',470,1100],['신세카이',560,1950],['우메다',-260,-3560],['덴노지',1330,2560],['오사카성 공원',2700,-1850],['유니버설 스튜디오',-6080,430],['기온',25230,-36880],['청수사 가는 길',25760,-36300],['기요미즈데라',26070,-36020],['교토역',23720,-34930],['히가시야마',25900,-36700],['간사이공항',-23600,26150],['고베공항',-25300,3300]];
let LB=[],GH=[],LK=new Map,lz=1,lat=0,CUR=[];/* CUR: 일정·추천 표시(항상) */
function lay(){/* 겹치지 않게 이름표 놓기 */
 const s=V.s,out=[],cell=new Set,cs=9;const hit=(x,y,w,h,put)=>{const a=Math.floor(x/cs),b=Math.floor((x+w)/cs),c=Math.floor(y/cs),d=Math.floor((y+h)/cs);for(let i=a;i<=b;i++)for(let j=c;j<=d;j++)if(cell.has(i*4096+j))return true;if(put)for(let i=a;i<=b;i++)for(let j=c;j<=d;j++)cell.add(i*4096+j);return false};
 const force=(x,y,w,h)=>{for(let i=Math.floor(x/cs);i<=Math.floor((x+w)/cs);i++)for(let j=Math.floor(y/cs);j<=Math.floor((y+h)/cs);j++)cell.add(i*4096+j)};
 const X=(x)=>(x-V.x)*s+W*.75,Y=z=>(z-V.z)*s+H*.75,IN=(x,y)=>x>-40&&y>-20&&x<W*1.5&&y<H*1.5;
 const txt=(x,z,t,sz,col,wt,o={})=>{const X0=X(x),Y0=Y(z);if(!IN(X0,Y0))return false;const S0=spr(t,sz,col,wt,o.halo===undefined?'#ffffffee':o.halo);const ox=o.dot?9:-S0.w/2,oy=o.dot?-S0.h/2:-S0.h/2+(o.dy||0);if(o.rot==null){if(hit(X0+ox,Y0+oy+3,S0.w,S0.h-6,1)){if(!o.dot||hit(X0-6,Y0-6,12,12,1))return false;out.push({x,z,d:o.dot,ref:o.ref});return true}}else{const w=S0.w*.5;const r=o.rot*Math.PI/180,cx=Math.abs(Math.cos(r))*w,cy=Math.abs(Math.sin(r))*w;for(let k=-1;k<=1;k+=.34)if(hit(X0+Math.cos(r)*w*k-4,Y0+Math.sin(r)*w*k-4,8,8))return false;for(let k=-1;k<=1;k+=.2)hit(X0+Math.cos(r)*w*k-5,Y0+Math.sin(r)*w*k-5,10,10,1)}
  if(o.dot)hit(X0-7,Y0-7,14,14,1);out.push({x,z,s:S0,ox,oy,rot:o.rot,d:o.dot,ref:o.ref,k:o.k});return true};
 gmLay();const GM=gmOn(),CS=GM?gmC(performance.now()+999).map(c=>({...c,x:c.x+W*.25,y:c.y+H*.25})):clus();if(!GM)for(const c of CS){c.x+=W*.25;c.y+=H*.25}for(const c of CS)if(IN(c.x,c.y)){if(c.t)force(c.x-c.w/2-3,c.y-17,c.w+6,34);else if(c.dot||c.pl)force(c.x-6,c.y-6,12,12);else force(c.x-14,c.y-14,28,28);if(c.C)force(c.x0+W*.25+c.C.x-2,c.y0+H*.25+c.C.y-1,c.C.S.w+4,c.C.S.h+2)}
 /* 길 줄 위에는 글자를 안 얹어요 */
 if(GM)for(const q of gmR().S)if(q.w>1)force(q.x+W*.25-q.h,q.y+H*.25-q.h,q.h*2,q.h*2);
 const OB=['#mini.on','#cl','#fab','#hd .phr>*','#cap>*'].flatMap(q=>[...document.querySelectorAll(q)]).filter(e=>!e.hidden&&e.offsetWidth).map(e=>e.getBoundingClientRect());if(MOB2())OB.push({left:0,right:W,top:H-shB(),bottom:H});
 /* 고른 곳 이름은 번호 · 단추 · 작은 지도와 가장 덜 겹치는 자리에 */
 const ov=(l,t,r,b,L,T,R,B)=>Math.max(0,Math.min(r,R)-Math.max(l,L))*Math.max(0,Math.min(b,B)-Math.max(t,T));
 const best=(c,w)=>{let m=1e9,o=null;[[18,-9],[-18-w,-9],[-w/2,19],[-w/2,-37],[14,9],[-14-w,9],[14,-27],[-14-w,-27]].forEach(([a,b],i)=>{const l=c.x+a,t=c.y+b,r=l+w,q=t+18;let k=i*5;for(const d of CS)if(d!==c)k+=ov(l,t,r,q,d.x-(d.t?d.w/2+2:15),d.y-15,d.x+(d.t?d.w/2+2:15),d.y+15);for(const e of OB)k+=ov(l-W*.25,t-H*.25,r-W*.25,q-H*.25,e.left-2,e.top-2,e.right+2,e.bottom+2);k+=18*Math.max(0,W*.25+4-l,r-W*1.25+4);if(k<m){m=k;o=[a,b]}});return o};
 const cells=(x,y,w,h)=>{const S=new Set;for(let i=Math.floor(x/cs);i<=Math.floor((x+w)/cs);i++)for(let j=Math.floor(y/cs);j<=Math.floor((y+h)/cs);j++)S.add(i*4096+j);return S};
 if(!GM)for(const c of CS){if(c.t||c.dot&&!c.tr&&c.L[0].dm)continue;const p=c.L[0],x=c.x,y=c.y;if(!IN(x,y)||!p.t||s<(p.min||.05))continue;const S0=spr(p.t,p.on?15:p.dm||p.tr?12.5:13.5,p.on?'#d6202f':p.dm?'#66717d':p.sub===1?'#8f1a60':p.sub===2?'#5f2f8c':'#1b2530',700),w=S0.w,ig=cells(x-14,y-14,28,28);
  /* 번호 옆 → 왼쪽 → 아래 → 위 순서로 빈자리에 이름 */
  const at=p.on?best(c,w):[[15,-9],[-15-w,-9],[-w/2,14],[-w/2,-32]].find(([a,b])=>{const L=x+a,R=L+w;if(x>W*.25&&x<W*1.25&&OB.some(r=>L-W*.25<r.right+2&&R-W*.25>r.left-2&&y+b-H*.25<r.bottom&&y+b+18-H*.25>r.top))return false;if(x>W*.25&&x<W*1.25&&(L<W*.25+2||R>W*1.25-(MOB2()&&!spO()?64:4)&&y<H*.25+340))return false;for(const k of cells(L,y+b,w,18))if(cell.has(k)&&!ig.has(k))return false;return true});
  if(at){force(x+at[0],y+at[1],w,18);out.push({x:p.x,z:p.z,s:S0,ox:at[0]+(c.sp?c.x-W*.25-c.sp[0]:0),oy:at[1]+9-S0.h/2+(c.sp?c.y-H*.25-c.sp[1]:0)})}}
 if(BASE){for(const p of G&&G.rv||[])if(s>=p[3]&&s<=p[4])txt(p[1],p[2],p[0],s>.5?14:12.5,'#1f6f9f',700);
  if(ATP)atTx(txt,s);if(s<.09)for(const p of ATP?atPl():BASE.pl)if(p[3]===0||p[3]===1&&s>.03)txt(p[1],p[2],p[0],p[3]?12.5:15,p[3]?'#6a7480':'#3b4652',700);
  if(s>.14)for(const p of BASE.tn||[])txt(p[1],p[2],p[0],13,'#5b4a30',700,{ref:{n:p[0],ja:p[3],c:'t',x:p[1],z:p[2]}});
  if(s>.035)for(const p of BASE.st){if(!p[3]&&s<.16)continue;if(GM&&s>.26){const X0=X(p[1]),Y0=Y(p[2]);if(!IN(X0,Y0))continue;const S0=gmSt(p[0]+'역');for(const[a,b]of[[0,0],[0,-20],[0,20],[S0.w/2+10,0],[-S0.w/2-10,0],[0,-34],[0,34]]){const l=X0+a-S0.w/2,t=Y0+b-S0.h/2;if(hit(l,t+2,S0.w,S0.h-4,1))continue;out.push({x:p[1],z:p[2],s:S0,ox:l-X0,oy:t-Y0,ref:{n:p[0]+'역',ja:p[4]+'駅',c:'S',x:p[1],z:p[2]}});break}continue}txt(p[1],p[2],p[0]+(s>.3?'역':''),p[3]?13.5:12,'#23456b',700,{dy:p[3]&&s>.12?0:0,ref:{n:p[0]+'역',ja:p[4]+'駅',c:'S',x:p[1],z:p[2]}})}
  if(s>.1&&s<1.1&&!ZAR.length)for(const a of AREA)txt(a[1],a[2],a[0],s>.3?16:14,'#6d5a3c',800,{halo:'#fffaf0ee'})}
 if(s>=.34){const ts=[...TL.values()].filter(t=>t.st&&X(t.ox+1000)>-60&&X(t.ox)<W*1.5+60&&Y(t.oz+1000)>-60&&Y(t.oz)<H*1.5+60);
  const RN=[];for(const t of ts){for(const a of t.x){const c=a[4];if(GM){const X0=X(t.ox+a[0]),Y0=Y(t.oz+a[1]);if(RN.some(q=>q[0]===a[2]&&Math.hypot(q[1]-X0,q[2]-Y0)<240))continue;const n0=out.length;if(c===1&&s>.4||c===2&&s>.8||c===4&&s>1.3||c===3&&s>2.4)txt(t.ox+a[0],t.oz+a[1],a[2],c===1?12:11.5,'#8a8377',600,{rot:a[3]});if(out.length>n0)RN.push([a[2],X0,Y0]);continue}if(c===1&&s>.4||c===2&&s>.8||c===4&&s>.7||c===3&&s>1.5)txt(t.ox+a[0],t.oz+a[1],a[2],c===1?12.5:11.5,c===4?'#a4552c':'#7d7466',600,{rot:a[3]})}}
  const L=[];for(const t of ts){
   const x0=(V.x-W*.7/s)-t.ox,x1=(V.x+W*.7/s)-t.ox,z0=(V.z-H*.7/s)-t.oz,z1=(V.z+H*.7/s)-t.oz;
   for(const a of t.n)if(a[0]>x0&&a[0]<x1&&a[1]>z0&&a[1]<z1&&a[4]*s>(GM?a[5]?70:110:a[5]?34:52))L.push([a[4]*s>90?1:3,t.ox+a[0],t.oz+a[1],a[2],a[5]===2?'w':a[5]===3?'h':'n',a[3],a,1]);
   for(const a of t.p){if(a[0]<x0||a[0]>x1||a[1]<z0||a[1]>z1)continue;const c=a[2];const conv=a[5]==='convenience';let pr=9,mn=3;
    if(c==='t'){pr=2;mn=.9;if(a[5]==='historic'||a[5]==='information'){if(a[3].length>9)continue;pr=8;mn=3}}else if(c==='g'){pr=2.5;mn=.8}else if(c==='w'){pr=3;mn=1.3}else if(c==='T'){pr=2.2;mn=1.5}else if(c==='X'){pr=2.4;mn=1.7}else if(conv){pr=2.8;mn=1.6}else if(c==='C'){pr=2.3;mn=1.2}else if(c==='L'){pr=2.7;mn=1.8}else if(a[5]==='mall'||a[5]==='department_store'){pr=1;mn=.6}else if(c==='h'){pr=5;mn=1.6}else if(c==='V'||c==='B'){pr=6;mn=3}else if(c==='e'){pr=4.5;mn=1.8}else if(c==='b'||c==='p'||c==='i'){pr=4.6;mn=2}else if(c==='m'){pr=6;mn=2.6}else if(c==='s'){pr=5.5;mn=2.1}else if(c==='f'){pr=5.6;mn=2.1}
    if(FT&&FT(a)){pr=.5;mn=.2}else if(GM&&pr>1){/* 번호가 있는 지도에서는 가게 점을 가까이 볼 때만 */if(!'TXLC'.includes(c)&&!conv)mn=Math.max(mn,3.2);else mn=Math.max(mn,2)}if(s>=mn)L.push([pr,t.ox+a[0],t.oz+a[1],a[3],c,a[4],a,0])}}
  L.sort((a,b)=>a[0]-b[0]);let n=0;for(const a of L){const c=a[4];if(a[7]){txt(a[1],a[2],a[3],12.5,c==='w'?'#8a4a33':'#5b5348',700,{ref:{n:a[3],ja:a[5],c:'n',x:a[1],z:a[2],a:a[6]}})&&n++}
    else{const col=KC[c]||'#5b6673';let nm=a[3];if(c==='X')nm=!nm.trim()?'출구':nm.length<5?nm+'번 출구':nm;if(c==='V')nm='';txt(a[1],a[2],nm||' ',12.5,col,600,{dot:c,ref:{n:c==='X'?nm:a[3],ja:a[5],c,x:a[1],z:a[2],k:a[6][5],h:a[6][6],f:a[6][7],f1:a[6][8]}})&&n++}
   if(n>(GM&&s<3.2?spO()?s>2?5:-1:26:MOB?260:480))break}
  if(s>2.2)for(const t of ts)for(const p of t.s){const X0=X(t.ox+p[0]),Y0=Y(t.oz+p[1]);if(IN(X0,Y0)&&(p[2]===0||s>3||FS===p[2]))out.push({x:t.ox+p[0],z:t.oz+p[1],m:p[2]})}
  else if(FS!=null)for(const t of ts)for(const p of t.s)if(p[2]===FS)out.push({x:t.ox+p[0],z:t.oz+p[1],m:p[2]})}
 /* 전에 있던 이름표는 그대로, 새 이름표는 서서히 */
 const now=performance.now(),old=LK,far0=Math.abs(Math.log(V.s/lz))>.6;LK=new Map;for(const l of out){const k=Math.round(l.x*2)+'|'+Math.round(l.z*2)+'|'+(l.d||'')+(l.m??'')+(l.s?l.s.k:'');l.key=k;const o=old.get(k);l.b=o&&!far0?o.b:now;LK.set(k,l)}
 GH=far0?[]:LB.filter(l=>!LK.has(l.key)&&now-l.b>150).map(l=>({...l,e:now}));LB=out;lz=V.s;lat=now;req()}
let FT=null,FS=null,ROUTES=[],GPS=null,DOTS=[];
function pill(x,y,c,r=6){g.beginPath();g.arc(x,y,r,0,7);g.fillStyle='#fff';g.fill();g.beginPath();g.arc(x,y,r-1.5,0,7);g.fillStyle=c;g.fill()}
/* 겹치는 번호는 하나로 묶어요. 누르면 그 자리로 커져요 */
const TW=new Map;
/* 장소 하나를 볼 때는 번호를 합치지 않고 살짝 벌려 놓아요. 원래 자리와는 가는 선으로 이어요 */
function sprd(P){const R=p=>p.on?16:p.dm||p.sub?11.5:13.5,L=P.map(p=>({p,x0:sx(p.x),y0:sy(p.z)}));for(const q of L){q.x=q.x0;q.y=q.y0}
 for(let t=0;t<70;t++){let mv=0;for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],b=L[j],m=R(a.p)+R(b.p);let dx=b.x-a.x,dy=b.y-a.y,d=Math.hypot(dx,dy);if(d>=m)continue;if(d<.6){dx=Math.cos(i*2.4+j);dy=Math.sin(i*2.4+j);d=1}const k=(m-d)/d,w=a.p.on?1:b.p.on?0:.5;a.x-=dx*k*(1-w);a.y-=dy*k*(1-w);b.x+=dx*k*w;b.y+=dy*k*w;mv=1}if(!mv)break;for(const q of L){q.x+=(q.x0-q.x)*.03;q.y+=(q.y0-q.y)*.03}}
 return L.map(q=>({x:q.x,y:q.y,L:[q.p],q:q.p.sub||0,on:q.p.on?1:0,dm:q.p.dm,sp:Math.hypot(q.x-q.x0,q.y-q.y0)>5?[q.x0,q.y0]:null}))}
function clus(){if(gmOn()){if(GL.cal)return GL.N;if(GL.cur!==CUR||GL.n!==CUR.length)gmLay();return gmC(performance.now())}if(foO()&&(FO.grp||FO.s||tab==='day'&&pgP||INS)){const N=[],o=[];for(const p of CUR){if(p.sub||p.mn&&V.s<p.mn)continue;if(p.dm&&!p.t||p.tr||p.n==='·')o.push({x:sx(p.x),y:sy(p.z),L:[p],q:0,dot:1,dm:p.dm,tr:p.tr});else N.push(p)}if(N.length<14){const S=sprd(N);return[...o.filter(c=>!S.some(k=>Math.hypot(k.x-c.x,k.y-c.y)<(c.tr?20:14))),...S]}}
 const o=[],P0=CUR.filter(p=>p.on||!p.mn||V.s>=p.mn).sort((a,b)=>(b.on?1:0)-(a.on?1:0)||(a.dm||0)-(b.dm||0)||(a.sub||0)-(b.sub||0));
 for(const p of P0){const x=sx(p.x),y=sy(p.z),q=p.sub||0;if(p.on){o.push({x,y,on:1,L:[p],q});continue}
  const N=o.filter(c=>Math.hypot(c.x-x,c.y-y)<(q||p.dm||p.tr?22:27));if(p.dm||p.tr){if(N.some(c=>!c.dm||p.tr))continue;const c=N[0];if(c)c.L.push(p);else o.push({x,y,L:[p],q,dm:p.dm,tr:p.tr});continue}
  const c=N.find(c=>!c.on&&c.q===q);if(c){c.L.push(p);continue}
  /* 먹을 것 · 가게 핀이 일정 번호와 겹치면 옆으로 비켜 놓아요 */
  if(q&&N.length){let b=null;for(const r of[26,34]){for(let k=0;k<8&&!b;k++){const a=.5+k*Math.PI/4,X=x+Math.cos(a)*r,Y=y+Math.sin(a)*r;if(o.every(c=>Math.hypot(c.x-X,c.y-Y)>=23))b=[X,Y]}if(b)break}if(b){o.push({x:b[0],y:b[1],L:[p],q,mv:1});continue}}
  o.push({x,y,L:[p],q})}
 for(const c of o)if(c.L.length>1){const n0=c.L.map(p=>p.n);if(!c.mv){c.x=c.L.reduce((q,p)=>q+sx(p.x),0)/n0.length;c.y=c.L.reduce((q,p)=>q+sy(p.z),0)/n0.length}
  const rg=(ns,f)=>{const R=[];for(const n of ns){const l=R[R.length-1];if(l&&n-l[1]<=1)l[1]=n;else R.push([n,n])}return R.map(r=>r[0]===r[1]?f(r[0]):f(r[0])+(r[1]-r[0]===1?'·':'~')+f(r[1])).join(' · ')};
  if(n0.every(n=>typeof n==='number')){const ns=[...new Set(n0)].sort((a,b)=>a-b);c.t=rg(ns,n=>''+n);if(c.t.length>12)c.t=ns[0]+' 외 '+(ns.length-1)+'곳'}
  else if(n0.every(n=>/^[A-Za-z]$/.test(n))){const ns=[...new Set(n0.map(n=>n.charCodeAt(0)))].sort((a,b)=>a-b);c.t=rg(ns,n=>String.fromCharCode(n));if(c.t.length>9)c.t='먹을 것 '+ns.length}
  else if(n0.every(n=>/^1\//.test(n)))c.t=[...new Set(n0)].join(' · ');else c.t=(c.q===2?'가게 '+n0.length:n0.length+'곳');
  let w=TW.get(c.t);if(!w){g.font=`800 13px ${FF}`;TW.set(c.t,w=Math.max(30,g.measureText(c.t).width+18))}c.w=w}return prt(o)}
/* 묶은 뒤에도 서로 겹치면 살짝 비켜 놓고, 원래 자리와 가는 선으로 이어요 */
function prt(o){const L=o.filter(c=>!c.q||c.t);if(L.length<2||L.length>60)return o;for(const c of L){c.a=c.x;c.b=c.y;c.hw=c.t?c.w/2+3:c.on?18:15;c.hh=c.t?16:c.hw}
 for(let t=0;t<40;t++){let mv=0;for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],b=L[j],ox=a.hw+b.hw-Math.abs(a.x-b.x),oy=a.hh+b.hh-Math.abs(a.y-b.y);if(ox<=.5||oy<=.5)continue;if(!a.t&&!b.t&&Math.hypot(a.x-b.x,a.y-b.y)>=a.hw+b.hw-2)continue;mv=1;const w=a.on?1:b.on?0:.5;if(ox<oy){const s=(a.x<b.x?-1:1)*ox*.55;a.x+=s*(1-w)*2*.5;b.x-=s*w*2*.5}else{const s=(a.y<b.y?-1:1)*oy*.55;a.y+=s*(1-w)*2*.5;b.y-=s*w*2*.5}}if(!mv)break}
 for(const c of L){const d=Math.hypot(c.x-c.a,c.y-c.b);if(d>42){c.x=c.a+(c.x-c.a)*42/d;c.y=c.b+(c.y-c.b)*42/d}c.sp=d>7?[c.a,c.b]:null}return o}
/* 멀리서 볼수록 모서리를 더 크게 둥글려요. 실제 길에서는 몇 미터 안쪽이에요 */
const PC=new WeakMap;
function rdp(p,e){const n=p.length;if(n<3)return p;const K=new Uint8Array(n),S=[[0,n-1]];K[0]=K[n-1]=1;while(S.length){const[a,b]=S.pop(),A=p[a],B=p[b],dx=B[0]-A[0],dz=B[1]-A[1],L=Math.hypot(dx,dz);let m=e,k=-1;for(let i=a+1;i<b;i++){const q=p[i],d=L<.01?Math.hypot(q[0]-A[0],q[1]-A[1]):Math.abs((q[0]-A[0])*dz-(q[1]-A[1])*dx)/L;if(d>m){m=d;k=i}}if(k>0){K[k]=1;S.push([a,k],[k,b])}}return p.filter((_,i)=>K[i])}
function fil(p,r){const n=p.length;if(n<3)return p;const o=[p[0]];for(let i=1;i<n-1;i++){const a=p[i-1],b=p[i],c=p[i+1],ux=a[0]-b[0],uz=a[1]-b[1],vx=c[0]-b[0],vz=c[1]-b[1],U=Math.hypot(ux,uz),T=Math.hypot(vx,vz);if(U<.4||T<.4)continue;const q=(ux*vx+uz*vz)/U/T,d=q>.86?Math.min(3,U*.3,T*.3):Math.min(r,U*.49,T*.49),ax=b[0]+ux/U*d,az=b[1]+uz/U*d,cx=b[0]+vx/T*d,cz=b[1]+vz/T*d,m=q<-.99?1:Math.max(3,Math.min(12,Math.round(d/2)));for(let k=0;k<=m;k++){const t=k/m,w=1-t;o.push([w*w*ax+2*w*t*b[0]+t*t*cx,w*w*az+2*w*t*b[1]+t*t*cz])}}o.push(p[n-1]);return o}
const LV=()=>V.s<.28?0:V.s<.8?1:V.s<1.9?2:3;
function lod(p,k=LV()){let q=PC.get(p);if(!q)PC.set(p,q=[]);if(!q[k]){const v=k===3?p:fil(rdp(p,[8,4,2][k]),[42,24,15][k]),P=new Path2D;v.forEach((c,i)=>i?P.lineTo(c[0],c[1]):P.moveTo(c[0],c[1]));q[k]={v,P}}return q[k]}
const pth=p=>lod(p).P;
/* 길 색: 종류마다 [고름, 다음, 지나옴, 보통] */
const RC={w:['#1d5fd1','#86aeef','#c0cde0','#3f7ae0'],b:['#e06a1c','#f2b184','#e6d3c5','#ea8f4e'],t:['#23456b','#8da0b6','#c8d0d8','#4d6987'],l:['#75489a','#b59acb','#d5cbdd','#8c66ab']};
let HL=[],MN=null,flow=0,pulse=null,WK=null;
const wOf=r=>r.on?Math.max(6,Math.min(9.5,5+1.3*V.s)):r.th?Math.max(3,Math.min(4.6,2.7+.6*V.s)):Math.max(4,Math.min(6.6,3.4+.9*V.s));
function over(now){g.setTransform(D,0,0,D,0,0);const s=V.s;let more=0;const W2=()=>g.setTransform(D*s,0,0,D*s,D*sx(0),D*sy(0));
 /* 들어갈 건물 */
 const GM=gmOn();if(ZAR.length){W2();znAr()}if(GM){if(GL.cur!==CUR||GL.n!==CUR.length)gmLay();W2();gmBd()}else if(HL.length&&s>.22){W2();g.lineJoin='round';for(const h of HL){if(h.b[2]<V.x-W/2/s||h.b[0]>V.x+W/2/s||h.b[3]<V.z-H/2/s||h.b[1]>V.z+H/2/s)continue;g.globalAlpha=h.on?.42:.2;g.fillStyle=h.c;g.fill(h.P);g.globalAlpha=h.on?1:.75;g.strokeStyle=h.c;g.lineWidth=(h.on?2.8:1.6)/s;g.stroke(h.P)}g.globalAlpha=1}
 /* 길: 흰 테두리 위에 매끈한 띠 */
 W2();g.lineCap='round';g.lineJoin='round';
 for(const on of[0,1]){const L=ROUTES.filter(r=>!!r.on===!!on);if(on)for(const r of L){g.strokeStyle='#1b253018';g.lineWidth=(wOf(r)+10)/s;g.stroke(pth(r.p))}
  for(const r of L){if(r.dot)continue;g.strokeStyle='#fff';g.lineWidth=(wOf(r)+(on?5:3.6))/s;g.stroke(pth(r.p))}for(const r of L){g.strokeStyle=r.col||RC[r.k||'w'][r.on?0:r.st===1?1:r.st===2?2:3];g.lineWidth=wOf(r)*(r.dot?.62:1)/s;if(r.dot)g.setLineDash([.1/s,9/s]);g.stroke(pth(r.p));if(r.dot)g.setLineDash([])}}
 g.setTransform(D,0,0,D,0,0);
 /* 가는 방향 */
 for(const r of ROUTES){if(!r.on&&!r.arr||r.dot)continue;const mv=r.on&&now<flow;if(mv)more=1;const st=(r.on?44:80)/s,w=wOf(r),q=w*.3,off=mv?(now/1000*34/s)%st:st*.5;let d=off;const lp=lod(r.p).v;g.strokeStyle='#fff';g.lineWidth=Math.max(1.6,w*.2);for(let i=1;i<lp.length;i++){const a=lp[i-1],b=lp[i],L=Math.hypot(b[0]-a[0],b[1]-a[1]);while(d<L){const x=sx(a[0]+(b[0]-a[0])*d/L),y=sy(a[1]+(b[1]-a[1])*d/L);if(x>-9&&y>-9&&x<W+9&&y<H+9){const t=Math.atan2(b[1]-a[1],b[0]-a[0]);g.save();g.translate(x,y);g.rotate(t);g.beginPath();g.moveTo(-q*.7,-q);g.lineTo(q*.6,0);g.lineTo(-q*.7,q);g.stroke();g.restore()}d+=st}d-=L}
  if(r.on){const p=r.p[0],x=sx(p[0]),y=sy(p[1]);g.beginPath();g.arc(x,y,w*.62+2,0,7);g.fillStyle='#fff';g.fill();g.beginPath();g.arc(x,y,w*.62-1,0,7);g.fillStyle=RC[r.k||'w'][0];g.fill()}}
 /* 이름표 */
 const la=Math.max(0,Math.min(1,1-(Math.abs(Math.log(s/lz))-.42)/.3));
 const lab=(l,al)=>{const x=sx(l.x),y=sy(l.z);if(x<-160||y<-30||x>W+160||y>H+30)return;g.globalAlpha=al;
  if(l.m!=null){if(l.m===0){g.fillStyle='#39424d';g.beginPath();g.roundRect(x-3,y-7,6,14,2);g.fill();g.fillStyle='#e5484d';g.fillRect(x-1.5,y-5.5,3,3);g.fillStyle='#30a46c';g.fillRect(x-1.5,y+2,3,3)}else{pill(x,y,l.m===1?'#8d6e4a':'#4a5562',FS===l.m?9:5);if(FS===l.m||s>4){g.fillStyle='#fff';g.font=`700 ${FS===l.m?10:6}px ${FF}`;g.textAlign='center';g.textBaseline='middle';g.fillText(l.m===1?'앉':'쓰',x,y+.5)}}return}
  if(l.d){const c=KC[l.d]||'#5b6673',t=KT[l.d];if(t){g.fillStyle='#fff';g.beginPath();g.roundRect(x-8,y-8,16,16,5);g.fill();g.fillStyle=c;g.beginPath();g.roundRect(x-7,y-7,14,14,4);g.fill();g.fillStyle='#fff';g.font=`700 9.5px ${FF}`;g.textAlign='center';g.textBaseline='middle';g.fillText(t,x,y+.5)}else pill(x,y,c,5)}
  if(l.s){if(l.rot!=null){g.save();g.translate(x,y);g.rotate(l.rot*Math.PI/180);g.drawImage(l.s.c,-l.s.w/2,-l.s.h/2,l.s.w,l.s.h);g.restore()}else g.drawImage(l.s.c,x+l.ox,y+l.oy,l.s.w,l.s.h)}};
 if(la>.02){for(const l of GH){const a=Math.min(1,1-(now-l.e)/170);if(a>0){lab(l,a*la);more=1}}for(const l of LB){const a=Math.max(0,Math.min(1,(now-l.b)/200));if(a<1)more=1;lab(l,a*la)}}g.globalAlpha=1;
 /* 꺾는 곳 */
 for(const d of DOTS){const x=sx(d.x),y=sy(d.z);if(x<-24||y<-24||x>W+24||y>H+24||d.on)continue;g.beginPath();g.arc(x,y,5.5,0,7);g.fillStyle='#1d5fd1';g.fill();g.beginPath();g.arc(x,y,3.4,0,7);g.fillStyle='#fff';g.fill()}
 /* 일정 번호. 회색은 앞뒤 다른 장소, 빨강은 지금 보는 자리 */
 const hot=WK&&WK.i!=null?WK.i:-1,CS=clus();if(GM){if(GL.mv)more=1;for(const c of CS)c.sp=!c.t&&Math.hypot(c.x-c.x0,c.y-c.y0)>6?[c.x0,c.y0]:null}for(const c of CS)if(c.sp){g.strokeStyle='#fff';g.lineWidth=4.5;g.beginPath();g.moveTo(c.sp[0],c.sp[1]);g.lineTo(c.x,c.y);g.stroke();g.strokeStyle=c.dm?'#8e98a3':'#1b2530';g.lineWidth=1.6;g.stroke();g.beginPath();g.arc(c.sp[0],c.sp[1],2.8,0,7);g.fillStyle=c.dm?'#8e98a3':'#1b2530';g.fill()}
 /* 번호 없는 점은 이름 칸보다 먼저 그려서 글자를 가리지 않게 해요 */
 const dotD=c=>{const x=c.x,y=c.y;if(x<-40||y<-30||x>W+40||y>H+30)return;const p=c.L[0],k=c.pl?6:p.dm?4.4:5.6;g.beginPath();g.arc(x,y,k+1.7,0,7);g.fillStyle='#fff';g.fill();g.beginPath();g.arc(x,y,k,0,7);g.fillStyle=p.I&&p.I.includes(hot)?'#d6202f':p.dm?'#a3adb7':p.c;g.fill()},isD=c=>c.dot&&!c.tr||c.pl;if(GM)for(const c of CS)if(!c.t&&!c.hid&&isD(c)&&!c.on)dotD(c);
 if(GM&&gmCd(now,CS,0))more=1;
 for(const pass of[0,1,2])for(const c of CS){if((c.on?2:c.dm?0:1)!==pass)continue;const x=c.x,y=c.y;if(x<-40||y<-30||x>W+40||y>H+30)continue;g.textAlign='center';g.textBaseline='middle';
  if(c.t){const h=27,w=c.w;g.beginPath();g.roundRect(x-w/2-2.5,y-h/2-1.5,w+5,h+5,16);g.fillStyle='#0003';g.fill();g.beginPath();g.roundRect(x-w/2-2,y-h/2-2,w+4,h+4,16);g.fillStyle='#fff';g.fill();g.beginPath();g.roundRect(x-w/2,y-h/2,w,h,14);g.fillStyle=c.q?c.L[0].c:c.dm?'#8e98a3':c.L.some(p=>p.i===hot&&hot>=0)?'#d6202f':'#1b2530';g.fill();g.fillStyle='#fff';g.font=`800 13px ${FF}`;g.fillText(c.t,x,y+.5);continue}
  if(c.hid)continue;if(isD(c)){if(!GM||c.on)dotD(c);continue}
  if(c.tr||c.L[0].n==='●'&&c.dm){g.beginPath();g.arc(x,y,7.5,0,7);g.fillStyle='#fff';g.fill();g.beginPath();g.arc(x,y,5.4,0,7);g.fillStyle=c.dm?'#8e98a3':c.L[0].i===hot?'#d6202f':'#23456b';g.fill();continue}
  const p=c.L[0],sc=c.sc||1,ho=!p.on&&p.i!=null&&p.i===hot,gk=p.on&&pulse?out3(Math.max(0,Math.min(1,(now-pulse.t)/260))):1,r=(p.on?12.5+(GM?3.5:4.5)*gk:p.sub||p.dm?10.5:ho?14:GM?12:12.5)*sc;if(p.on&&pulse){const e=Math.max(0,(now-pulse.t)/800);if(e<2.4){more=1;const f=e%1.2;if(f<1){g.beginPath();g.arc(x,y,r+4+f*30,0,7);g.strokeStyle='#d6202f';g.globalAlpha=(1-f)*.55;g.lineWidth=3.5;g.stroke();g.globalAlpha=1}}}g.beginPath();g.arc(x,y+1,r+2.5,0,7);g.fillStyle='#0003';g.fill();g.beginPath();g.arc(x,y,r+2,0,7);g.fillStyle='#fff';g.fill();g.beginPath();g.arc(x,y,r,0,7);g.fillStyle=p.on||ho?'#d6202f':p.dm?'#8e98a3':p.c;g.fill();g.fillStyle='#fff';if(sc<.7)continue;g.font=`800 ${p.on?15:p.sub||p.dm?11.5:/^1\//.test(p.n)?11.5:/^\d-/.test(p.n)?11:12.5}px ${FF}`;g.fillText(p.n,x,y+.5)}
 if(GM&&gmCd(now,CS,1))more=1;
 for(const d of DOTS)if(d.on){const x=sx(d.x),y=sy(d.z);g.beginPath();g.arc(x,y+1.5,19,0,7);g.fillStyle='#0003';g.fill();g.beginPath();g.arc(x,y,18.5,0,7);g.fillStyle='#fff';g.fill();g.beginPath();g.arc(x,y,16,0,7);g.fillStyle='#1d5fd1';g.fill();g.save();g.translate(x,y);g.rotate(d.r||0);g.strokeStyle='#fff';g.lineWidth=3;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(0,8);g.lineTo(0,-7);g.moveTo(-6,-1.5);g.lineTo(0,-8);g.lineTo(6,-1.5);g.stroke();g.restore()}
 if(PIN){const x=sx(PIN.x),y=sy(PIN.z);g.save();g.translate(x,y);g.fillStyle='#d6202f';g.strokeStyle='#fff';g.lineWidth=2.5;g.beginPath();g.moveTo(0,0);g.bezierCurveTo(-4,-9,-12,-13,-12,-22);g.arc(0,-22,12,Math.PI,0);g.bezierCurveTo(12,-13,4,-9,0,0);g.closePath();g.stroke();g.fill();g.fillStyle='#fff';g.beginPath();g.arc(0,-22,4.6,0,7);g.fill();g.restore()}
 if(GPS&&GPS.x!=null){const x=sx(GPS.x),y=sy(GPS.z),R=GPS.a*s;g.beginPath();g.arc(x,y,Math.min(R,400),0,7);g.fillStyle='#1d5fd11f';g.fill();if(GPS.h!=null){g.save();g.translate(x,y);g.rotate(GPS.h*Math.PI/180);g.fillStyle='#1d5fd188';g.beginPath();g.moveTo(-9,-8);g.lineTo(0,-26);g.lineTo(9,-8);g.fill();g.restore()}g.beginPath();g.arc(x,y,10,0,7);g.fillStyle='#fff';g.fill();g.beginPath();g.arc(x,y,7,0,7);g.fillStyle='#1d5fd1';g.fill()}
 egDraw();znEg();
 /* 미리 걷기 점. 멈추면 번호가 보이게 번호 오른쪽 위에 작게 서 있어요 */
 if(WR&&wkStep(now))more=1;if(WK&&WK.rt){const e=ease(Math.max(0,Math.min(1,(now-WK.rt)/240))),x=sx(WK.x)+15*e,y=sy(WK.z)-15*e,r=14.5-5*e;if(e<1)more=1;g.beginPath();g.arc(x,y+1,r+2.5,0,7);g.fillStyle='#0003';g.fill();g.beginPath();g.arc(x,y,r+1.8,0,7);g.fillStyle='#fff';g.fill();g.beginPath();g.arc(x,y,r,0,7);g.fillStyle=LC[WK.k||'walk'][3];g.fill();g.save();g.translate(x,y);g.scale(.84-.28*e,.84-.28*e);g.translate(-12,-12);g.strokeStyle='#fff';g.lineWidth=2.4;g.lineCap='round';g.lineJoin='round';g.stroke(icP(LC[WK.k||'walk'][0]));g.restore()}else if(WK){const x=sx(WK.x),y=sy(WK.z);g.beginPath();g.arc(x,y+2,17,0,7);g.fillStyle='#0003';g.fill();g.beginPath();g.arc(x,y,16.5,0,7);g.fillStyle='#fff';g.fill();g.beginPath();g.arc(x,y,WK.k?14.5:13.5,0,7);g.fillStyle=WK.k?LC[WK.k][3]:'#d6202f';g.fill();g.save();g.translate(x,y);if(WK.k){g.scale(.84,.84);g.translate(-12,-12);g.strokeStyle='#fff';g.lineWidth=2.3;g.lineCap='round';g.lineJoin='round';g.stroke(icP(LC[WK.k][0]))}else{g.rotate(WK.r);g.fillStyle='#fff';g.beginPath();g.moveTo(0,-8.5);g.lineTo(6,6);g.lineTo(0,2.6);g.lineTo(-6,6);g.closePath();g.fill()}g.restore()}
 /* 축척 */
 const m=[5000,2000,1000,500,200,100,50,20,10].find(v=>v*s<90)||10;const bx=W-16-m*s,by=MOB2()?H-shB()-14:H-18;if(!spO()){g.strokeStyle='#ffffffcc';g.lineWidth=5;g.beginPath();g.moveTo(bx,by);g.lineTo(bx+m*s,by);g.stroke();g.strokeStyle='#39424d';g.lineWidth=2;g.beginPath();g.moveTo(bx,by-4);g.lineTo(bx,by);g.lineTo(bx+m*s,by);g.lineTo(bx+m*s,by-4);g.stroke();const S0=spr(m>=1000?m/1000+'km':m+'m',11.5,'#39424d',700);g.drawImage(S0.c,W-14-S0.w,by-S0.h-3,S0.w,S0.h)}if(more)req()}
let PIN=null;
/* ---- 작은 전체 지도: 크게 볼 때 하루 길 가운데 어디인지 보여 줘요 ---- */
let mnv=null;function mini(){const e=$('#mini'),m=MN,sh=!!(m&&mb.ok&&mk0===m.k&&V.s>m.s0*1.6&&m.show());if(e.classList.contains('on')!==sh)e.classList.toggle('on',sh);if(!sh){mnv=null;return}
 const key=[V.x,V.z,V.s,m.k,m.sel].map(v=>typeof v==='number'?v.toFixed(2):v).join();if(key===mnv)return;mnv=key;const c=e.firstElementChild;if(c.width!==Math.round(m.w*D)){c.width=Math.round(m.w*D);c.height=Math.round(m.h*D)}const x=c.getContext('2d');x.setTransform(1,0,0,1,0,0);x.drawImage(mb.c,0,0,c.width,c.height);x.fillStyle='#ffffff66';x.fillRect(0,0,c.width,c.height);
 const X=v=>m.w/2+(v-m.x)*m.s,Y=v=>m.h/2+(v-m.z)*m.s;x.setTransform(D*m.s,0,0,D*m.s,D*X(0),D*Y(0));x.lineCap='round';x.lineJoin='round';for(const r of m.R){x.strokeStyle=RC[r.k][3];x.lineWidth=2.4/m.s;x.stroke(lod(r.p,0).P)}
 x.setTransform(D,0,0,D,0,0);for(const p of m.P){x.beginPath();x.arc(X(p.x),Y(p.z),p.i===m.sel?0:2.6,0,7);x.fillStyle='#1b2530';x.fill()}const q=m.P.find(p=>p.i===m.sel);
 const p=pad(),l=X(V.x+(p.l-14-W/2)/V.s),t=Y(V.z+(p.t-H/2)/V.s),w=Math.max(9,(W-p.l-p.r+66)/V.s*m.s),h=Math.max(9,(H-p.t-p.b)/V.s*m.s);x.beginPath();x.roundRect(l,t,w,h,3);x.fillStyle='#d6202f22';x.fill();x.strokeStyle='#d6202f';x.lineWidth=2;x.stroke();if(q){x.beginPath();x.arc(X(q.x),Y(q.z),4.6,0,7);x.fillStyle='#fff';x.fill();x.beginPath();x.arc(X(q.x),Y(q.z),3.4,0,7);x.fillStyle='#d6202f';x.fill()}}
