/* 2D 지도를 인터넷 없이 쓰게 해 주는 파일이에요. 3D 앱 파일은 건드리지 않아요. */
const C='osk-2d-1dff56cd',T='osk-2d-tile-43b6875e';
const SHELL=['map2d.html','data/guide.json','data/hl.json','data/turns.json','data/plans.json','data/routes.json','data/m2/base.json','data/ak.json'];
const base=new URL('./',self.location).pathname;
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(SHELL.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('osk-2d-')&&n!==C&&n!==T).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
const late=(p,ms)=>new Promise((ok,no)=>{const t=setTimeout(()=>no(new Error('늦음')),ms);p.then(v=>{clearTimeout(t);ok(v)},e=>{clearTimeout(t);no(e)})});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(u.origin!==location.origin||!u.pathname.startsWith(base))return;const p=u.pathname.slice(base.length);
 if(p.startsWith('data/m2/')&&p!=='data/m2/base.json'||/^img\/(\w+\.jpg|pk\/\w+\.png)$/.test(p)){e.respondWith(caches.open(T).then(c=>c.match(p).then(h=>h||fetch(r).then(q=>{if(q.ok)c.put(p,q.clone());return q}))));return}
 if(SHELL.includes(p))e.respondWith(caches.open(C).then(c=>c.match(p).then(h=>{const n=fetch(new Request(u.href.split('#')[0],{cache:'no-cache'})).then(q=>{if(q.ok)c.put(p,q.clone());return q});return h?late(n,3500).catch(()=>h):n})))});
