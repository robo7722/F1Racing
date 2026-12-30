const ev=window.__stkEval,W8=t=>new Promise(r=>setTimeout(r,t));const R=[];
for(const d of ['SEN','RIN']){ev(`S.driver='${d}';running=false;1`);window.__DRV0=d;await window.__race(ev(`TRACKS.rbr.name`),'f1');await W8(1500);
ev(`raceState='race';S.cam=2;window.__norender=true;window.__frame(5,33);window.__norender=false;1`);await shot('teile');
const g=ev('pl.mesh.g'),M={};let n=0;g.traverseVisible(o=>{if(!o.isMesh)return;const ms=Array.isArray(o.material)?o.material:[o.material];for(const m of ms){n++;const k=(m.name||m.type.slice(4,12)+(m.color?m.color.getHexString():''))+(m.transparent?' T':'')+(o.castShadow?' S':'');(M[k]||=[]).push((o.name||o.parent.name||'?')+':'+((o.geometry.index||o.geometry.attributes.position).count/3|0))}});
R.push(d+' '+n);for(const k of Object.keys(M).sort((a,b)=>M[b].length-M[a].length))R.push(k+' x'+M[k].length+' '+M[k].slice(0,7).join(' '))}
return R.join('\n')
