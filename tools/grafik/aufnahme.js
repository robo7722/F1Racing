// Bestandsaufnahme Grafik + Leistung aus dem echten Spiel: Bilder UND Messwerte in einem Lauf (Vorher/Nachher-Vergleiche, Entwürfe zur Abnahme).
//   node tools/grafik/aufnahme.js <Strecke> <dry|light|heavy> <Ausgabeordner> [Ansicht ...] [Schalter]
//   Ansicht:  s,kamera            eigenes Auto fährt (KI) bei Streckenmeter s; Kamera 0 Verfolger, 1 hoch hinten, 2 Helm, 3 TV
//             fix:s:quer:höhe:s2:quer2:höhe2[:basis]   Standbild, feste Kamera an s mit Blick auf s2 (Autos stehen ab basis+14 bzw. s+14) – ohne Tempo-Unschärfe
//   Schalter: --gfx high|ultra|low   --size 1280,720   --dpr 1   --handy (Touch-Gerät: Pixelbudget 1,1 MP, 2× MSAA)   --ser f1|f2|kart
//             --pre "<js>"      Code vor dem Rennstart (im Modul-Bereich von index.html), z. B. Testschalter setzen
//             --nach "<js>"     Code nach dem Rennstart (Strecke steht), vor den Bildern
//             --name präfix     Dateinamen-Vorsatz (Standard: strecke_wetter)
//             --mess            je Fahr-Ansicht Zeichenaufrufe/Dreiecke messen (aufgeteilt Welt/Auto/Schatten/Nachbearbeitung) und einmal den Bestand an Texturen, Puffern, Shadern
//             --hud             HUD im Bild lassen (Standard: ausgeblendet)
//             --frames 40       Spielbilder Vorlauf je Fahr-Ansicht
//             --seed 7          fester Zufall (Standard 7): Bäume, Wolken, Zuschauer sind in jedem Lauf gleich; --seed 0 = echter Zufall wie im Spiel
//             --ab "A=<js>|B=<js>"   je Ansicht zusätzlich dieselbe eingefrorene Szene in mehreren Fassungen zeichnen (Spiel angehalten, nur der Code
//                               der Fassung wird ausgeführt, dann 8× gezeichnet): Dateien …_A.png, …_B.png mit eigenen Messwerten – für Vorher/Nachher
//                               ohne Unterschiede durch Wolken, Gegner oder Zeit. Leerer Code = unverändert, z. B. --ab "vorher=|nachher=window.__x=1"
//   Ergebnis: PNG je Ansicht und <präfix>.json mit allen Messwerten. Zeiten im Testbrowser (Software-Grafik) sind nur grobe Hinweise;
//   Aufrufe, Dreiecke, Texturspeicher, Puffergrößen und Shader-Zahl sind verlässlich (siehe docs/LEISTUNG-ANLEITUNG.md).
const { spiel } = require('../textur/spiel.js'); const fs = require('fs'); const path = require('path');
const BESTAND = `(() => { const R = renderer, I = R.info, seen = new Set(); let tb = 0; const big = [];
  const fmt = t => (t.isCompressedTexture ? 'komprimiert' : t.isCanvasTexture ? 'Leinwand' : t.isDataTexture ? 'Daten' : t.isRenderTargetTexture ? 'Puffer' : 'Bild');
  const addT = (t, wo) => { if (!t || seen.has(t)) return; seen.add(t); const im = t.image, w = im && (im.width || im.videoWidth), h = im && (im.height || im.videoHeight); if (!w) return;
    const by = w * h * 4 * (t.generateMipmaps !== false && t.minFilter !== THREE.LinearFilter && t.minFilter !== THREE.NearestFilter ? 1.33 : 1); tb += by;
    big.push([+(by / 1048576).toFixed(1), w + 'x' + h, fmt(t), (t.name || (im.src || '').split('/').pop() || wo || '').slice(0, 48), 'aniso' + t.anisotropy]); };
  scene.traverse(o => { if (!o.material) return; for (const m of [].concat(o.material)) for (const k in m) { const v = m[k]; if (v && v.isTexture) addT(v, (m.name || o.name || m.type) + '.' + k); } });
  big.sort((a, b) => b[0] - a[0]);
  const mats = new Set(), types = {}; let meshes = 0, inst = 0, transp = 0, dbl = 0; scene.traverse(o => { if (!o.isMesh) return; meshes++; if (o.isInstancedMesh) inst++; for (const m of [].concat(o.material)) { if (mats.has(m)) continue; mats.add(m); types[m.type] = (types[m.type] || 0) + 1; if (m.transparent) transp++; if (m.side === THREE.DoubleSide) dbl++; } });
  const rt = composer ? composer.renderTarget1 : null, sz = R.getDrawingBufferSize(new THREE.Vector2());
  return { gfx: S.gfx, isTouch, dpr: devicePixelRatio, fenster: innerWidth + 'x' + innerHeight, pixelverhaeltnis: +R.getPixelRatio().toFixed(3), zeichenpuffer: sz.x + 'x' + sz.y, megapixel: +(sz.x * sz.y / 1e6).toFixed(2),
    composer: rt ? { groesse: rt.width + 'x' + rt.height, typ: rt.texture.type === THREE.HalfFloatType ? 'HalfFloat (RGBA16F)' : String(rt.texture.type), msaa: rt.samples, tiefentextur: !!rt.depthTexture, durchgaenge: composer.passes.map(p => p.constructor.name + (p.enabled === false ? ' (aus)' : '')) } : null,
    bloom: bloomPass ? { stufen: bloomPass.levels, massstab: bloomPass.scale, groessen: bloomPass.down.map(d => d.width + 'x' + d.height) } : null,
    schatten: { an: R.shadowMap.enabled, karte: sun.shadow.mapSize.x, typ: R.shadowMap.type },
    programme: I.programs.length, gpuTexturen: I.memory.textures, gpuGeometrien: I.memory.geometries,
    szene: { netze: meshes, instanzNetze: inst, materialien: mats.size, materialTypen: types, durchsichtig: transp, beidseitig: dbl },
    texturen: { anzahl: seen.size, geschaetztMB: Math.round(tb / 1048576), groesste: big.slice(0, 40) } }; })()`;
(async () => {
  const a = process.argv.slice(2), flag = n => { const i = a.indexOf('--' + n); if (i < 0) return null; const v = a[i + 1]; a.splice(i, 2); return v; }, sw = n => { const i = a.indexOf('--' + n); if (i < 0) return false; a.splice(i, 1); return true; };
  const hud = sw('hud'), mess = sw('mess'), handy = sw('handy'); const ab = (flag('ab') || '').split('|').filter(Boolean).map(q => { const i = q.indexOf('='); return [q.slice(0, i), q.slice(i + 1)]; });
  const gfx = flag('gfx') || 'high', size = (flag('size') || (handy ? '915,412' : '1280,720')).split(',').map(Number), dpr = +(flag('dpr') || (handy ? 3 : 1)), pre = flag('pre') || '', nach = flag('nach') || '', frames = +(flag('frames') || 40), ser = flag('ser') || '', nameF = flag('name'), seed = +(flag('seed') ?? 7);
  const [trk = 'Monza', wx = 'dry', out = 'grafik-bilder', ...views] = a; fs.mkdirSync(out, { recursive: true });
  const name = nameF || `${trk.toLowerCase().replace(/[^a-z0-9]+/g, '')}_${wx}`, res = { strecke: trk, wetter: wx, gfx, fenster: size.join('x'), dpr, handy, ansichten: [] };
  const { b, p, ev } = await spiel({ w: size[0], h: size[1], dpr, handy, seed, query: '?qc=none' });
  await p.waitForFunction(() => typeof window.__race === 'function', null, { timeout: 300000 }); await p.waitForTimeout(1200);
  const T0 = Date.now(), T = () => ((Date.now() - T0) / 1000).toFixed(0) + ' s';
  await ev(`if (S.gfx !== ${JSON.stringify(gfx)}) { S.gfx = ${JSON.stringify(gfx)}; applyGfx(); } window.__wxForce = ${JSON.stringify(wx)}; window.__noWarm = true; S.sound = false; S.music = false; if (window.__reseed) { const bt0 = buildTrack; buildTrack = function (...q) { window.__reseed(); return bt0.apply(this, q); }; }   /* fester Zufall: unmittelbar vor dem Streckenbau neu starten – davor ruft das Menü je nach Laufzeit unterschiedlich oft Math.random auf */
    ${pre}; 1`);
  const ok = await p.evaluate(([t, s]) => window.__race(t, s || undefined), [trk, ser]); console.log(T(), 'Rennen läuft:', ok);
  await p.evaluate(() => [...document.querySelectorAll('div')].filter(d => d.textContent.trim().startsWith('QC-Bot') && d.children.length < 4).forEach(d => d.style.display = 'none'));
  await ev(`raceState = 'race'; raceTime = 20; SG.go = true; window.__plAI = true; profBot = buildProfile(45.5 * WX.grip, VTOP, 44 * WX.brk, KR); document.querySelector('#lights').classList.add('hidden'); document.querySelector('#sgHint').classList.add('hidden'); ${hud ? '' : "document.body.classList.add('ptNoHud'); document.querySelector('#hud').style.visibility = 'hidden'; document.querySelector('#controls').style.display = 'none';"} ${nach}; 1`);
  const MESS = `(() => { const R = renderer, I = R.info.render, gl = R.getContext(), px = new Uint8Array(4), oR = R.render, oS = R.shadowMap.render; let log = [];
    R.render = function (sc, cam) { const c0 = I.calls, t0 = I.triangles, e = { k: sc === scene ? (cam.layers.mask === 64 ? 'auto' : 'welt') : 'nachbearbeitung' }; oR.call(this, sc, cam); e.calls = I.calls - c0; e.tris = I.triangles - t0; log.push(e); };
    R.shadowMap.render = function (...q) { const c0 = I.calls, t0 = I.triangles; oS.apply(this, q); log.push({ k: 'schatten', calls: I.calls - c0, tris: I.triangles - t0 }); };
    R.info.autoReset = false; I.calls = I.triangles = 0; const out = {};
    try { (composer ? composer.render(0) : renderPlain()); R.setRenderTarget(null); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); } finally { R.render = oR; R.shadowMap.render = oS; R.info.autoReset = true; }
    out.aufrufe = I.calls; out.dreiecke = I.triangles; for (const e of log) { const q = out[e.k] || (out[e.k] = { aufrufe: 0, dreiecke: 0 }); q.aufrufe += e.calls; q.dreiecke += e.tris; }
    if (out.welt && out.schatten) { out.welt.aufrufe -= out.schatten.aufrufe; out.welt.dreiecke -= out.schatten.dreiecke; }
    let best = 1e9; for (let r = 0; r < 3; r++) { const t1 = performance.now(); (composer ? composer.render(0) : renderPlain()); R.setRenderTarget(null); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); best = Math.min(best, performance.now() - t1); } out.msSoftware = +best.toFixed(1);
    out.programme = R.info.programs.length; return out; })()`;
  const fassungen = async (f, eintrag) => { if (!ab.length) return; eintrag.fassungen = {};
    for (const [n, js] of ab) { await ev(`REBUILD = true; ${js}; for (let i = 0; i < 8; i++) (composer ? composer.render(0) : renderPlain()); 1`); await p.waitForTimeout(250);   /* REBUILD hält den ganzen Spieltakt an (auch Kamera, Sichtfeld, Detailstufen, Zeit im Bild-Shader) – nur so sind zwei Fassungen pixelgleich vergleichbar */
      const fa = f.replace('.png', '_' + n + '.png'); await p.screenshot({ path: fa }); eintrag.fassungen[n] = { bild: path.basename(fa), ...(mess ? { mess: await ev(MESS) } : {}) }; console.log(T(), fa, mess ? JSON.stringify(eintrag.fassungen[n].mess) : ''); }
    await ev(`REBUILD = false; 1`); };
  for (const v of views.length ? views : ['300,0']) {
    if (v.startsWith('fix:')) { const q = v.slice(4).split(':').map(Number), s = q.length > 6 ? q.pop() : q[0];
      await ev(`S.cam = 0; { const put = (c, s, lat) => { const q = trackAt(s, lat); c.x = q.x; c.z = q.z; c.h = q.h; c.steer = 0; c.sx = c.sz = 0; c.yawKick = 0; c.idx = q.i; c.sPrev = modL(s); projectCar(c); c.d = modL(s); c.sPrev = modL(s); c.v = 0; c.stuckT = 0; };
        put(pl, ${s} + 14, -1.5); cars.filter(c => c !== pl).forEach((c, k) => put(c, ${s} + 26 + k * 11, (k % 2 ? -1 : 1) * 2.6)); }
        window.__view(${q.join(',')}); raceState = 'lights'; window.__frame(30, 33); raceState = 'race'; 1`);   /* 30 Bilder = 1 s: Detailstufen (alle 0,2 s) und Sichtfeld müssen nach dem Versetzen erst einschwingen – mit 8 Bildern standen nach vorherigen Fahr-Ansichten noch Fern-Bäume im Bild */
      const f = path.join(out, `${name}_fix${Math.round(q[0])}_${q[2]}.png`); await p.screenshot({ path: f }); const m = mess ? await ev(MESS) : null; const e = { ansicht: v, bild: path.basename(f), ...(m ? { mess: m } : {}) }; await fassungen(f, e); await ev(`window.__camFix = null; 1`); res.ansichten.push(e); console.log(T(), f, m ? JSON.stringify(m) : ''); continue; }
    const [s, cam = 0] = v.split(',').map(Number);
    const info = await ev(`S.cam = ${cam}; { const put = (c, s, lat) => { const q = trackAt(s, lat); c.x = q.x; c.z = q.z; c.h = q.h; c.steer = 0; c.sx = c.sz = 0; c.yawKick = 0; c.idx = q.i; c.sPrev = modL(s); projectCar(c); c.d = modL(s); c.sPrev = modL(s); c.stuckT = 0; c.wrongT = 0; c.v = Math.min((c === pl ? profBot : profAI)[c.idx] * 0.9, 80); };
      put(pl, ${s}, 0); camH = pl.h; cars.filter(c => c !== pl).forEach((c, k) => put(c, ${s} + (k < 3 ? 16 + k * 13 : -(12 + (k - 3) * 12)), (k % 2 ? 1 : -1) * 2.4)); }
      window.__norender = true; window.__frame(${frames}, 33); window.__norender = false; window.__frame(3, 33);
      JSON.stringify({ kmh: Math.round(pl.v * 3.6) })`);
    const f = path.join(out, `${name}_${s}_cam${cam}.png`); await p.screenshot({ path: f }); const m = mess ? await ev(MESS) : null;
    const e = { ansicht: v, bild: path.basename(f), ...JSON.parse(info), ...(m ? { mess: m } : {}) }; console.log(T(), f, info, m ? JSON.stringify(m) : ''); await fassungen(f, e); res.ansichten.push(e); }
  if (mess) res.bestand = await ev(BESTAND);
  fs.writeFileSync(path.join(out, name + '.json'), JSON.stringify(res, null, 1)); console.log(T(), 'fertig:', path.join(out, name + '.json'));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
