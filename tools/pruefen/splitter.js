/* Sucht Dreiecke von Bodenstreifen, die von außen bis auf die Fahrbahn reichen (Splitter am Ende eines Kiesbetts); Flächen, die genau an der Fahrbahnkante beginnen, zählen nicht, dazu 8 Fahrerblicke rund um die Strecke (window.__SM = Meterliste) */
const ev = window.__stkEval; ev(`S.sound=false;S.music=false;1`); await window.__race(window.__build(window.__K), 'f1');
const r = ev(`(()=>{const O=[],v=new THREE.Vector3(),q=(P,k)=>{v.fromBufferAttribute(P,k);const [d,j]=nearestDist(v.x,v.z);return [(v.x-PX[j])*RX[j]+(v.z-PZ[j])*RZ[j],j]};
trackGroup.traverse(o=>{if(!o.isMesh||o.isInstancedMesh||!o.userData.strip||o.geometry.index)return;const P=o.geometry.attributes.position;if(P.count%6)return;
for(let t=0;t<P.count;t+=6)for(const [a,b] of [[0,2],[1,4]]){const dx=P.getX(t+a)-P.getX(t+b),dz=P.getZ(t+a)-P.getZ(t+b);if(dx*dx+dz*dz<36)continue;const A=q(P,t+a),B=q(P,t+b);if(Math.abs(A[0]-B[0])>4&&(A[0]*B[0]<0||Math.min(Math.abs(A[0]),Math.abs(B[0]))<HW[A[1]]-.5)&&Math.max(Math.abs(A[0]),Math.abs(B[0]))>HW[A[1]]+2)O.push([Math.round(A[1]*DS),+A[0].toFixed(1),+B[0].toFixed(1)])}});
return JSON.stringify({n:O.length,L,O:O.slice(0,40)})})()`);
const L = JSON.parse(r).L; let i = 0; for (const s of window.__SM || [...Array(8)].map((_, k) => 100 + k * L / 8)) { window.__view(s, 0, 1.5, s + 40, 0, 1); await shot('b' + (i++)); }
return JSON.stringify({ r: JSON.parse(r), perr: window.__perr, wz: window.__wzWeg });
