// Strecke im Headless-Chromium bauen, Streckenrand exportieren und Draufsichten aufnehmen (Linux/Cloud; qc/probe.py braucht Edge unter Windows)
//   node tools/auslauf/sonde.js KEY [--json out.json] [--top s,höhe[,lat]]... [--out ordner] [--port 8870]
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..', '..');
const args = process.argv.slice(2), key = args[0], opt = (n, d) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : d; };
const tops = args.map((a, i) => args[i - 1] === '--top' ? a : null).filter(Boolean);
const port = +opt('--port', 8870), out = opt('--out', path.join(ROOT, 'qc-reports', 'auslauf', key)), jsonOut = opt('--json', '');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.mp3': 'audio/mpeg', '.wav': 'audio/wav', '.bin': 'application/octet-stream', '.glb': 'model/gltf-binary', '.ktx2': 'image/ktx2' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }).listen(port);
(async () => {
  const b = await chromium.launch({ args: ['--ignore-gpu-blocklist', '--enable-unsafe-swiftshader', '--use-gl=angle', '--use-angle=swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 300)));
  await p.goto(`http://127.0.0.1:${port}/index.html?qc=none`);
  await p.waitForFunction(() => typeof window.__build === 'function' && !!window.__dbg, null, { timeout: 120000 });
  await p.evaluate(k => { __build(k); document.getElementById('menu').classList.add('hidden'); document.querySelectorAll('.overlay').forEach(o => o.classList.add('hidden')); }, key);
  if (jsonOut) fs.writeFileSync(jsonOut, JSON.stringify(await p.evaluate(() => __edge())));
  if (tops.length) { fs.mkdirSync(out, { recursive: true }); await p.waitForTimeout(2500); }
  for (const t of tops) { const [s, hh, lat = 0] = t.split(',').map(Number);
    await p.evaluate(([s, hh, lat]) => { const q = __tAt(s, lat); window.__camFix = { p: [q[0], q[1] + hh, q[2] + 0.01], t: [q[0], q[1], q[2]] }; }, [s, hh, lat]);
    await p.evaluate(() => __frame(3)); await p.waitForTimeout(800); await p.evaluate(() => __frame(2)); await p.waitForTimeout(300);
    const f = path.join(out, `top_${s}_${hh}.jpg`); await p.screenshot({ path: f, type: 'jpeg', quality: 80 }); console.log(f); }
  if (errs.length) console.log('Seitenfehler:', errs);
  await b.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
