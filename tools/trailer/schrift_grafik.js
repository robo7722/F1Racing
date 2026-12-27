// Schilder, Streckennamen und Schlusstafel für den Grafik-Trailer als PNG (Schrift des Spiels). node tools/trailer/schrift_grafik.js <Ordner>
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const out = process.argv[2] || 'trailer-ausgabe/schrift_grafik';
const b64 = f => fs.readFileSync(f).toString('base64');
const font = (w, st = 'normal') => `@font-face{font-family:"T";font-weight:${w};font-style:${st};src:url(data:font/woff2;base64,${b64(path.join(__dirname, 'schrift', `titillium-web-latin-${w}-${st}.woff2`))}) format("woff2")}`;
const CSS = `${font(600)}${font(700)}${font(700, 'italic')}*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent;font-family:"T",sans-serif}
.b{position:relative;width:1920px;height:804px;overflow:hidden}
.tag{position:absolute;top:56px;padding:8px 30px 10px;font-weight:700;font-style:italic;font-size:40px;letter-spacing:.2em;color:#fff;transform:skewX(-10deg);box-shadow:0 4px 22px rgba(0,0,0,.55)}
.v{left:80px;background:rgba(20,20,26,.82)}.n{right:80px;background:#e10600}
.ort{position:absolute;left:92px;bottom:66px;display:flex;gap:24px;align-items:center;color:#fff;text-shadow:0 3px 22px rgba(0,0,0,.85),0 0 3px rgba(0,0,0,.7)}
.ort i{width:14px;height:66px;background:#e10600;transform:skewX(-14deg)}.ort span{font-weight:700;font-style:italic;font-size:46px;letter-spacing:.17em}
.ti{width:1920px;height:1080px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:radial-gradient(ellipse at 50% 55%,#15151b 0%,#000 68%)}
.ti img{width:760px;filter:drop-shadow(0 0 60px rgba(255,30,0,.3))}.ti .u{margin-top:56px;font-weight:700;font-style:italic;font-size:54px;letter-spacing:.32em;color:#fff;padding-left:.32em}
.ti .s{margin-top:16px;font-weight:600;font-size:27px;letter-spacing:.55em;color:#b9b9c4;padding-left:.55em}`;
const ORTE = { yas: 'ABU DHABI', spa: 'SPA-FRANCORCHAMPS', sgp: 'SINGAPUR', vegas: 'LAS VEGAS', monaco: 'MONACO', regen: 'BEI JEDEM WETTER' };
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const bild = async (name, html) => { await p.setContent(`<style>${CSS}</style>${html}`); await p.evaluate(() => document.fonts.ready); await (await p.$('#s')).screenshot({ path: path.join(out, name + '.png'), omitBackground: true }); };
  await bild('vorher', '<div class="b" id="s"><div class="tag v">VORHER</div></div>');
  await bild('nachher', '<div class="b" id="s"><div class="tag n">NACHHER</div></div>');
  for (const [k, t] of Object.entries(ORTE)) await bild('ort_' + k, `<div class="b" id="s"><div class="ort"><i></i><span>${t}</span></div></div>`);
  await bild('titel', `<div class="ti" id="s"><img src="data:image/png;base64,${b64(path.join(__dirname, '../../logos/LOGO.png'))}"><div class="u">DAS GRAFIK-UPDATE</div><div class="s">FORMULA RACING</div></div>`);
  await b.close(); console.log('Schriften in', out);
})().catch(e => { console.error(e); process.exit(1); });
