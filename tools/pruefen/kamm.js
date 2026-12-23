const ev = window.__stkEval, KEY = window.__K; ev(`window.__wxForce='heavy'; window.__noWarm=true; S.sound=false; S.music=false; 1`); await window.__race(window.__build(KEY), 'f1'); await new Promise(r => setTimeout(r, 700));
ev(`raceState='race'; raceTime=20; SG.go=true; document.querySelector('#hud').style.visibility='hidden'; document.querySelector('#controls').style.visibility='hidden'; S.cam=0; window.__norender=true; window.__frame(5,33); window.__norender=false; 1`);
window.__view(300, 0, 1.2, 360, -25, 6); await shot(KEY + '_kamm0');
const r = ev(`(() => { const o = []; trackGroup.traverse(q => { if (!q.isMesh) return; const m = q.material; const k = m.customProgramCacheKey ? String(m.customProgramCacheKey()) : ''; if (k.startsWith('fernbaum')) { o.push(['fern', m.fog, WX.nofog.includes(m), m.color.getHexString()]); q.visible = false; } }); return [o, camera.far, scene.fog.far]; })()`);
await shot(KEY + '_kamm1'); return JSON.stringify(r);
