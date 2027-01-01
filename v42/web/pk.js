/* ---- 엄마 아빠께 보내기: 준비 그림 7장 (card.py 가 만든 img/pk/*.png, 목록은 G.pk) ----
   한꺼번에 카톡으로 보내거나, 크게 띄워서 그대로 캡처해요. 크게 띄우면 단추는 잠깐 보였다가 없어져요. */
const PKF=[],PKP=[];let PKI=0,PKT=0;
const pkU=i=>'img/pk/'+G.pk[i].f,
 /* 보내기 단추를 누른 바로 그때 보낼 수 있게 그림을 미리 받아 둬요 */
 pkG=i=>PKF[i]?Promise.resolve(PKF[i]):PKP[i]||(PKP[i]=fetch(pkU(i)).then(r=>r.ok?r.blob():Promise.reject(new Error('없음'))).then(b=>PKF[i]=new File([b],`여행 준비 ${i+1}.png`,{type:'image/png'})).finally(()=>{PKP[i]=null}));
async function pkS(L){try{if(!navigator.share||!navigator.canShare){say('이 브라우저에서는 바로 못 보내요. 그림을 눌러 크게 띄우고 캡처해요.');return}
  const F=L.every(i=>PKF[i])?L.map(i=>PKF[i]):await Promise.all(L.map(pkG));
  if(!navigator.canShare({files:F})){say('이 브라우저에서는 바로 못 보내요. 그림을 눌러 크게 띄우고 캡처해요.');return}
  await navigator.share({files:F})}
 catch(e){if(e&&e.name==='AbortError')return;say(e&&e.name==='NotAllowedError'?'한 번 더 눌러 주세요.':'그림을 못 받았어요. 인터넷을 보고 다시 눌러 주세요.')}}
function rPk(){G.pk.forEach((_,i)=>pkG(i).catch(()=>{}));
 return`<button class="cpb" data-pks="all">${I('out')}<span><b>${G.pk.length}장 한꺼번에 보내기</b><small>카카오톡을 누르고 받을 사람을 골라요</small></span></button><p class="nt cpn">그림을 누르면 크게 떠요. 그대로 캡처해도 돼요.</p><div class="cpg">${G.pk.map((p,i)=>`<button data-pkv="${i}"><img src="${pkU(i)}" alt="" width="360" height="640" loading="lazy"><b>${i+1}. ${E(p.t)}</b></button>`).join('')}</div>`}
const pkOn=()=>{const b=$('#big');b.classList.add('on');clearTimeout(PKT);PKT=setTimeout(()=>b.classList.remove('on'),2400)};
function pkV(i){const b=$('#big'),n=G.pk.length;PKI=i=Math.max(0,Math.min(n-1,i));b.className='cpv';b.innerHTML=`<img src="${pkU(i)}" alt="${E(G.pk[i].a)}"><div class="cpc"><button data-bigx="1" aria-label="닫기">${I('x')}</button><button data-pkm="-1" aria-label="앞 그림" ${i?'':'disabled'}>${I('cl')}</button><button data-pkm="1" aria-label="다음 그림" ${i<n-1?'':'disabled'}>${I('cr')}</button><button class="s" data-pks="${i}">${I('out')}보내기</button></div>`;if(b.hidden){b.hidden=false;bgO()}pkOn();if(i<n-1)new Image().src=pkU(i+1)}
document.addEventListener('click',e=>{const t=e.target.closest('[data-pks],[data-pkv],[data-pkm]'),b=$('#big');if(!t){if(!b.hidden&&b.classList.contains('cpv')&&!e.target.closest('[data-bigx]')){if(b.classList.contains('on'))b.classList.remove('on');else pkOn()}return}const d=t.dataset;if(d.pkv!=null)pkV(+d.pkv);else if(d.pkm)pkV(PKI+ +d.pkm);else pkS(d.pks==='all'?G.pk.map((_,i)=>i):[+d.pks])});
{const b=$('#big');let x0=0,y0=0,on=0;b.addEventListener('touchstart',e=>{on=b.classList.contains('cpv')&&e.touches.length===1;if(on){x0=e.touches[0].clientX;y0=e.touches[0].clientY}},{passive:true});
 b.addEventListener('touchend',e=>{if(!on)return;on=0;const t=e.changedTouches[0],dx=t.clientX-x0,dy=t.clientY-y0;if(Math.abs(dx)>50&&Math.abs(dy)<Math.abs(dx)*.7&&x0>24&&x0<innerWidth-24)pkV(PKI+(dx<0?1:-1))},{passive:true});
 addEventListener('keydown',e=>{if(b.hidden||!b.classList.contains('cpv'))return;if(e.key==='ArrowRight')pkV(PKI+1);else if(e.key==='ArrowLeft')pkV(PKI-1)})}
