const ev = window.__stkEval, KEY = window.__K, W = window.__W;
ev(`window.__wxForce='${W}'; window.__noWarm=true; S.sound=false; S.music=false; 1`); await window.__race(window.__build(KEY), 'f1'); await new Promise(r => setTimeout(r, 900));
ev(`raceState='race'; raceTime=20; SG.go=true; document.querySelector('#hud').style.visibility='hidden'; document.querySelector('#controls').style.visibility='hidden'; S.cam=0; window.__norender=true; window.__frame(5,33); window.__norender=false; 1`);
let n = 0; const kr = ev('[270,300,330,360].map(s=>{const a=trackAt(s,0),b=trackAt(s,5);return [s,+a.x.toFixed(1),+a.z.toFixed(1),+b.x.toFixed(1),+b.z.toFixed(1)]})');
for (const [s, l, h, s2, l2, h2] of [[290, 0, 1.6, 325, 9, 0], [290, 0, 1.6, 325, -9, 0], [315, 0, 2.2, 335, 12, 0], [315, 0, 2.2, 335, -12, 0], [345, 0, 2.2, 365, 12, 0], [345, 0, 2.2, 365, -12, 0]]) { window.__view(s, l, h, s2, l2, h2); ev('window.__frame(4,16)'); await shot(KEY + '_in' + W + n++); }
return JSON.stringify(kr);
