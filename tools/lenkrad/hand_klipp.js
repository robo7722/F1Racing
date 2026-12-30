// Gibt Hände und alles, was in ihrer Nähe steckt, als Dreiecke im Autorahmen aus (für hand_klipp.py). Fahrer: window.__HK = ['LEC','f1', [Einschläge]]
const ev = window.__stkEval, W8 = t => new Promise(r => setTimeout(r, t)), [d, ser, ST] = window.__HK, R = { d, L: [] };
if (ev('pl.code') !== d) { ev(`S.rone=true; S.driver='${d}'; running=false; 1`); window.__DRV0 = d; await window.__race(ev(`TRACKS[${JSON.stringify(window.__K)}].name`), ser); await W8(500);
  ev(`raceState='race'; raceTime=20; SG.go=true; document.querySelector('#hud').style.visibility='hidden'; document.querySelector('#controls').style.visibility='hidden'; window.__norender=true; window.__frame(5,33); window.__norender=false; REBUILD=true; 1`); }
for (let i = 0; i < 60 && !ev('pl.mesh ? 1 : 0'); i++) await W8(500);
ev('S.histFx=false; S.cam=2; 1');
for (const st of ST) {
  ev(`{ window.__camFix=null; try{delete pl.steer}catch(e){}; const c=pl,q=trackAt(300,0); c.x=q.x;c.z=q.z;c.h=q.h;c.steer=0;c.sx=c.sz=0;c.yawKick=0;c.idx=q.i;c.sPrev=300;projectCar(c);c.d=300;c.sPrev=300;c.v=0; camH=pl.h; window.__frame(3,33); if(${st}) Object.defineProperty(pl,'steer',{get(){return ${st}},set(){},configurable:true}); window.__norender=true; window.__frame(25,33); window.__norender=false; window.__frame(1,16); 1 }`);
  await shot('hk_' + d + (st ? 'l' : ''));
  R.L.push(ev(`(()=>{ const G=pl.mesh.g||pl.mesh; scene.updateMatrixWorld(true); const inv=G.matrixWorld.clone().invert(), v=new THREE.Vector3(), t=new THREE.Vector3(), s4=new THREE.Vector4(), out={st:${st},H:[[],[]],M:[]};
    const ss=(a,b,x)=>{ x=Math.max(0,Math.min(1,(x-a)/(b-a))); return x*x*(3-2*x); }, nn=new THREE.Vector3();   // wie im Shader (kartFahrer): Stulpe, Ärmel, Anlegen an die Innenwand
    const dick=(o,i,v)=>{ const U=o.material.userData.U,a=o.geometry.attributes; if(!(U.uStyleV&&U.uStyleV.value>.5)) return; const r=a.aReg.getX(i), y=a.aRest.getY(i); nn.fromBufferAttribute(a.normal,i); if(r>2.5){ if(a.aRest.getZ(i)>.5) v.addScaledVector(nn,.0045*ss(.008,.034,y)); } else if(r>.5) v.addScaledVector(nn,-.007*(1-ss(.512,.56,y))); };
    const wandAn=(o,i,t)=>{ const U=o.material.userData.U, O=U.uWandO.value; if(O.w<.5) return; const r=o.geometry.attributes.aReg.getX(i), D=U.uWand.value.image.data, x=t.x+O.x, y=t.y+O.y, z=t.z+O.z, wa=Math.abs(x), c=Math.max(0,Math.min(17,(z-.08)/.04)), q=Math.max(0,Math.min(21,(y-.3)/.02))+(x>0?0:22), c0=Math.min(16,Math.floor(c)), q0=Math.min(42,Math.floor(q)), f=c-c0, h=q-q0, w=(a,b)=>D[b*18+a];
      const lim=.32*((w(c0,q0)*(1-f)+w(c0+1,q0)*f)*(1-h)+(w(c0,q0+1)*(1-f)+w(c0+1,q0+1)*f)*h)/255-.015, g=ss(.14,.24,z); if(wa>lim) t.x-=Math.sign(x)*Math.min(wa-lim-.012*(1-Math.exp((lim-wa)/.012)),.035)*g*(r>2.5?1-ss(.6,1.1,o.geometry.attributes.uv.getX(i)):1); };
    const vis=o=>{ for(let p=o;p;p=p.parent) if(!p.visible) return 0; return 1; }, all=[]; scene.traverse(o=>{ if(o.isMesh&&vis(o)) all.push(o); }); const hm=new Set();
    for(const o of all){ const g=o.geometry,a=g.attributes; if(a.aRest&&o.material.userData.U){ hm.add(o); const B=o.material.userData.U.uBone.value, m=inv.clone().multiply(o.matrixWorld), P=[], K=[]; const X=g.index, rg=g.drawRange, e=Math.min(X.count, rg.start+rg.count);
        for(let i=0;i<a.position.count;i++){ const r=a.aReg.getX(i); if(r<2.5){K.push(-1);P.push(0,0,0);continue;} t.set(0,0,0); let w6=0,w3=0; for(const q of ['getX','getY','getZ','getW']){ const b=a.aBi[q](i),w=a.aBw[q](i); if(!w)continue; if(b>=5)w6+=w; else w3+=w; v.fromBufferAttribute(a.position,i); dick(o,i,v); v.applyMatrix4(B[b]); t.addScaledVector(v,w); } wandAn(o,i,t); t.applyMatrix4(m); P.push(t.x,t.y,t.z); K.push(w6>w3?1:0); }
        const cut=new Set(); for(let i=rg.start;i<e;i+=3){ const A=X.getX(i),b=X.getX(i+1),c=X.getX(i+2); if(K[A]<0||K[b]<0||K[c]<0) continue; const L=out.H[K[A]]; for(const j of [A,b,c]) L.push(+(P[j*3]).toFixed(5),+(P[j*3+1]).toFixed(5),+(P[j*3+2]).toFixed(5)); } }
      else if(a.aLage){ hm.add(o); const m=inv.clone().multiply(o.matrixWorld); const L=[]; const X=g.index; for(let i=0;i<X.count;i++){ v.fromBufferAttribute(a.position,X.getX(i)).applyMatrix4(m); L.push(+v.x.toFixed(5),+v.y.toFixed(5),+v.z.toFixed(5)); } out.H[L[0]>0?1:0]=L; } }
    const bx=out.H.map(L=>{ const b=new THREE.Box3(); for(let i=0;i<L.length;i+=3) b.expandByPoint(v.set(L[i],L[i+1],L[i+2])); return b; });
    for(const o of all){ if(hm.has(o)||o.isInstancedMesh) continue; const g=o.geometry,p=g.attributes.position; if(!p||!p.count||p.count>4e5) continue; if(!g.boundingBox) g.computeBoundingBox(); const m=inv.clone().multiply(o.matrixWorld), bb=g.boundingBox.clone().applyMatrix4(m); if(!bx.some(b=>b.intersectsBox(bb))) continue;
      const X=g.index, n=X?X.count:p.count, L=[], q=[new THREE.Vector3(),new THREE.Vector3(),new THREE.Vector3()], tb=new THREE.Box3(); const mats=[].concat(o.material); if(mats.every(k=>k.visible===false)) continue;
      const rs=g.drawRange.start, re=Math.min(n,rs+g.drawRange.count); for(let i=rs;i+2<re;i+=3){ for(let k=0;k<3;k++) q[k].fromBufferAttribute(p,X?X.getX(i+k):i+k).applyMatrix4(m); tb.setFromPoints(q); if(bx.some(b=>b.intersectsBox(tb))) for(const u of q) L.push(+u.x.toFixed(5),+u.y.toFixed(5),+u.z.toFixed(5)); }
      if(L.length) out.M.push({n:o.name||'',mat:mats[0].name||'',par:o.parent&&o.parent.name||'',id:o.id,T:L}); }
    return out; })()`));
}
return JSON.stringify(R);
