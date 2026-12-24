// Kantige Kurven finden (Nutzer 24.12.2026): Fahrbahnrand, Absperrungen, Randsteine sowie Außenkanten aller Bodenflächen (Lack, Asphalt, Kies, Schrift).
// Aufruf: JS=ecken.js T=1500 bash tools/pruefen/lauf.sh <strecke> <port>   oder in offener Strecke: dauer.sh js <strecke> tools/pruefen/ecken.js
// knick = sichtbare Ecke zwischen zwei geraden Stücken ab 4 m, zack = Zickzack innerhalb von 8 m, hoehe = aufliegende Schrift/Bemalung schwebt über dem Boden
await 0; return window.__stkEval(`(()=>{
 const G=180/Math.PI, F=[], turn=(a,b,c)=>{ const x=b[0]-a[0],y=b[1]-a[1],u=c[0]-b[0],v=c[1]-b[1]; return Math.atan2(x*v-y*u,x*u+y*v)*G; }, len=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
 const nah=(x,z)=>{ const d=nearestDist(x,z); return d; };
 const rein=P=>{ const Q=[]; for(const p of P){ if(!Q.length||len(Q[Q.length-1],p)>.05) Q.push(p); } return Q; };
 const pruef=(P0,zu,name,filter)=>{ const P=rein(P0); /* gerade Zwischenpunkte zusammenfassen */ let Q=[]; for(let i=0;i<P.length;i++){ if(i&&i<P.length-1&&Q.length&&Math.abs(turn(Q[Q.length-1],P[i],P[i+1]))<1.2) continue; Q.push(P[i]); }
  const n=Q.length; if(n<4) return; const T=[]; for(let i=1;i<n-1;i++) T.push([i,turn(Q[i-1],Q[i],Q[i+1]),len(Q[i-1],Q[i]),len(Q[i],Q[i+1])]);
  for(const [i,w,a,b] of T){ const W=Math.abs(w); if(a>4&&b>4&&W>9&&W<60){ const d=nah(Q[i][0],Q[i][1]); if(filter(d,Q[i])) F.push(['knick',name,+(d[1]*DS).toFixed(0),+d[0].toFixed(1),+w.toFixed(0),+Math.min(a,b).toFixed(1)]); } }
  for(let i=0;i<T.length-3;i++){ let s=0,b=0,l=0,k=i; for(;k<T.length&&l<8;k++){ s+=T[k][1]; b+=Math.min(90,Math.abs(T[k][1])); l+=T[k][3]; } if(k-i>=4&&b-Math.abs(s)>110){ const q=Q[T[i][0]],d=nah(q[0],q[1]); if(filter(d,q)) F.push(['zack',name,+(d[1]*DS).toFixed(0),+d[0].toFixed(1),+(b-Math.abs(s)).toFixed(0),k-i]); i=k; } } };
 const ND=nearestDist(PX[5],PZ[5]); 
 for(const [q,W,bit] of [[1,WR,2],[-1,WL,1]]){ const E=[]; for(let i=0;i<N;i++) E.push([PX[i]+RX[i]*HW[i]*q,PZ[i]+RZ[i]*HW[i]*q]); pruef(E,true,'Fahrbahnrand '+(q>0?'rechts':'links'),()=>true);
  let Z=[]; const los=()=>{ if(Z.length>4) pruef(Z,false,'Absperrung '+(q>0?'rechts':'links'),()=>true); Z=[]; }; for(let i=0;i<N;i++){ if((NOWALL&&NOWALL[i]&bit)||!(W[i]<60)){ los(); continue; } Z.push([PX[i]+RX[i]*W[i]*q,PZ[i]+RZ[i]*W[i]*q]); } los(); }
 let netze=0; const key=(x,z)=>Math.round(x*20)+','+Math.round(z*20);
 trackGroup.updateMatrixWorld(true);
 for(const m of trackGroup.children){ if(!m.isMesh||m.isInstancedMesh||!m.visible||!m.geometry||!m.geometry.attributes.position||Array.isArray(m.material)||!m.material) continue; const M=m.material,u=m.userData; if(!(u.strip||u.flat||(M.userData&&M.userData.lack))||u.tile) continue; const P=m.geometry.attributes.position, I=m.geometry.index, n=I?I.count:P.count; if(n<12||n>900000) continue; if(Math.abs(m.position.x)+Math.abs(m.position.z)>.01) continue;
  const c=M.color?M.color.getHexString():'', src=M.map&&M.map.image&&(M.map.image.src||'').split('/').pop()||'', name=(src||'ohne')+':'+c+(M.transparent?':T':'')+(M.userData&&M.userData.lack?':lack':''); if(M.transparent&&!(u.fixed)) continue; netze++;
  const K=new Map(), V=new Map(); for(let k=0;k<n;k+=3){ const t=[0,1,2].map(e=>{ const j=I?I.getX(k+e):k+e, x=P.getX(j), z=P.getZ(j), s=key(x,z); V.has(s)||V.set(s,[x,z]); return s; }); if(t[0]===t[1]||t[1]===t[2]||t[0]===t[2]) continue; for(let e=0;e<3;e++){ const a=t[e],b=t[(e+1)%3], s=a<b?a+'|'+b:b+'|'+a; K.set(s,(K.get(s)||0)+1); } }
  const A=new Map(); for(const [s,z] of K){ if(z!==1) continue; const [a,b]=s.split('|'); (A.get(a)||A.set(a,[]).get(a)).push(b); (A.get(b)||A.set(b,[]).get(b)).push(a); }
  const weg=new Set(); for(const st of A.keys()){ if(weg.has(st)) continue; const L=[V.get(st)]; weg.add(st); let c2=st; for(let g=0;g<200000;g++){ const w=(A.get(c2)||[]).find(x=>!weg.has(x)); if(!w) break; weg.add(w); L.push(V.get(w)); c2=w; } if(L.length>5) pruef(L,true,name,(d,p)=>d[0]<HW[d[1]%N]+14&&d[0]>HW[d[1]%N]-.5); } }
 /* zusammenfassen: je Name und 20 m einmal, stärkste zuerst */
 const S=new Map(); for(const f of F){ const k=f[0]+f[1]+Math.round(f[2]/20); const g=S.get(k); if(!g||Math.abs(f[4])>Math.abs(g[4])) S.set(k,f); } const O=[...S.values()].sort((a,b)=>Math.abs(b[4])-Math.abs(a[4])), Z={}; for(const f of O){ const k=f[0]+' '+f[1]; Z[k]=(Z[k]||0)+1; }
 return JSON.stringify({n:O.length,netze,ND,zahl:Z,O:O.slice(0,140)}); })()`)
