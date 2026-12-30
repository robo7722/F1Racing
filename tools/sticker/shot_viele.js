#!/usr/bin/env node
/* Wie shot.js, aber viele Autos in EINEM Spielstart (Start rund 90 s, danach je Auto wenige Sekunden):
   node tools/sticker/shot_viele.js MER,FER,MCL <Vorsilbe> top,verf,tv     -> <Vorsilbe><Kürzel>_<Ansicht>.png
   Zusätzliche Ansichten: verf = Verfolgerkamera (schräg von hinten oben), vorn = schräg von vorn oben, pod/podR = Seitenkasten von oben.
   SHOT_S=2 doppelte Auflösung, SHOT_B/SHOT_H Bildgröße, SHOT_Q wie bei shot.js. */
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const ROOT = path.resolve(__dirname, '../..'); const [keysA, out, views = 'L,R'] = process.argv.slice(2);

const V = { L: [[30, 0.9, 0.35], [0, 0.55, 0.35], 6], Lf: [[14, 1.0, 1.9], [0, 0.45, 1.9], 5], Lm: [[14, 1.1, 0.2], [0, 0.6, 0.2], 5], Lr: [[14, 1.1, -1.5], [0, 0.65, -1.5], 5],
  top: [[0.01, 24, 0.3], [0, 0.5, 0.3], 8], f34: [[9, 3, 12], [0, 0.5, 0.5], 14], r34: [[9, 3, -12], [0, 0.5, -0.3], 14] };
Object.assign(V, { rad: [[6, 0.5, 1.6], [0, 0.36, 1.7], 10], radh: [[6, 0.5, -1.7], [0, 0.36, -1.6], 10], radR: [[-6, 0.5, 1.6], [0, 0.36, 1.7], 10], sp1: [[1.5, 1.9, -0.6], [0.3, 0.95, -2.0], 22], sp2: [[-0.35, 1.0, -5], [-0.35, 0.85, -2.1], 16], sp3: [[4, 1.15, -2.0], [0, 0.95, -1.95], 12], hk: [[1.6, 2.2, -3.6], [0.2, 0.95, -1.9], 22], kr: [[0.4, 1.6, 2.2], [0, 1.15, 0], 14], hs: [[0.8, 1.7, -3.4], [0.2, 1.1, -1.2], 16], F: [[0, 1.0, 30], [0, 0.6, 0], 5], B: [[0, 1.0, -30], [0, 0.6, 0], 5], f34n: [[4, 1.6, 6], [0.3, 0.6, 1.2], 22], r34n: [[4, 1.6, -6], [0.3, 0.6, -1.4], 22] });
Object.assign(V, { halo: [[1.3, 1.35, 1.6], [0, 0.75, 0.6], 26], haloR: [[-1.3, 1.35, 1.6], [0, 0.75, 0.6], 26] });   // Halo und Halo-Fuß nah (schräg von vorn)
Object.assign(V, { kL: [[9, 0.5, 0], [0, 0.3, 0], 9], kR: [[-9, 0.5, 0], [0, 0.3, 0], 9], kF: [[0, 1.2, 9], [0, 0.3, 0], 9], kB: [[0, 1.2, -9], [0, 0.3, 0], 9], kT: [[0.01, 9, 0], [0, 0.3, 0], 11], kF34: [[5, 2.5, 7], [0, 0.3, 0], 9], kB34: [[-5, 2.5, -7], [0, 0.3, 0], 9] });   // Karts (kleiner)
for (const k of ['L', 'Lf', 'Lm', 'Lr', 'f34', 'r34']) V[k.replace('L', 'R').replace(/^([fr])34$/, '$134R')] = [[-V[k][0][0], V[k][0][1], V[k][0][2]], V[k][1], V[k][2]];
Object.assign(V, { verf: [[0.01, 3.4, -6.5], [0, 0.6, -0.2], 34], vorn: [[2.2, 4.2, 5.5], [0, 0.5, 0.4], 34], pod: [[3.2, 3.0, -1.8], [0.45, 0.65, 0.0], 30], podR: [[-3.2, 3.0, -1.8], [-0.45, 0.65, 0.0], 30] });
const MIME = { html: 'text/html', js: 'text/javascript', json: 'application/json', png: 'image/png', jpg: 'image/jpeg', bin: 'application/octet-stream', mp3: 'audio/mpeg', webmanifest: 'application/manifest+json', svg: 'image/svg+xml' };
// Höchstens zwei Aufnahmen gleichzeitig (jede braucht viel Rechenzeit): Platz in /tmp/f1shot-slots belegen, sonst warten
const SLOTS = '/tmp/f1shot-slots'; let slot = null;
async function takeSlot() { fs.mkdirSync(SLOTS, { recursive: true });
  for (;;) { for (let i = 0; i < 2; i++) { const f = path.join(SLOTS, 's' + i);
      try { fs.writeFileSync(f, String(process.pid), { flag: 'wx' }); slot = f; return; } catch (e) { try { process.kill(+fs.readFileSync(f, 'utf8'), 0); } catch (e2) { try { fs.unlinkSync(f); } catch (e3) {} } } }
    await new Promise(r => setTimeout(r, 4000)); } }
const freeSlot = () => { if (slot) { try { fs.unlinkSync(slot); } catch (e) {} slot = null; } };
process.on('exit', freeSlot); process.on('SIGTERM', () => process.exit(1)); process.on('SIGINT', () => process.exit(1));
(async () => {
  await takeSlot();
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: +(process.env.SHOT_B || 1280), height: +(process.env.SHOT_H || 640) }, deviceScaleFactor: +(process.env.SHOT_S || 1) });
  p.setDefaultTimeout(240000);   // Aufnahmen brauchen unter Last lange
  p.on('pageerror', e => console.log('SEITENFEHLER', String(e).slice(0, 500)));
  p.on('console', m => { const t = m.text(); if (/THREE\.WebGLProgram|shader error|ERROR:/i.test(t)) console.log('SHADER', t.slice(0, 1500)); });
  await p.route('http://f1.test/**', async r => {
    let f = decodeURIComponent(new URL(r.request().url()).pathname); if (f === '/') f = '/index.html'; const full = path.join(ROOT, f);
    if (!full.startsWith(ROOT) || !fs.existsSync(full) || f === '/sw.js') return r.fulfill({ status: 404, body: '' });
    let body = fs.readFileSync(full);
    if (f === '/index.html') { let s = body.toString('utf8');
      const a = 'cam.setViewOffset(W2, H2, SHOW.ox * W2, SHOW.oy * H2, W2, H2); cam.updateProjectionMatrix();', c = 'const SHOW = {';
      if (!s.includes(a) || !s.includes(c)) console.log('WARNUNG: Einhängepunkte in index.html nicht gefunden');
      s = s.replace(a, a + ' if (window.__shotCam) { const q = window.__shotCam; cam.position.set(...q.p).applyMatrix4(SHOW.stage.matrixWorld); cam.clearViewOffset(); cam.fov = q.fov; cam.updateProjectionMatrix(); cam.lookAt(new THREE.Vector3(...q.t).applyMatrix4(SHOW.stage.matrixWorld)); }')
        .replace(c, 'window.__stkEval = q => eval(q); ' + c); body = s; }
    await r.fulfill({ body, contentType: MIME[f.split('.').pop()] || 'application/octet-stream' });
  });
  await p.goto('http://f1.test/index.html' + (process.env.SHOT_Q || ''), { waitUntil: 'load', timeout: 180000 });   // SHOT_Q z. B. ?nobake (alte Lack-Projektion zum Vergleich)
  for (const key of keysA.split(',')) { const cfg = JSON.parse(fs.readFileSync(path.join(__dirname, key + '.json'), 'utf8'));
  const ser = cfg.kind, team = cfg.team || key, drv = cfg.driver || '';
  const cmd = `setSeries(${JSON.stringify(ser)}, true); S.team = ${JSON.stringify(team)}; ${drv ? 'S.driver = ' + JSON.stringify(drv) + ';' : 'S.driver = (ALL.find(c => c.team === ' + JSON.stringify(team) + ') || {}).code || S.driver;'} SHOW.team = null; showroomTeam(${JSON.stringify(team)}); SHOW.cars.map(m => m.code + ':' + m.g.visible).join(',')`;
  let ok = null;
  for (let i = 0; i < 90 && ok === null; i++) { await p.waitForTimeout(2000); ok = await p.evaluate(c => { try { return window.__stkEval ? String(window.__stkEval(c)) : null; } catch (e) { return null; } }, cmd); }
  console.log('Showroom:', ok);
  await p.addStyleTag({ content: '#menu{visibility:hidden!important}' });
  // warten, bis Aufkleberbogen und Logo geladen sind (unter Last dauert das) – sonst zeigt die erste Aufnahme das Auto ohne Aufkleber
  for (let i = 0; i < (/nobake/.test(process.env.SHOT_Q || '') ? 60 : 1); i++) { const rdy = await p.evaluate(k => { try { return window.__stkEval(`(() => { const u = DECAL_TEX[${JSON.stringify(k)}]; return !hasDecal(${JSON.stringify(k)}) || (!!u && (!SHEETS[${JSON.stringify(k)}] || u.uSheetOn.value > 0.5) && (!DECALS[${JSON.stringify(k)}] || u.uDecalOn.value > 0.5)); })()`); } catch (e) { return false; } }, key); if (rdy) break; await p.waitForTimeout(2000); }
  await p.waitForTimeout(3000);
  for (const k of views.split(',')) { if (!V[k]) { console.log('unbekannte Ansicht', k); continue; }
    const [mp, mt, fov] = V[k];   // Modell (x quer, y hoch, z vorn) -> Bühne (-z, y, x)
    await p.evaluate(c => { window.__shotCam = c; }, { p: [-mp[2], mp[1], mp[0]], t: [-mt[2], mt[1], mt[0]], fov }); await p.waitForTimeout(1800);
    await p.screenshot({ path: out + key + '_' + k + '.png' }); console.log('->', out + key + '_' + k + '.png'); }
  }
  await b.close();
})();
