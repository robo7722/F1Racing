// Cockpitbilder in einer offenen Strecke: F1DRV=RUS F1SER=f1 bash haupt_auf.sh <strecke> <port>, dann dauer.sh js <strecke> tools/pruefen/cockpit.js (Kopie, wird danach geloescht); je Fahrer neu öffnen
await 0; const ev=window.__stkEval;
window.__put=(s,st=0)=>ev(`{ S.cam=2; window.__camFix=null; const put=(c,s,lat)=>{const q=trackAt(s,lat); c.x=q.x;c.z=q.z;c.h=q.h;c.steer=0;c.sx=c.sz=0;c.yawKick=0;c.idx=q.i;c.sPrev=modL(s);projectCar(c);c.d=modL(s);c.sPrev=modL(s);c.stuckT=0;c.wrongT=0;c.v=40;}; put(pl,${s},0); camH=pl.h; cars.filter(c=>c!==pl).forEach((c,k)=>put(c,${s}+(k<3?22+k*15:-(30+(k-3)*12)),(k%2?1:-1)*2.4)); } window.__norender=true; window.__frame(20,33); window.__norender=false; window.__frame(3,33); 1`);
document.querySelectorAll('*').forEach(e=>{ if (!/HTML|BODY|SCRIPT|STYLE/.test(e.tagName) && e.textContent.length<150 && !e.querySelector('canvas') && /QC-Bot/.test(e.textContent)) e.style.display='none'; });
ev(`window.__plAI=true; profBot=buildProfile(45.5*WX.grip,VTOP,44*WX.brk,KR); 1`);
const T=window.__DRV0+window.__SER0;
for(const s of (window.__SS||[258,1600,520])){ window.__put(s); await shot('t_'+T+'_'+s); }
ev(`{const p0=armsTick; window.__stF=1; const o=pl; Object.defineProperty(o,'steer',{get(){return .8},set(){},configurable:true}); } window.__frame(3,33); 1`); await shot('t_'+T+'_lenk');
return ev(`(()=>{const g=pl.mesh.halo.geometry,p=g.attributes.position,b={};for(let i=0;i<p.count;i++){const k=Math.round(p.getZ(i)*20)/20;const q=b[k]||(b[k]=[9,-9,0]);q[0]=Math.min(q[0],p.getY(i));q[1]=Math.max(q[1],p.getY(i));q[2]=Math.max(q[2],Math.abs(p.getX(i)));}return pl.code+JSON.stringify(b,(k,v)=>typeof v==="number"?+v.toFixed(2):v)})()`);
