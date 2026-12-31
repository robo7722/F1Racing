/* Steckt das Auto im Boden? Stellt das eigene Auto alle 8 m (window.__SCHRITT Punkte zu 2 m) an neun Stellen der Fahrbahnbreite (auch auf Randstein und neben der Bahn) auf und vergleicht
   Reifen und Unterboden mit der höchsten gezeichneten Bodenfläche. Meldet je Strecke Zahl und Orte, an denen der Boden höher liegt als das Bauteil.
   Aufruf: window.__REIHE = ['baku', ...] davor, dann python3 tools/pruefen/probe.py <erste> --script <datei>. Ergebnis je Strecke im Protokoll (HB ...). */
const E = window.__stkEval, out = [];
for (const k of window.__REIHE) {
  try { if (!(window.__OFFEN === k)) { E('window.__noWarm=true'); await window.__build(k); } } catch (e) { console.log('HB ' + k + ' FEHLER ' + String(e).slice(0, 200)); continue; }
  const r = E(`(()=>{const t0=performance.now(),Z=4,G=new Map(),T=[];const nm=[];const sicht=o=>{for(let p=o;p&&p!==trackGroup;p=p.parent)if(p.userData.lod||0)return true;return true;};
  const V=new THREE.Vector3(),nah=new Set();for(let i=0;i<N;i++){const p=trackAt(i*DS,0);for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++)nah.add((Math.floor(p.x/Z)+a)*20000+Math.floor(p.z/Z)+b);}
  trackGroup.updateMatrixWorld(true);trackGroup.traverse(o=>{if(!o.isMesh||o.isInstancedMesh||!o.geometry.attributes.position||!o.visible)return;const m=Array.isArray(o.material)?o.material[0]:o.material;if(!m||m.visible===false||m.transparent||m.colorWrite===false||m.depthWrite===false)return;
   const g=o.geometry,p=g.attributes.position,ix=g.index,n=ix?ix.count:p.count,M=o.matrixWorld,X=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){V.fromBufferAttribute(p,i).applyMatrix4(M);X[3*i]=V.x;X[3*i+1]=V.y;X[3*i+2]=V.z;}
   const id=nm.length;nm.push((m.name||'')+'|'+(m.color?m.color.getHexString():'')+'|'+(o.userData.part||'')+Object.keys(o.userData).slice(0,4)+(m.transparent?'|T':''));
   for(let i=0;i+2<n;i+=3){const a=3*(ix?ix.getX(i):i),b=3*(ix?ix.getX(i+1):i+1),c=3*(ix?ix.getX(i+2):i+2);const ux=X[b]-X[a],uy=X[b+1]-X[a+1],uz=X[b+2]-X[a+2],vx=X[c]-X[a],vy=X[c+1]-X[a+1],vz=X[c+2]-X[a+2],nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;if(Math.abs(ny)<.6*Math.hypot(nx,ny,nz)||Math.abs(ny)<1e-6)continue;
    const x0=Math.floor(Math.min(X[a],X[b],X[c])/Z),x1=Math.floor(Math.max(X[a],X[b],X[c])/Z),z0=Math.floor(Math.min(X[a+2],X[b+2],X[c+2])/Z),z1=Math.floor(Math.max(X[a+2],X[b+2],X[c+2])/Z);if((x1-x0)*(z1-z0)>4e4)continue;let t=-1;
    for(let x=x0;x<=x1;x++)for(let z=z0;z<=z1;z++){const q=x*20000+z;if(!nah.has(q))continue;if(t<0){t=T.length;T.push(X[a],X[a+1],X[a+2],X[b],X[b+1],X[b+2],X[c],X[c+1],X[c+2],id);}let l=G.get(q);if(!l)G.set(q,l=[]);l.push(t);}}});
  const H=(x,z,y0)=>{const l=G.get(Math.floor(x/Z)*20000+Math.floor(z/Z));let h=-1e9,w=-1;if(l)for(const t of l){const d=(T[t+5]-T[t+8])*(T[t]-T[t+6])+(T[t+6]-T[t+3])*(T[t+2]-T[t+8]);if(!d)continue;const a=((T[t+5]-T[t+8])*(x-T[t+6])+(T[t+6]-T[t+3])*(z-T[t+8]))/d,b=((T[t+8]-T[t+2])*(x-T[t+6])+(T[t]-T[t+6])*(z-T[t+8]))/d;if(a<-1e-6||b<-1e-6||a+b>1.000001)continue;const y=a*T[t+1]+b*T[t+4]+(1-a-b)*T[t+7];if(y>h&&y<y0+.9){h=y;w=T[t+9];}}return[h,w];};
  const PT=[[.78,0,1.7],[-.78,0,1.7],[.75,0,-1.7],[-.75,0,-1.7]],alle=cars.splice(0,cars.length,pl);const S0={};for(const k of['x','z','h','d','idx','lat','v','yawR'])S0[k]=pl[k];
  const B={mitte:[0,0,0,0],rand:[0,0,0,0],stein:[0,0,0,0]},L=[],F={},W={};
  const t1=performance.now();for(let i=0;i<N;i+=(window.__SCHRITT||4)){for(const f of[-1.3,-1.04,-.85,-.45,0,.45,.85,1.04,1.3]){const hw=HW[i],lat=Math.abs(f)>1?Math.sign(f)*(hw+(Math.abs(f)>1.2?2.2:.5)):f*hw,p=trackAt(i*DS,lat);if(Math.abs(f)>1&&Math.abs(lat)+1.2>wallAt(i,Math.sign(f)))continue;pl.x=p.x;pl.z=p.z;pl.h=p.h;pl.d=i*DS;pl.idx=p.i;pl.lat=lat;pl.v=30;pl.yawR=0;updateMeshes(0);const g=pl.mesh.g;g.updateMatrix();g.matrixWorld.copy(g.matrix);let mx=-9,wo='';
   for(const q of PT){V.set(...q).applyMatrix4(g.matrixWorld);const[h,w]=H(V.x,V.z,V.y);if(h<-1e8)continue;if(h-V.y>mx){mx=h-V.y;wo=w<0?'':nm[w];}}
   const b=Math.abs(f)>1?B.stein:Math.abs(f)>.8?B.rand:B.mitte;b[0]++;if(mx>.03)b[1]++;if(mx>.07)b[2]++;b[3]=Math.max(b[3],mx);if(mx>.07){L.push([Math.round(i*DS),+lat.toFixed(1),+mx.toFixed(2)]);F[wo]=(F[wo]||0)+1;}}}
  Object.assign(pl,S0);cars.splice(0,cars.length,...alle);
  /* je Ort nur der schlimmste Wert, Orte bis 30 m zusammengefasst */const O=[];for(const l of L){const o=O[O.length-1];if(o&&l[0]-o[1]<30){o[1]=l[0];if(l[2]>o[3]){o[2]=l[1];o[3]=l[2];}}else O.push([l[0],l[0],l[1],l[2]]);}O.sort((a,b)=>b[3]-a[3]);
  return{sek:[Math.round((t1-t0)/1e3),Math.round((performance.now()-t1)/1e3)],B,orte:O.length,top:O.slice(0,8).map(o=>o.join('/')),was:Object.entries(F).sort((a,b)=>b[1]-a[1]).slice(0,4)};})()`);
  for (const q in r.B) r.B[q][3] = +r.B[q][3].toFixed(2);
  console.log('HB ' + k + ' ' + JSON.stringify(r)); out.push({ k, ...r });
}
return out;
