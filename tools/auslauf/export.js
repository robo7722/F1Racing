// Streckenrand (Mittellinie, Breite, Absperrungen, Kies) aller Strecken aus dem Spiel exportieren – Grundlage für den OSM-Abgleich
//   node tools/auslauf/export.js ziel_ordner [schlüssel …]
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..', '..'), dir = process.argv[2], keys = process.argv.slice(3);
const port = 8871 + Math.floor(Math.random() * 100);
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': f.endsWith('.html') ? 'text/html' : f.endsWith('.js') ? 'text/javascript' : 'application/octet-stream' }); r.end(d); }); }).listen(port);
(async () => {
  fs.mkdirSync(dir, { recursive: true });
  const b = await chromium.launch({ args: ['--enable-unsafe-swiftshader', '--use-angle=swiftshader'] });
  const p = await b.newPage({ viewport: { width: 640, height: 400 } }); p.on('pageerror', e => console.log('SEITENFEHLER', String(e).slice(0, 300)));
  await p.goto(`http://127.0.0.1:${port}/index.html?qc=none`);
  await p.waitForFunction(() => typeof window.__build === 'function' && !!window.__dbg, null, { timeout: 120000 });
  for (const k of keys) { const t0 = Date.now(); const e = await p.evaluate(k => { __build(k); return __edge(); }, k); fs.writeFileSync(path.join(dir, k + '.json'), JSON.stringify(e)); console.log(k, e.N, ((Date.now() - t0) / 1000).toFixed(0) + ' s'); }
  await b.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
