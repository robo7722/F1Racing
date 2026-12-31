// node bild.js <seite.html[?wert]> <ziel.png>
const { chromium } = require('playwright'), path = require('path');
(async () => { const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--allow-file-access-from-files', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 915, height: 412 }, deviceScaleFactor: 2 });
  p.on('pageerror', e => console.log('FEHLER', e.message)); p.on('console', m => m.type() === 'error' && console.log(m.text().slice(0, 200)));
  const [d, q] = process.argv[2].split('?');
  await p.goto('file://' + path.resolve(d) + (q ? '?' + q : '')); await p.evaluate(() => document.fonts.ready);
  await p.waitForFunction(() => !window.warten, null, { timeout: 90000 }); await p.waitForTimeout(300);
  await p.screenshot({ path: process.argv[3] }); await b.close(); })();
