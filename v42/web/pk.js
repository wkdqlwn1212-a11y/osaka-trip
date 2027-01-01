/* ---- 엄마 아빠께 보내기: 그림 묶음 (card.py, cards2.py 가 만든 img/pk/*.png. 목록은 G.pk = [{k,n,v:[{f,t,a}]}]) ----
   묶음마다 한 번에 카톡으로 보내거나, 크게 띄워서 그대로 캡처해요. 크게 띄우면 단추는 잠깐 보였다가 없어져요. */
let PKA=null,PKI=0,PKT=0,PKO=null;const PKF=[],PKP=[];
const pkL=()=>PKA||(PKA=G.pk.flatMap((s,j)=>s.v.map((p,i)=>({...p,j,i,m:s.v.length,sn:s.n})))),
 pkU=i=>'img/pk/'+pkL()[i].f,pkJ=j=>pkL().map((p,i)=>p.j===j?i:-1).filter(i=>i>=0),
 /* 보내기 단추를 누른 바로 그때 보낼 수 있게, 화면에 보이는 묶음은 미리 받아 둬요 */
 pkG=i=>PKF[i]?Promise.resolve(PKF[i]):PKP[i]||(PKP[i]=fetch(pkU(i)).then(r=>r.ok?r.blob():Promise.reject(new Error('없음'))).then(b=>PKF[i]=new File([b],`${pkL()[i].sn} ${pkL()[i].i+1}.png`,{type:'image/png'})).finally(()=>{PKP[i]=null}));
async function pkS(L){const no='이 브라우저에서는 바로 못 보내요. 그림을 눌러 크게 띄우고 캡처해요.';try{if(!navigator.share||!navigator.canShare){say(no);return}
  let F=L.map(i=>PKF[i]);if(F.some(f=>!f)){say('그림을 받고 있어요');F=await Promise.all(L.map(pkG))}
  if(!navigator.canShare({files:F})){say(no);return}
  await navigator.share({files:F})}
 catch(e){if(e&&e.name==='AbortError')return;say(e&&e.name==='NotAllowedError'?'그림을 다 받았어요. 한 번 더 눌러 주세요.':'그림을 못 받았어요. 인터넷을 보고 다시 눌러 주세요.')}}
function pkSee(){if(PKO)PKO.disconnect();PKO=new IntersectionObserver(E=>E.forEach(x=>{if(x.isIntersecting){PKO.unobserve(x.target);pkJ(+x.target.dataset.pkj).forEach(i=>pkG(i).catch(()=>{}))}}));document.querySelectorAll('[data-pkj]').forEach(x=>PKO.observe(x))}
function rPk(){setTimeout(pkSee,60);let n=0;
 return`<p class="nt cpn">묶음마다 한 번에 카톡으로 보내요. 그림을 누르면 크게 떠요.</p>${G.pk.map((s,j)=>`<section class="cps" data-pkj="${j}"><header><h3>${E(s.n)}</h3><button class="cpb" data-pks="j${j}">${I('out')}${s.v.length}장 보내기</button></header><div class="cpg">${s.v.map(p=>`<button data-pkv="${n}"><img src="${pkU(n++)}" alt="" width="360" height="640" loading="lazy"><b>${E(p.t.replace(/^\d+\. /,''))}</b></button>`).join('')}</div>${s.k==='v'?`<a class="cpr" href="https://services.digital.go.jp/ko/visit-japan-web/guide" target="_blank" rel="noopener">화면은 일본 디지털청 안내를 보고 다시 그렸어요 (CC BY 4.0)</a>`:''}</section>`).join('')}`}
const pkOn=()=>{const b=$('#big');b.classList.add('on');clearTimeout(PKT);PKT=setTimeout(()=>b.classList.remove('on'),2400)};
function pkV(i){const b=$('#big'),p=pkL()[i];if(!p||(!b.hidden&&b.classList.contains('cpv')&&p.j!==pkL()[PKI].j)){pkOn();return}PKI=i;b.className='cpv';b.innerHTML=`<img src="${pkU(i)}" alt="${E(p.a)}"><div class="cpc"><button data-bigx="1" aria-label="닫기">${I('x')}</button><button data-pkm="-1" aria-label="앞 그림" ${p.i?'':'disabled'}>${I('cl')}</button><button data-pkm="1" aria-label="다음 그림" ${p.i<p.m-1?'':'disabled'}>${I('cr')}</button><button class="s" data-pks="${i}">${I('out')}보내기</button></div>`;if(b.hidden){b.hidden=false;bgO()}pkOn();if(p.i<p.m-1)new Image().src=pkU(i+1)}
document.addEventListener('click',e=>{const t=e.target.closest('[data-pks],[data-pkv],[data-pkm]'),b=$('#big');if(!t){if(!b.hidden&&b.classList.contains('cpv')&&!e.target.closest('[data-bigx]')){if(b.classList.contains('on'))b.classList.remove('on');else pkOn()}return}const d=t.dataset;if(d.pkv!=null)pkV(+d.pkv);else if(d.pkm)pkV(PKI+ +d.pkm);else pkS(d.pks[0]==='j'?pkJ(+d.pks.slice(1)):[+d.pks])});
{const b=$('#big');let x0=0,y0=0,on=0;b.addEventListener('touchstart',e=>{on=b.classList.contains('cpv')&&e.touches.length===1;if(on){x0=e.touches[0].clientX;y0=e.touches[0].clientY}},{passive:true});
 b.addEventListener('touchend',e=>{if(!on)return;on=0;const t=e.changedTouches[0],dx=t.clientX-x0,dy=t.clientY-y0;if(Math.abs(dx)>50&&Math.abs(dy)<Math.abs(dx)*.7&&x0>24&&x0<innerWidth-24)pkV(PKI+(dx<0?1:-1))},{passive:true});
 addEventListener('keydown',e=>{if(b.hidden||!b.classList.contains('cpv'))return;if(e.key==='ArrowRight')pkV(PKI+1);else if(e.key==='ArrowLeft')pkV(PKI-1)})}
/* 그림이 한 번 안 받아지면 조금 뒤에 다시 받아요 */
document.addEventListener('error',e=>{const i=e.target;if(i&&i.tagName==='IMG'&&i.closest('.cpg,.cpv')&&!(i.dataset.re>2)){const n=i.dataset.re=(+i.dataset.re||0)+1,u=i.src.split('?')[0];setTimeout(()=>{i.src=u+'?r='+n},900*n)}},true);
