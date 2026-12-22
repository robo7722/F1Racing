// GL-Buchführung: rechnet den Grafikspeicher aus den tatsächlichen WebGL-Aufrufen des Spiels (Texturen UND Renderpuffer samt Kantenglättung und Tiefe).
// Die Texturliste von aufnahme.js sieht nur Material-Texturen der Szene; Renderpuffer (MSAA, Tiefe), Schatten-Schichten und nie freigegebene Texturen
// vergangener Strecken fehlen dort. Hier wird jeder Aufruf mitgeschrieben, der Speicher anlegt oder freigibt:
//   texStorage2D/3D, texImage2D/3D, generateMipmap, deleteTexture, renderbufferStorage(Multisample), deleteRenderbuffer
// Ergebnis = Größe × Bytes je Texel × Abtastwerte (DEPTH24 mit 4 Byte gerechnet). Das ist GERECHNET, keine Messung am Treiber – was der Treiber wirklich belegt
// (Ausrichtung, Kachel-Speicher am Handy), kann abweichen. Für Vorher/Nachher desselben Spiels ist die Zahl verlässlich.
//
// 1) Als Vorsatz für aufnahme.js (gleiche Argumente, zusätzlich <präfix>_gpu.json im Ausgabeordner):
//      node tools/grafik/gpuspeicher.js Monza dry bilder 300,0 --mess
//    Mit F1_WURZEL=/pfad/zu/anderer/arbeitskopie läuft aufnahme.js (und index.html) aus DIESER Kopie – so bekommt ein unveränderter Vorher-Stand dieselbe Buchführung.
// 2) Als Baustein: const { einbauen } = require('./gpuspeicher.js'); einbauen();  VOR require('../textur/spiel.js') – danach hat jede Seite window.__gpu().
//    window.__zusatz = () => ({…}) (z. B. über --pre gesetzt) wird mit ausgegeben.
const fs = require('fs'); const path = require('path');
function BUCH() {   // läuft in der Seite, vor allen Skripten des Spiels
  if (window.__gpu) return;
  const BPP = { 32856: 4, 35907: 4, 32849: 3, 35905: 3, 33321: 1, 33323: 2, 34842: 8, 34836: 16, 34843: 6, 34837: 12, 33325: 2, 33327: 4, 33326: 4, 33328: 8, 35898: 4, 33189: 2, 33190: 4, 36012: 4, 35056: 4, 36013: 8, 36168: 1, 32854: 2, 32855: 2, 36194: 2, 6408: 4, 6407: 3, 6409: 1, 6410: 2, 6406: 1, 6402: 4, 34041: 4 };
  const NAME = { 32856: 'RGBA8', 35907: 'SRGB8_A8', 32849: 'RGB8', 35905: 'SRGB8', 33321: 'R8', 33323: 'RG8', 34842: 'RGBA16F', 34836: 'RGBA32F', 33325: 'R16F', 33327: 'RG16F', 33326: 'R32F', 33328: 'RG32F', 35898: 'R11G11B10F', 33189: 'DEPTH16', 33190: 'DEPTH24', 36012: 'DEPTH32F', 35056: 'DEPTH24_STENCIL8', 6408: 'RGBA', 6407: 'RGB', 6409: 'LUMINANCE', 6402: 'DEPTH' };
  const ALLE = [], nm = f => NAME[f] || ('0x' + f.toString(16)), bpp = f => BPP[f] || 4;
  const hook = gl => { const T = new Map(), R = new Map(), bt = {}, st = { unit: 33984, rb: null }; ALLE.push({ T, R });
    const w = (n, f) => { const o = gl[n]; if (!o) return; gl[n] = function (...q) { const r = o.apply(this, q); try { f(q, r); } catch (e) {} return r; }; };
    const cur = tg => T.get(bt[st.unit + ':' + (tg >= 34069 && tg <= 34074 ? 34067 : tg)]);
    const kette = (wd, ht, dp, b, lv, d3) => { let s = 0; for (let i = 0; i < lv; i++) s += Math.max(1, wd >> i) * Math.max(1, ht >> i) * (d3 ? Math.max(1, dp >> i) : dp) * b; return s; };
    w('activeTexture', q => { st.unit = q[0]; }); w('bindTexture', q => { bt[st.unit + ':' + q[0]] = q[1]; });
    w('createTexture', (q, r) => { T.set(r, { fest: 0, lv: {}, b0: {}, txt: '?' }); }); w('deleteTexture', q => { T.delete(q[0]); });
    w('texStorage2D', q => { const t = cur(q[0]); if (!t) return; const fl = q[0] === 34067 ? 6 : 1; t.fest = fl * kette(q[3], q[4], 1, bpp(q[2]), q[1]); t.lv = {}; t.txt = q[3] + 'x' + q[4] + (fl > 1 ? ' Würfel' : '') + ' ' + nm(q[2]) + (q[1] > 1 ? ' +Mips' : ''); });
    w('texStorage3D', q => { const t = cur(q[0]); if (!t) return; t.fest = kette(q[3], q[4], q[5], bpp(q[2]), q[1], q[0] === 32879); t.lv = {}; t.txt = q[3] + 'x' + q[4] + 'x' + q[5] + ' ' + nm(q[2]) + (q[1] > 1 ? ' +Mips' : ''); });
    w('texImage2D', q => { const t = cur(q[0]); if (!t) return; let wd, ht; if (q.length >= 9) { wd = q[3]; ht = q[4]; } else { const s = q[5] || {}; wd = s.videoWidth || s.naturalWidth || s.width || 0; ht = s.videoHeight || s.naturalHeight || s.height || 0; }
      const fc = q[0] >= 34069 && q[0] <= 34074 ? q[0] - 34069 : 0, b = bpp(q[2]); t.fest = 0; t.lv[fc + ':' + q[1]] = wd * ht * b; if (q[1] === 0) { t.b0[fc] = [wd, ht, 1, b]; t.txt = wd + 'x' + ht + (q[0] !== 3553 ? ' Würfel' : '') + ' ' + nm(q[2]); } });
    w('texImage3D', q => { const t = cur(q[0]); if (!t) return; const b = bpp(q[2]); t.fest = 0; t.lv['0:' + q[1]] = q[3] * q[4] * q[5] * b; if (q[1] === 0) { t.b0[0] = [q[3], q[4], q[5], b]; t.txt = q[3] + 'x' + q[4] + 'x' + q[5] + ' ' + nm(q[2]); } });
    w('generateMipmap', q => { const t = cur(q[0]); if (!t || t.fest) return; for (const fc in t.b0) { const [wd, ht, dp, b] = t.b0[fc]; for (let i = 1; (wd >> i) || (ht >> i); i++) t.lv[fc + ':' + i] = Math.max(1, wd >> i) * Math.max(1, ht >> i) * dp * b; } if (!/Mips/.test(t.txt)) t.txt += ' +Mips'; });
    w('createRenderbuffer', (q, r) => { R.set(r, { by: 0, txt: '?' }); }); w('deleteRenderbuffer', q => { R.delete(q[0]); }); w('bindRenderbuffer', q => { st.rb = q[1]; });
    w('renderbufferStorage', q => { const r = R.get(st.rb); if (r) { r.by = q[2] * q[3] * bpp(q[1]); r.txt = q[2] + 'x' + q[3] + ' ' + nm(q[1]); } });
    w('renderbufferStorageMultisample', q => { const r = R.get(st.rb); if (r) { r.by = q[3] * q[4] * bpp(q[2]) * Math.max(1, q[1]); r.txt = q[3] + 'x' + q[4] + ' ' + nm(q[2]) + (q[1] > 1 ? ' ×' + q[1] : ''); } }); };
  const o = HTMLCanvasElement.prototype.getContext;
  HTMLCanvasElement.prototype.getContext = function (t, ...a) { const gl = o.call(this, t, ...a); if (gl && (t === 'webgl2' || t === 'webgl') && !gl.__buch) { gl.__buch = 1; hook(gl); } return gl; };
  window.__gpu = (mind = 1) => { const MB = b => +(b / 1048576).toFixed(1), art = {}, sum = { texturen: 0, texturMB: 0, renderpuffer: 0, renderpufferMB: 0 }; let tb = 0, rb = 0;
    const add = (k, by) => { const a = art[k] || (art[k] = [0, 0]); a[0]++; a[1] += by; };
    for (const { T, R } of ALLE) { for (const t of T.values()) { const by = t.fest || Object.values(t.lv).reduce((a, b) => a + b, 0); if (!by) continue; sum.texturen++; tb += by; add('Textur ' + t.txt, by); }
      for (const r of R.values()) { if (!r.by) continue; sum.renderpuffer++; rb += r.by; add('Renderpuffer ' + r.txt, r.by); } }
    sum.texturMB = MB(tb); sum.renderpufferMB = MB(rb); sum.summeMB = MB(tb + rb);
    sum.arten = Object.entries(art).filter(e => e[1][1] >= mind * 1048576).sort((a, b) => b[1][1] - a[1][1]).map(([k, [n, by]]) => n + '× ' + k + ' = ' + MB(by) + ' MB'); return sum; };
}
// Im Spiel (Modul-Bereich von index.html, über window.__stkEval): Zustand der Puffer, um die es in v3.10 ging
const ZUSTAND = `(() => { const o = { gpuTexturen: renderer.info.memory.textures, gpuGeometrien: renderer.info.memory.geometries, programme: renderer.info.programs.length };
  try { o.schatten = BAKE.rt ? { schichten: BAKE.rt.depth, aufloesung: BAKE.rt.width, format: BAKE.rt.texture.format === THREE.RGFormat ? 'RG' : BAKE.rt.texture.format === THREE.RGBAFormat ? 'RGBA' : BAKE.rt.texture.format, filter: BAKE.rt.texture.magFilter === THREE.LinearFilter ? 'Linear' : 'Nearest' } : null; } catch (e) {}
  try { o.baumTafeln = TREESPR_RT.map(r => r.width + 'x' + r.height + (r.samples ? ' ×' + r.samples : '') + (r.depthBuffer ? ' +Tiefe' : '')); } catch (e) {}
  try { o.himmel = SKYRES + (SKYC.rt.depthBuffer ? ' +Tiefe' : ' ohne Tiefe'); } catch (e) {}
  try { if (window.__zusatz) o.zusatz = window.__zusatz(); } catch (e) { o.zusatz = String(e); }
  return o; })()`;
function einbauen() { const pw = require('playwright'), L = pw.chromium.launch.bind(pw.chromium), seiten = [];
  pw.chromium.launch = async (...a) => { const b = await L(...a), np = b.newPage.bind(b), cl = b.close.bind(b);
    b.newPage = async (...q) => { const p = await np(...q); await p.addInitScript(BUCH); seiten.push(p); return p; };
    b.close = async (...q) => { for (const f of einbauen.vorEnde) for (const p of seiten) try { await f(p); } catch (e) { console.log('gpuspeicher:', String(e).slice(0, 200)); } return cl(...q); }; return b; };
  return seiten; }
einbauen.vorEnde = [];
const lesen = async p => ({ ...(await p.evaluate(c => window.__stkEval(c), ZUSTAND)), gpu: await p.evaluate(() => window.__gpu()) });
module.exports = { einbauen, lesen, ZUSTAND };
if (require.main === module) {
  const a = process.argv.slice(2), i = a.indexOf('--name'), name = i >= 0 ? a[i + 1] : `${(a[0] || 'Monza').toLowerCase().replace(/[^a-z0-9]+/g, '')}_${a[1] || 'dry'}`, out = a[2] || 'grafik-bilder';
  einbauen(); einbauen.vorEnde.push(async p => { const r = await lesen(p); fs.mkdirSync(out, { recursive: true }); fs.writeFileSync(path.join(out, name + '_gpu.json'), JSON.stringify(r, null, 1)); console.log('GL-Buchführung:', JSON.stringify({ ...r, gpu: { ...r.gpu, arten: undefined } })); });
  require(path.join(process.env.F1_WURZEL ? path.resolve(process.env.F1_WURZEL) : path.resolve(__dirname, '../..'), 'tools/grafik/aufnahme.js'));
}
