/* ---- 가족 브리핑: 하루를 큰 글씨 몇 장으로. 넘기며 설명하고, 소리로 듣고, 카톡으로 보내요 ----
   글은 brief.py(guide.json 의 br)에 있어요. br[0]은 여행 전체, br[1]~[5]는 날마다예요. 시각은 일정에서 가져와서 일정이 바뀌면 같이 바뀌어요. */
let BF=null;
const bfA=(d,g)=>DY[d]&&DY[d].L.find(a=>a.gid===g),
 /* [시각이나 단계 이름] → 분. 단계가 빠졌으면 null */
 bfM=(d,t)=>{if(typeof t!=='string')return null;const m=/^(\d+):(\d\d)$/.exec(t);if(m)return+m[1]*60+ +m[2];const x=/^([a-z0-9_]+)([+-]\d+)?$/.exec(t),a=x&&bfA(/^d[1-5]/.test(x[1])?+x[1][1]-1:d,x[1]);return a&&!a.skip?tmOf(a)+(+x[2]||0):null},
 bfKm=d=>{let m=0;for(const a of DY[d].L)if(!a.skip)for(const s of sgs(a))if(s.k==='walk')m+=s.n;return(m/1000).toFixed(1)},
 bfN=d=>d<0?'여행 전체':`${DN[d][0]} ${DN[d][1]}`;
/* 빠진 단계만 다루는 장은 저절로 없어져요 */
const bfS=d=>G.br[d+1].filter(s=>{if(d<0)return 1;if(s.g&&bfM(d,s.g)==null)return 0;return 1});
const bfV=d=>G.vr&&G.vr[d]?G.vr[d].s.flatMap(g=>g.v).filter(x=>x.x&&x.b!=='').map(x=>({w:x.w,d:x.b||x.d})).slice(0,4):[];
const bfT=(d,s)=>(s.v||[]).map(([t,l,x])=>[bfM(s.d??d,t),l,x]).filter(r=>r[0]!=null);
const bfX=(t,d)=>t.replace(/\{km\}/g,()=>bfKm(d)).replace(/\{([a-z0-9_]+(?:[+-]\d+)?)\}/g,(m,g)=>{const v=bfM(d,g);return v==null?'':hmK(v)});
const hmK=m=>{m=Math.round(m);return`${Math.floor(m/60)%24}시${m%60?` ${m%60}분`:''}`};
const bfI=(p,c='')=>{if(p[0]==='!')return`<div class="im${c} icn">${I(p.slice(1))}</div>`;const[k,y]=p.split('@');return`<div class="im${c}" style="background-image:url(img/${k}.jpg)${y?`;background-position:50% ${y}%`:''}"><i>${E(pcT(k))}</i></div>`};
function bfH(d,s){const X=t=>E(bfX(t,d)),h=`<h2>${X(s.t||'')}</h2>`;
 if(s.k==='c')return`<div class="bc">${bfI(s.p)}<div class="tx"><small>${d<0?'1월 5일 화요일 ~ 9일 토요일':`1월 ${DN[d][0].split('/')[1]}일 ${DN[d][1]}요일`}</small><h1>${X(s.t)}</h1><p>${X(s.x||'')}</p></div></div>`;
 if(s.k==='m')return`<div class="bl">${h}${s.x?`<p class="su">${X(s.x)}</p>`:''}${d>=0&&wxT(d)?`<p class="wt">${I('rain')}${E(wxT(d))}</p>`:''}<div class="tm">${bfT(d,s).map(r=>`<div${r[2]?' class="r"':''}><time>${hm(r[0])}</time><b>${E(r[1])}</b></div>`).join('')}</div></div>`;
 if(s.k==='p')return`<div class="bp">${bfI(s.p)}<div class="tx">${s.g?`<time>${hm(bfM(d,s.g))}</time>`:''}${h}<ul>${s.l.map(l=>`<li>${X(l)}</li>`).join('')}</ul>${s.o?`<p class="ob"><b>${E(s.o[0])}</b>${X(s.o[1])}</p>`:''}</div></div>`;
 if(s.k==='e')return`<div class="bl">${h}<div class="ea">${s.v.map(r=>`<div>${bfI(r[0],' s')}<span><small>${X(r[1])}</small><b>${E(r[2])}</b><em>${X(r[3])}</em></span></div>`).join('')}</div></div>`;
 if(s.k==='b')return`<div class="bl">${h}${s.x?`<p class="su">${X(s.x)}</p>`:''}<div class="ic">${s.v.map(r=>`<div>${I(r[0])}<span><b>${X(r[1])}</b>${r[2]?`<em>${X(r[2])}</em>`:''}</span></div>`).join('')}</div></div>`;
 if(s.k==='d')return`<div class="bl">${h}<div class="dd">${DN.map((n,i)=>`<button data-bfd="${i}" style="--c:${DC[i]}"><span><i>${n[0]}</i>${n[1]}</span><b>${E(DY[i].w)}</b><em>${E(s.v[i])}</em></button>`).join('')}</div></div>`;
 if(s.k==='v'){const V=d<0?s.v.map(r=>({w:r[0],d:r[1]})):bfV(d);return`<div class="bl">${h}<div class="va">${V.map(x=>`<div><b>${E(x.w)}</b><p>${X(x.d)}</p></div>`).join('')}</div></div>`}
 if(s.k==='k'){const P=s.v||G.lvd[d].p;return`<div class="bl">${h}<ul class="pk">${P.map(t=>`<li>${I('ok')}${E(t)}</li>`).join('')}</ul><button class="sd" data-bf="k">${I('say')}<span><b>카톡으로 보내기</b><small>${d<0?'여행 전체를':'이날 일정을'} 글로 보내요</small></span></button></div>`}
 return''}
/* 소리로 들려줄 말 */
const bfW=t=>t.replace(/(\d{1,2}):(\d\d)/g,(m,a,b)=>`${+a}시${+b?` ${+b}분`:''}`).replace(/ → /g,', ').replace(/ · /g,', ').replace(/~/g,'에서 ').replace(/USJ/g,'유니버설').replace(/km/g,'킬로미터').replace(/QR/g,'큐알');
function bfSay(d,s){const X=t=>bfX(t,d),J=a=>a.filter(Boolean).map(t=>/[.?!]$/.test(t)?t:t+'.').join(' ');let o=[];
 if(s.k==='c')o=[d<0?'오사카와 교토 여행 이야기예요':`1월 ${DN[d][0].split('/')[1]}일 ${DN[d][1]}요일이에요`,X(s.t),X(s.x||'')];
 else if(s.k==='m')o=[X(s.t),s.x?X(s.x):'',d>=0?wxT(d):'',...bfT(d,s).map(r=>`${hmK(r[0])}, ${r[1]}`)];
 else if(s.k==='p')o=[(s.g?hmK(bfM(d,s.g))+', ':'')+X(s.t),...s.l.map(X),s.o?`${s.o[0]}. ${X(s.o[1])}`:''];
 else if(s.k==='e')o=[X(s.t),...s.v.map(r=>`${X(r[1])}은 ${r[2]}. ${X(r[3])}`)];
 else if(s.k==='b')o=[X(s.t),s.x?X(s.x):'',...s.v.map(r=>`${X(r[1])}. ${X(r[2]||'')}`)];
 else if(s.k==='d')o=[X(s.t),...DN.map((n,i)=>`${n[0].split('/')[1]}일 ${n[1]}요일, ${DY[i].w}. ${s.v[i]}`)];
 else if(s.k==='v')o=[X(s.t),...(d<0?s.v.map(r=>({w:r[0],d:r[1]})):bfV(d)).map(x=>`${x.w}. ${X(x.d)}`)];
 else if(s.k==='k')o=[X(s.t),(s.v||G.lvd[d].p).join(', ')];
 return bfW(J(o))}
/* 카톡으로 보낼 글 */
function bfTxt(d){const X=t=>bfX(t,d),S=bfS(d),o=[],u=location.href.split('#')[0]+'#brief/'+(d+1);
 for(const s of S){if(s.k==='c')o.push(d<0?'[오사카 · 교토 4박 5일]':`[${DN[d][0]} ${DN[d][1]} ${DY[d].w}]`,X(s.t),s.x?X(s.x):'');
  else if(s.k==='m')o.push('',s.t,...(d>=0&&wxT(d)?['날씨: '+wxT(d)]:[]),...bfT(d,s).map(r=>`${hm(r[0])} ${r[1]}`));
  else if(s.k==='p')o.push('',`${s.g?hm(bfM(d,s.g))+' ':''}${X(s.t)}`,...s.l.map(l=>'· '+X(l)),...(s.o?[`· ${s.o[0]}: ${X(s.o[1])}`]:[]));
  else if(s.k==='e')o.push('',s.t,...s.v.map(r=>`· ${X(r[1])}: ${r[2]}`));
  else if(s.k==='b')o.push('',s.t,...s.v.map(r=>`· ${X(r[1])}${r[2]?': '+X(r[2]):''}`));
  else if(s.k==='d')o.push('',s.t,...DN.map((n,i)=>`${n[0]} ${n[1]} ${DY[i].w}: ${s.v[i]}`));
  else if(s.k==='v')o.push('',s.t,...(d<0?s.v.map(r=>({w:r[0],d:r[1]})):bfV(d)).map(x=>`· ${x.w}: ${X(x.d)}`));
  else if(s.k==='k')o.push('',s.t,(s.v||G.lvd[d].p).map(t=>'· '+t).join('\n'))}
 return o.join('\n').replace(/\n{3,}/g,'\n\n').trim()+'\n\n앱에서 보기: '+u}
const bfSh=t=>{if(navigator.share)navigator.share({text:t}).catch(()=>{});else if(navigator.clipboard)navigator.clipboard.writeText(t).then(()=>say('복사했어요. 가족 채팅방에 붙여넣어요.'),()=>say('이 브라우저에서는 보내기가 안 돼요.'));else say('이 브라우저에서는 보내기가 안 돼요.')};
/* ---- 화면 ---- */
function bfR(dir){const b=$('#big');if(!BF)return;const S=bfS(BF.d),s=S[BF.i],n=S.length,sp='speechSynthesis'in window;
 b.className='bf';b.style.setProperty('--dc',BF.d<0?'var(--ink)':DC[BF.d]);
 b.innerHTML=`<div class="bh"><div class="pg" aria-hidden="true">${S.map((_,i)=>`<i class="${i<BF.i?'d':i===BF.i?'o':''}"></i>`).join('')}</div><span>${bfN(BF.d)}${BF.d<0?'':` ${E(dT(BF.d)[0])}`}</span><button data-bigx="1" aria-label="닫기">${I('x')}</button></div><div class="bs${dir?dir>0?' n':' p':''}" aria-live="polite">${bfH(BF.d,s)}</div><div class="bb"><button data-bf="p" aria-label="앞 장" ${BF.i?'':'disabled'}>${I('cl')}</button>${sp?`<button data-bf="s" aria-label="소리로 듣기" aria-pressed="${!!BF.au}">${I(BF.au?'pause':'vol')}<b>${BF.au?'멈추기':'소리로 듣기'}</b></button>`:''}<button class="go" data-bf="n">${BF.i<n-1?`<b>다음</b>${I('cr')}`:BF.d<4&&BF.d>=0?`<b>${DN[BF.d+1][0]} ${E(DY[BF.d+1].w)}</b>${I('cr')}`:'<b>끝내기</b>'}</button></div>`;
 /* 화면이 작아서 넘치면 조금 줄여서 한 장에 다 보이게 */
 const z=b.querySelector('.bs>*'),w=b.querySelector('.bs');b.hidden=false;if(z)for(let k=0,q=1;k<4&&w.scrollHeight>w.clientHeight+1&&q>.78;k++){q=Math.max(.78,q*Math.min(.97,w.clientHeight/w.scrollHeight));z.style.zoom=q}
 const nx=S[BF.i+1],pr=nx&&(nx.p||nx.v&&nx.k==='e'&&nx.v[0][0]);if(pr&&String(pr)[0]!=='!')new Image().src=`img/${String(pr).split('@')[0]}.jpg`}
function bfOpen(d,i=0){if(!G.br)return;BF={d,i:Math.min(i,bfS(d).length-1),au:0,k:0};bfR(0);bgO();}
function bfGo(k){if(!BF)return;const n=bfS(BF.d).length;let i=BF.i+k,d=BF.d;if(i<0)return;if(i>=n){if(d<0||d>3){bgX();return}d++;i=0}BF.d=d;BF.i=i;bfR(k);if(BF.au)bfPl()}
/* 한 장을 다 읽으면 다음 장으로 */
function bfPl(){const k=++BF.k;try{speechSynthesis.cancel()}catch(e){}const S=bfS(BF.d),L=bfSay(BF.d,S[BF.i]).match(/[^.?!]+[.?!]*/g)||[];let j=0;const nx=()=>{if(!BF||BF.k!==k||!BF.au)return;const t=(L[j++]||'').trim();if(!t){if(BF.i<S.length-1)setTimeout(()=>{if(BF&&BF.k===k&&BF.au)bfGo(1)},500);else{BF.au=0;bfR(0)}return}
  const u=new SpeechSynthesisUtterance(t),v=speechSynthesis.getVoices().find(v=>/^ko/.test(v.lang));u.lang='ko-KR';if(v)u.voice=v;u.rate=1;let done=0;const f=()=>{if(!done){done=1;clearTimeout(tm);nx()}},tm=setTimeout(f,3500+t.length*330);u.onend=f;u.onerror=f;speechSynthesis.speak(u)};setTimeout(nx,60)}
{const b=$('#big');
 b.addEventListener('click',e=>{if(!BF)return;const t=e.target.closest('[data-bf],[data-bfd]');if(!t)return;e.stopPropagation();const k=t.dataset.bf;if(t.dataset.bfd!=null){BF.d=+t.dataset.bfd;BF.i=0;bfR(1);if(BF.au)bfPl();return}if(k==='n')bfGo(1);else if(k==='p')bfGo(-1);else if(k==='k')bfSh(bfTxt(BF.d));else if(k==='s'){BF.au=BF.au?0:1;if(BF.au){bfR(0);bfPl()}else{BF.k++;try{speechSynthesis.cancel()}catch(x){}bfR(0)}}});
 let x0=0,y0=0,on=0;b.addEventListener('touchstart',e=>{on=BF&&e.touches.length===1;if(on){x0=e.touches[0].clientX;y0=e.touches[0].clientY}},{passive:true});
 b.addEventListener('touchend',e=>{if(!on||!BF)return;on=0;const t=e.changedTouches[0],dx=t.clientX-x0,dy=t.clientY-y0;if(Math.abs(dx)>55&&Math.abs(dy)<Math.abs(dx)*.6&&x0>24&&x0<innerWidth-24)bfGo(dx<0?1:-1)},{passive:true});
 addEventListener('keydown',e=>{if(!BF||b.hidden)return;if(e.key==='ArrowRight'||e.key==='PageDown'){e.preventDefault();bfGo(1)}else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();bfGo(-1)}});
 /* 닫히면(뒤로 가기 포함) 소리도 멈춰요 */
 new MutationObserver(()=>{if(b.hidden&&BF){BF=null;b.className='';b.innerHTML='';try{speechSynthesis.cancel()}catch(e){}}}).observe(b,{attributes:true,attributeFilter:['hidden']})}
/* ---- 가족에게: 지금 무슨 말을 하면 되는지. 그대로 읽거나, 폰이 말하거나, 카톡으로 보내요 ---- */
const fmK={walk:'걸어서',bus:'택시로',limo:'버스로'},fmG=(S,j=0,pr=0)=>{const R=[];S.slice(j).forEach((s,i)=>{const k=fmK[s.k]||'전철로',m=s.min*(i||!pr?1:1-pr/s.n),q=R[R.length-1];if(q&&q[0]===k)q[1]+=m;else R.push([k,m])});return R};
const fmN=a=>G.fn[a.gid]||nmL(a),fmR=R=>`${R.map(r=>`${r[0]} ${Math.max(1,Math.round(r[1]))}분`).join(', ')}이에요.`;
function fmT(){if(!LI)return null;const a=lvA(),X=G.fm[a.gid]||'',now=lvNow(),W=o=>o.filter(Boolean);
 if(LI.end){const v=G.lvd[LI.d+1],D1=DY[LI.d+1],f=D1&&D1.L.find(b=>!b.skip);return{h:'오늘 일정이 끝났어요. 고생하셨어요.',l:v&&f?[`내일은 ${IE(v.h)}.`,`${hmK(f.st)}에 나가요.`]:[]}}
 if(LI.tg)return{h:`${LI.tg.n}에 잠깐 들렀다 가요.`,l:[]};
 if(LI.ph==='pre'){const v=G.lvd[LI.d],w=wxT(LI.d);return{h:`오늘은 ${IE(v.h)}.`,l:W([`${hmK(Math.max(now,a.st))}에 나가요.`,w,`챙길 것은 ${IE(v.p.slice(0,3).map(t=>t.replace(/\s*\(.*?\)/g,'').split('.')[0]).join(', '))}.`])}}
 const lt_=lvLate(),L0=lt_.bad.length?(lt_.now?'지금 나가야 시간이 맞아요.':'조금 서둘러 주세요.'):'';
 if(LI.ph==='go'){const S=sgs(a),R=fmG(S,LI.j,LI.pr||0),s=S[LI.j],wt=!LI.b&&s&&s.k!=='walk'?Math.max(0,(lvDep(a,now,LI.j)??now)-now):0,m=R.reduce((t,r)=>t+r[1],0)+wt,rd=S.slice(LI.j).some(s=>s.k!=='walk'&&s.min>=12);
  return{h:LI.b&&s?`${(s.rj?s.rj.ko:dst(a))}에서 내려요.`:`이제 ${RO(fmN(a))} 가요.`,l:W([L0,`${fmR(R)}${m>5?` ${hmK(Math.round((now+m)/5)*5)}쯤 도착해요.`:''}`,isGo(a)?X:'',rd&&!LI.b?'화장실에 갈 사람은 지금 말해 주세요.':''])}}
 const n=lvN(a),lv=lvLv(),r=lv-now,M=lvMt(),dn=LI.k>=atDo(a).length;
 if(n&&(r<=6||dn&&!isGo(a))){const R=fmG(sgs(n));return{h:r>1&&r<=6?`${Math.round(r)}분 뒤에 나가요.`:'이제 나가요.',l:W([L0,'화장실에 갈 사람은 지금 다녀와요.',`다음은 ${IE(fmN(n))}.${R.length?' '+fmR(R):''}`])}}
 const nm=G.fn[a.gid]||nmA(a),T=/\d+시|시 /.test(X);return{h:`${isGo(a)?'':'여기는 '}${IE(nm)}.`,l:W([L0,X,n&&!isGo(a)&&!M&&!T?`${hmK(Math.round(lv/5)*5)}까지 있어요.`:'',M&&!/만나|오세요/.test(X)?`${hmK(M.t)}에 ${M.n}에서 다시 만나요.`:''])}}
function fmOpen(){const f=fmT(),b=$('#big');if(!f)return;const t=[f.h,...f.l].join(' ');b.className='fm';b.innerHTML=`<button class="b1 x" data-bigx="1">${I('x')}닫기</button><small>가족에게 이렇게 말해요</small><p>${E(f.h)}</p>${f.l.map(x=>`<p class="l">${E(x)}</p>`).join('')}<div class="fmx">${'speechSynthesis'in window?`<button data-fms="${E(t)}">${I('vol')}소리로 말하기</button>`:''}<button class="k" data-fmk="${E([f.h,...f.l].join('\n'))}">${I('out')}카톡으로 보내기</button></div>`;b.hidden=false;bgO()}
document.addEventListener('click',e=>{const t=e.target.closest('[data-fms],[data-fmk],[data-fmo]');if(!t)return;const d=t.dataset;if(d.fmo){fmOpen();return}if(d.fms)speak(bfW(d.fms));else bfSh(d.fmk)});
/* 그 단계에서 생길 수 있는 일 */
const vrS=c=>{if(!G.vr||c.t==='pre'||c.t==='end')return'';const R=G.vr[LI.d].s.flatMap(g=>g.v).filter(x=>x.g&&x.g.includes(c.a.gid));return R.length?`<h2 class="s3h">이럴 땐</h2><div class="vr3">${R.map(vrL).join('')}</div>`:''};
/* ---- 날마다 예보: 앱을 열 때 새로 받아요. 도시 자리만 보내고 받은 것은 이 기기에만 둬요 ---- */
let WD=LS.g('osk-wx')||null,wdB=0;
const WCT=['o','o','o','k','o'],wxG=(d,c)=>{const r=WD&&WD.d&&WD.d[DD[d]];return r?r[c||WCT[d]]||null:null};
async function wxF(){if(wdB||WD&&Date.now()-WD.t<108e5||!navigator.onLine)return;wdB=1;try{const j=await(await fetch('https://api.open-meteo.com/v1/forecast?latitude=34.68,35,36.72&longitude=135.5,135.77,127.5&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,precipitation_sum,snowfall_sum,wind_gusts_10m_max&timezone=Asia%2FTokyo&forecast_days=16')).json(),o={};
  (Array.isArray(j)?j:[j]).forEach((q,i)=>q.daily.time.forEach((t,k)=>{if(DD.includes(t))(o[t]=o[t]||{})['okc'[i]]=['temperature_2m_max','temperature_2m_min','precipitation_probability_max','precipitation_sum','snowfall_sum','wind_gusts_10m_max'].map(n=>q.daily[n]?q.daily[n][k]:null)}));
  if(Object.keys(o).length){WD={t:Date.now(),d:o};LS.s('osk-wx',WD);if(!BF&&$('#big').hidden&&(tab==='now'&&!LI||tab==='day'&&!pgP&&pgV==='v'||tab==='help'&&hpG==='vr'))render()}}catch(e){}wdB=0}
const wxD=v=>{v=Math.round(v);return v<0?`영하 ${-v}도`:`${v}도`};
/* 나흘보다 먼 날은 비 확률을 믿고, 확률과 비 양이 서로 다르면 '아직 갈려요'라고 말해요 */
const wxFr=d=>(Date.parse(DD[d]+'T00:00:00+09:00')-Date.now())/864e5,wxW=(d,r)=>(r[2]??0)>=50||(r[3]??0)>=2&&wxFr(d)<=4,wxM=(d,r)=>!wxW(d,r)&&(r[3]??0)>=2,wxQ=(d,r)=>r[4]>.2?'눈':wxW(d,r)?'비':'',wxS=d=>{const r=wxG(d);return r&&r[0]!=null?`${Math.round(r[0])}°${wxM(d,r)?'':wxQ(d,r)||(r[2]??0)>=30?` ${wxQ(d,r)||'비'} ${r[2]??'?'}%`:' 맑거나 흐림'}`:''},
 wxT=d=>{const r=wxG(d);return r&&r[0]!=null?`${WCT[d]==='k'?'교토는 ':''}낮 ${wxD(r[0])}, 밤 ${wxD(r[1])}${wxM(d,r)?'예요. 비가 올지는 아직 갈려요.':`이고 ${r[4]>.2?'눈이':'비가'} 올 확률은 ${r[2]??'?'}%\u2060예요.`}`:''},
 wxA=d=>{const r=wxG(d),o=[];if(!r)return'';const wet=wxW(d,r),far=wxFr(d);if(wxM(d,r))o.push('우산을 가방에 넣어 둬요.');if(r[4]>.2)o.push('눈길이 미끄러워요. 나가기 전에 전철이 다니는지 봐요.');else if(wet)o.push(d===1?'우비 4개를 챙겨요. 실내 놀이기구부터 해요.':d===2?'우산을 챙기고, 성까지 택시로 가요.':'우산을 챙겨요.');if((r[5]??0)>=55)o.push(d===1?'바람이 세요. 롤러코스터가 멈출 수 있어요.':d===4||d===0?'바람이 세요. 비행기와 공항 가는 길을 먼저 확인해요.':'바람이 세요.');if(r[1]!=null&&r[1]<=2)o.push('핫팩을 넉넉히 챙겨요.');if(far>6)o.push('아직 많이 바뀌어요. 사흘 전에 다시 봐요.');return o.join(' ')},
 wxC=d=>{const t=wxT(d);if(!t)return'';const c=d===0&&wxG(0,'c'),q=new Date(WD.t+324e5);return`<div class="wxc"><b>${I('rain')}지금 예보</b><p>${t}${c&&(c[4]>.2||(c[5]??0)>=55)?` 청주는 ${c[4]>.2?'눈':'센 바람'} 예보가 있어요. 비행기가 제때 뜨는지 봐요.`:''}</p>${wxA(d)?`<p><b>${wxA(d)}</b></p>`:''}<small>${q.getUTCMonth()+1}/${q.getUTCDate()} ${hm(q.getUTCHours()*60+q.getUTCMinutes())}에 받았어요. 자료 Open-Meteo</small></div>`};
setTimeout(()=>{if(G)wxF()},4000);addEventListener('online',()=>wxF());document.addEventListener('visibilitychange',()=>{if(!document.hidden&&typeof G!=='undefined'&&G)wxF()});
