// Windschatten-Bild (intro_f2a): __SZENEN__ ersetzen durch [["b",900,-1,17,-0.6,[-7,2.2,3.2,9,-0.8,0.6,44]]], dann probe.py monza --race --ser f2 --gfx ultra --size 1464,840 --script <datei>. Ausschnitt 270,118 bis 1310,638.
const E = window.__stkEval, raf = window.requestAnimationFrame, qc = window.__qcF; await shot('warm');
window.requestAnimationFrame = () => 0; window.__qcF = null; await new Promise(r => setTimeout(r, 1200));
const out = { bilder: {}, info: {} };
try {
  E('REBUILD=false;running=true;paused=false;SG.on=false;SG.armed=true;lightsT=99;window.__plAI=true;profBot=buildProfile(45.5,VTOP,44,KR);1');
  const L = E('N') * 2, pl = E('pl'), cs = E('cars').filter(c => c !== pl); { const w = cs.findIndex(c => c.team === E('SER=="f1"?"FER":"x"') || (c.team && c.team.code === 'FER') || c.code === 'LEC'); if (w > 0) cs.unshift(cs.splice(w, 1)[0]); } E('S').cam = 0; let t = performance.now() + 1e4; E('tick')(t, true);
  for (let k = 0; k < 60 * 6; k++) E('step')(1 / 60);
  out.info = { n: cs.length, keys: Object.keys(pl).slice(0, 60).join() };
  const C = __SZENEN__, cv = E('renderer').domElement;
  for (const [nam, d, off, vor, ol, cam] of C) {
    const v = window.__v ?? 62, setz = (c, q, l) => { const g = (((d + q) % L) + L) % L, a = E('trackAt')(g, l); Object.assign(c, { d: g, lat: l, x: a.x, z: a.z, h: a.h, idx: a.i, v, yawR: 0, steer: 0, yawKick: 0, sx: 0, sz: 0, latV: 0 }); };
    const stell = () => { setz(pl, 0, off); cs.forEach((c, i) => setz(c, i ? 400 + i * 30 : vor, i ? 0 : ol)); };
    E('scene').traverse(o => { if (o.isSprite && Math.abs(o.position.y - 2) < .01) o.material.visible = false; }); stell(); for (let i = 0; i < 20; i++) E('updateMeshes')(1 / 30);
    const A = (q, l, h) => { const a = window.__tAt((((d + q) % L) + L) % L, l); return [a[0], a[1] + h, a[2]]; };
    window.__camFix = { p: A(cam[0], cam[1], cam[2]), t: A(cam[3], cam[4], cam[5]), fov: cam[6] };
    if (window.__wk !== 0) { stell(); const W = E('WAKE'); W.host = cs[0].mesh.g; W.host.add(W.m); W.m.visible = true; E('wakeTick=()=>{};1'); W.a = 1; W.mat.opacity = 1; W.mat.color.setRGB(5, 5.6, 6.2); }
    for (let j = 0; j < 4; j++) { stell(); t += 2; E('tick')(t, true); } out.info[nam] = [E('WAKE').m.visible, E('WAKE').mat.opacity]; out.bilder[nam] = cv.toDataURL('image/jpeg', .92);
  }
} catch (e) { out.fehler = String(e && e.stack || e).slice(0, 600); }
finally { window.requestAnimationFrame = raf; window.__qcF = qc; }
return out;
