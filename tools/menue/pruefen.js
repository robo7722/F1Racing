// Menü-Prüfung: geht alle Menü-Bildschirme durch (Schnelles Spiel, Zeitrennen, Karriere, Einstellungen, Pause, Ergebnis), nimmt je Bildschirm ein Bild auf
// und prüft die Lage aller Bedienelemente und Texte: außerhalb des Fensters, von einem Bereich abgeschnitten, von etwas anderem überdeckt, Text passt nicht ins Feld,
// Kopfzeile überlappt. Für jede Bildschirmgröße ein Ordner mit Bildern und befunde.json.
//   node tools/menue/pruefen.js <Ausgabeordner> [BreitexHöhe ...]        z. B. node tools/menue/pruefen.js pruefung 740x360 852x393 1280x720
//   --en  prüft die englische Fassung und nennt alle Texte, für die sprache.js keine Übersetzung hat (offen.json)
//   --ohne-rennen  lässt Pause und Ergebnis weg (spart den Rennstart)
const { spiel } = require('../textur/spiel.js'); const fs = require('fs'); const path = require('path');
function audit() {
  // Neues Menü (3.31): nur Texte zählen. Schräge Flächen und Bilder dürfen überstehen, Texte nie übereinander liegen, abgeschnitten sein oder das Fenster verlassen.
  const vw = innerWidth, vh = innerHeight, out = [], L = [];
  const layer = ['congrats', 'results', 'hub', 'settings', 'pause'].map(id => document.getElementById(id)).find(e => e && !e.classList.contains('hidden')) || document.getElementById('menu');
  const root = [...layer.querySelectorAll('.m3s')].filter(e => e.getClientRects().length).pop() || layer;
  const tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  for (let n; n = tw.nextNode();) { const t = n.textContent.trim(), e = n.parentElement; if (!t || e.closest('.umr')) continue; let o = 1;
    for (let p = e; p && p !== document.body; p = p.parentElement) { const c = getComputedStyle(p); if (c.visibility === 'hidden' || c.display === 'none') o = 0; o *= +c.opacity; }
    if (o < .15) continue; const g = document.createRange(); g.selectNodeContents(n); const q = [...g.getClientRects()].filter(r => r.width > 1); if (!q.length) continue;
    const fs = parseFloat(getComputedStyle(e).fontSize), r = { l: Math.min(...q.map(r => r.left)), r: Math.max(...q.map(r => r.right)), t: Math.min(...q.map(r => r.top)), b: Math.max(...q.map(r => r.bottom)) };
    const h = r.b - r.t, zu = q.length === 1 ? Math.max(0, (h - fs * .74) / 2) : 0; r.t += zu; r.b -= zu;   // nur die Schrifthöhe, nicht die Zeilenhöhe
    let scroll = false, weg = null; for (let p = e; p && p !== document.body; p = p.parentElement) { const c = getComputedStyle(p); if (!/(hidden|auto|scroll|clip)/.test(c.overflowX + c.overflowY)) continue; const b = p.getBoundingClientRect(), s = /(auto|scroll)/.test(c.overflowX + c.overflowY);
      if (s) scroll = true; if (r.r > b.right + 1 || r.l < b.left - 1 || r.b > b.bottom + 1 || r.t < b.top - 1) { if (s) { weg = 'scroll'; break; } weg = weg || p.tagName.toLowerCase() + '.' + p.className; } }
    if (weg === 'scroll') continue; if (weg) out.push({ k: 'abgeschnitten', e: t.slice(0, 30), wo: weg.slice(0, 20) });
    if (r.l < -1 || r.t < -1 || r.r > vw + 1 || r.b > vh + 1) out.push({ k: 'außerhalb', e: t.slice(0, 30) }); if (fs < 12.5) out.push({ k: 'klein ' + fs, e: t.slice(0, 30) });
    L.push({ r, t, e, m: q.length > 1 }); }
  for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) { const a = L[i].r, b = L[j].r; if (L[i].m || L[j].m) continue; if (Math.min(a.r, b.r) - Math.max(a.l, b.l) > 1.5 && Math.min(a.b, b.b) - Math.max(a.t, b.t) > 1.5) out.push({ k: 'übereinander', e: L[i].t.slice(0, 24) + ' | ' + L[j].t.slice(0, 24) }); }
  return out;
}
(async () => {
  const a = process.argv.slice(2), norace = a.includes('--ohne-rennen'); if (norace) a.splice(a.indexOf('--ohne-rennen'), 1);
  const en = a.includes('--en'); if (en) a.splice(a.indexOf('--en'), 1);
  const out = a.shift() || 'menue-pruefung', sizes = (a.length ? a : ['740x360', '915x412', '1280x720']).map(x => x.split('x').map(Number));
  for (const [w, h] of sizes) { const dir = path.join(out, w + 'x' + h); fs.mkdirSync(dir, { recursive: true }); const F = {}; let nr = 0;
    const { b, p, ev } = await spiel({ w, h, handy: w < 1200, query: '?qc=none', lang: en ? 'en' : '' });
    await p.waitForFunction(() => typeof window.__race === 'function', null, { timeout: 300000 }); await p.waitForTimeout(1200);
    await ev(`window.__noPre = true; window.__noWarm = true; S.track = 'spa'; S.driver = 'RUS'; S.laps = 5; S.grid = 10; S.wx = 'light'; S.sound = false; S.music = false; 1`);
    const W = ms => p.waitForTimeout(ms), scr = () => p.evaluate(() => document.querySelector('#menu').dataset.scr), click = s => p.evaluate(s => { const e = document.querySelector(s); if (e) e.click(); return !!e; }, s);
    const shot = async name => { await p.evaluate(() => [...document.querySelectorAll('div')].filter(d => d.textContent.trim().startsWith('QC-Bot') && d.children.length < 4).forEach(d => d.style.display = 'none')); await W(450);
      const f = String(++nr).padStart(2, '0') + '_' + name; await p.screenshot({ path: path.join(dir, f + '.png') }); F[f] = await p.evaluate(audit); };
    const auf = async (name, c) => { const r = await ev(c + ';1').catch(e => 'FEHLER ' + String(e).slice(0, 90)); if (r !== 1) console.log('  ' + name + ': ' + r); await W(350); await shot(name); };
    // Schnelles Rennen, Zeitfahren, Auto je Serie, Strecke
    await auf('start', "m3zeig('start')");
    for (const m of ['race', 'tt']) await auf('rennen_' + m, `S.mode = '${m}'; m3zeig('rennen')`); await ev("S.mode = 'race'; 1");
    await auf('auto', "m3zeig('auto')"); await auf('strecke', "m3zeig('strecke')");
    // Einstellungen, längster Liedtitel
    await ev(`raceSongName = () => 'FRED AGAIN.. X SWEDISH HOUSE MAFIA – TURN ON THE LIGHTS AGAIN.. (FEAT. FUTURE) [VISUALISER]'; m3zeig('start'); 1`);
    await p.evaluate(() => document.querySelector('.m3s [data-m=einst]').click()); await W(300);
    for (const t of ['bild', 'ton', 'steuer', 'extra', 'stand', 'allg']) await auf('einst_' + t, `M3A.bereich('${t}')`);
    await ev('M3A.einstZu(); 1');
    // Karriere: neu, Klassen, Saison mit allen Reitern
    await auf('karriere_neu', "CAREER = null; showScreen('name')");
    await auf('klasse', "MENU.mode = 'race'; showScreen('series')");
    for (const t of ['kart', 'f1']) { await ev(`window.__season('${t}'); CAREER.up.earned = 60; 1`); await ev("m3zeig('saison'); 1"); await W(300);
      for (const r of await p.evaluate(() => [...document.querySelectorAll('.m3s [data-m=kReiter]')].map(e => e.dataset.v))) await auf('saison_' + t + '_' + r, `M3A.kReiter('${r}')`); }
    // F1 Hub
    await ev("m3zeig('start'); 1"); await p.evaluate(() => document.querySelector('.m3s [data-m=hub]').click()); await W(900);
    for (const r of ['f', 't', 'r', 'n']) await auf('hub_' + r, `M3A.hbR('${r}')`); await auf('hub_kalender', "M3A.hbR('k')"); await auf('hub_f2', "M3A.hbR('f'); M3A.hbSer('f2')"); await ev("M3A.hbSer('f1'); M3A.hbR('r'); 1"); await W(300); await auf('hub_ergebnis_auf', "document.querySelectorAll('#hub .xrs, #hub .xss').forEach(e => { e.open = true })"); await ev("document.querySelector('#hub').classList.add('hidden'); 1");
    // Rennen: Pause und Ergebnis
    if (!norace) { await ev("CHP = null; 1"); await p.evaluate(() => window.__race('Wackersdorf', 'kart')); await W(1500); await auf('pause', 'pause()'); await ev('resume(); 1'); await p.evaluate(() => window.__results()); await W(700); await shot('ergebnis');
      await p.evaluate(() => { const e = document.querySelector('.m3s [data-m=alle]'); if (e) e.click(); }); await shot('ergebnis_alle'); }
    if (en) { const o = await p.evaluate(() => [...window.__spOffen]); fs.writeFileSync(path.join(dir, 'offen.json'), JSON.stringify(o, null, 1)); console.log('  ohne Übersetzung: ' + o.length);  }
    fs.writeFileSync(path.join(dir, 'befunde.json'), JSON.stringify(F, null, 1));
    const n = Object.values(F).reduce((s, x) => s + x.length, 0); console.log(w + 'x' + h + ': ' + nr + ' Bildschirme, ' + n + ' Befunde');
    for (const [k, v] of Object.entries(F)) { const g = {}; for (const x of v) { const key = x.k + (x.wo ? ' in ' + x.wo : '') + (x.von ? ' von ' + x.von.split(' „')[0] : ''); (g[key] = g[key] || []).push('„' + x.e + '“'); }
      for (const [key, list] of Object.entries(g)) console.log('  ' + k + ': ' + key + ' ×' + list.length + ' ' + list.slice(0, 4).join(' ')); }
    await b.close(); }
})().catch(e => { console.error(e); process.exit(1); });
