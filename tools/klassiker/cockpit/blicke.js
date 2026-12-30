// Cockpitblicke je Klassiker; window.__D = Fahrerliste, window.__O = Vorsilbe, window.__VOR = Code vor dem Bild
const ev = window.__stkEval, W8 = t => new Promise(r => setTimeout(r, t)), R = {};
for (const d of (window.__D || ['RIN'])) {
  if (ev('pl.code') !== d) { ev(`S.driver='${d}'; running=false; 1`); window.__DRV0 = d; await window.__race(ev(`TRACKS[${JSON.stringify(window.__K)}].name`), 'f1'); await W8(500);
    ev(`raceState='race'; raceTime=20; SG.go=true; document.querySelector('#hud').style.visibility='hidden'; document.querySelector('#controls').style.visibility='hidden'; window.__norender=true; window.__frame(5,33); window.__norender=false; REBUILD=true; 1`); }
  [...document.querySelectorAll('body *')].filter(e=>/^QC-Bot/.test((e.textContent||'').trim())&&e.children.length<4).forEach(e=>e.style.visibility='hidden');
  for (let i = 0; i < 60 && !ev('pl.mesh && pl.mesh.lodG && pl.mesh.lodG.length'); i++) await W8(500);
  const put = (s, st) => ev(`{ window.__camFix=null; try{delete pl.steer}catch(e){}; const c=pl,q=trackAt(${s},0); c.x=q.x;c.z=q.z;c.h=q.h;c.steer=0;c.sx=c.sz=0;c.yawKick=0;c.idx=q.i;c.sPrev=modL(${s});projectCar(c);c.d=modL(${s});c.sPrev=modL(${s});c.stuckT=0;c.wrongT=0;c.v=40; camH=pl.h; cars.filter(c=>c!==pl).forEach((c,k)=>{const s=${s}+70+k*14,q=trackAt(s,k%2?3:-3);c.x=q.x;c.z=q.z;c.h=q.h;c.idx=q.i;c.d=modL(s);}); if(${st}) Object.defineProperty(pl,'steer',{get(){return ${st}},set(){},configurable:true}); window.__frame(4,16); 1 }`);
  ev('S.histFx=false; S.cam=2; 1'); if (window.__VOR) R[d + '_v'] = ev(window.__VOR);
  const O = (window.__O || 'alt') + '_' + d;
  put(300, 0); await shot(O + '_a'); if (window.__NACH) R[d + '_n'] = ev(window.__NACH); if (!window.__KURZ) { put(300, .8); await shot(O + '_l'); }
  put(300, 0); ev('S.histFx=true; 1'); if (!window.__KURZ) await shot(O + '_f'); ev('S.histFx=false; 1');
  R[d] = ev('pl.code + " " + pl.mesh.lodG.length');
}
return JSON.stringify(R);
