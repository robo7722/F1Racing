// Rundgang: alle 40 m ein Fahrerblick in beide Richtungen (Mauern, Relief, Übergänge). Aufruf: bash tools/pruefen/dauer.sh js <strecke> tools/pruefen/rundgang.js ; Bereich über window.__rund = [von, bis]
await 0; for (const e of document.querySelectorAll('body *')) if (e.children.length < 4 && /Nur Werkzeuge geladen/.test(e.textContent)) e.style.display = 'none';
const L0 = window.__stkEval('L'), [a, b] = window.__rund || [0, L0]; for (let s = a; s < b; s += 40) for (const d of [1, -1]) { window.__view(s, 0, 1.5, (s + 25 * d + L0) % L0, 0, 1.9); await new Promise(r => setTimeout(r, 1300)); await shot('rd_' + String(s).padStart(4, '0') + (d > 0 ? 'v' : 'r')); }
return JSON.stringify(window.__perr || []);
