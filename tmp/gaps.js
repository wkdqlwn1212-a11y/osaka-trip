DY.map((D,d)=>{const o=[];let e=null,en='';for(const a of D.L){for(const id of a.lg){const p=RT.legs[id].p;if(e){const g=Math.hypot(p[0][0]-e[0],p[0][1]-e[1]);if(g>12)o.push(`${a.gid} ${id}: 앞(${en}) 끝에서 ${Math.round(g)}m 떨어져 시작`)}e=p[p.length-1];en=a.gid}
 if(a.w&&e){const g=Math.hypot(a.w[0]-e[0],a.w[1]-e[1]);if(g>40&&a.no)o.push(`${a.gid} 핀이 길 끝에서 ${Math.round(g)}m`)}}return o})
