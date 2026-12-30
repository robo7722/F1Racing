// Gibt die Innenflächen des Cockpits (ohne Lenkrad und Fahrer) im Autorahmen aus: für hand_wand.py. Fahrer: window.__HW = [['LEC','f1'], …]
const ev = window.__stkEval, W8 = t => new Promise(r => setTimeout(r, t)), R = [];
for (const [d, ser] of window.__HW) {
  if (ev('pl.code') !== d) { ev(`S.rone=true; S.driver='${d}'; running=false; 1`); window.__DRV0 = d; await window.__race(ev(`TRACKS[${JSON.stringify(window.__K)}].name`), ser); await W8(500);
    ev(`raceState='race'; raceTime=20; SG.go=true; window.__norender=true; window.__frame(5,33); window.__norender=false; REBUILD=true; 1`); }
  for (let i = 0; i < 60 && !ev('pl.mesh ? 1 : 0'); i++) await W8(500);
  ev('S.histFx=false; S.cam=2; camH=pl.h; pl.steer=0; window.__frame(3,33); 1'); await shot('hw_' + d);
  R.push(ev(`(()=>{ const G=pl.mesh.g||pl.mesh; scene.updateMatrixWorld(true); const inv=G.matrixWorld.clone().invert(), out={d:pl.code,M:[]};
    const vis=o=>{ for(let p=o;p;p=p.parent) if(!p.visible||p===pl.mesh.swSpin) return 0; for(let p=o;p;p=p.parent) if(p===G) return 1; return 0; };
    const lo=[-.36,.24,.02], hi=[.36,.80,.84], q=[new THREE.Vector3(),new THREE.Vector3(),new THREE.Vector3()];
    scene.traverse(o=>{ if(!o.isMesh||o.isInstancedMesh||!vis(o)) return; const g=o.geometry,p=g.attributes.position; if(!p||g.attributes.aRest||g.attributes.aLage) return; const mt=[].concat(o.material)[0]; if(mt.transparent&&mt.opacity<.6) return;
      const m=inv.clone().multiply(o.matrixWorld), X=g.index, n=X?X.count:p.count, L=[], rs=g.drawRange.start, re=Math.min(n,rs+g.drawRange.count);
      for(let i=rs;i+2<re;i+=3){ let ok=1; for(let k=0;k<3;k++) q[k].fromBufferAttribute(p,X?X.getX(i+k):i+k).applyMatrix4(m); for(const a of [0,1,2]){ const c=['x','y','z'][a]; if(Math.min(q[0][c],q[1][c],q[2][c])>hi[a]||Math.max(q[0][c],q[1][c],q[2][c])<lo[a]) ok=0; } if(ok) for(const u of q) L.push(+u.x.toFixed(4),+u.y.toFixed(4),+u.z.toFixed(4)); }
      if(L.length) out.M.push({n:o.name||mt.name||String(o.id),T:L}); });
    return out; })()`));
}
return JSON.stringify(R);
