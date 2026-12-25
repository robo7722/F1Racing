// Dauerbetrieb: Rennen starten, Autos und Anzeige aus dem Weg, danach nur noch Kamera setzen (blick.js)
const ev = window.__stkEval; ev(`window.__wxForce='${window.__WX || 'dry'}'; window.__noWarm=true; S.sound=false; S.music=false; ${window.__DRV0 ? "S.driver='" + window.__DRV0 + "';" : ''} 1`);
[...document.querySelectorAll('body *')].filter(e=>/^QC-Bot/.test((e.textContent||'').trim())&&e.children.length<4).forEach(e=>e.style.visibility='hidden');
await window.__race(ev(`TRACKS[${JSON.stringify(window.__K)}].name`), window.__SER0 || 'f1'); await new Promise(r => setTimeout(r, 700));
ev(`raceState='race'; raceTime=20; SG.go=true; document.querySelector('#hud').style.visibility='hidden'; document.querySelector('#controls').style.visibility='hidden'; S.cam=0; window.__norender=true; window.__frame(5,33); window.__norender=false; 1`);
ev('REBUILD = true'); return 'gestartet';
