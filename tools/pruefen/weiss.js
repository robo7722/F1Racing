// Weißabgleich: 16 Blicke rundum auf die Fahrbahn; Auswertung mit weiss.py. Aufruf: bash tools/pruefen/dauer.sh js <strecke> tools/pruefen/weiss.js
await 0; const L0 = window.__stkEval('L'); for (const f of document.querySelectorAll('body *')) if (f.children.length < 4 && /Nur Werkzeuge geladen/.test(f.textContent)) f.style.display = 'none';
for (let k = 0; k < 16; k++) { const s = (60 + k * L0 / 16) % L0; window.__view(s, 0, 1.6, (s + 60) % L0, 0, 2.2); await shot('wb' + String(k).padStart(2, '0') + '_m' + Math.round(s)); }
return window.__stkEval('JSON.stringify([!!TH.night, TH.look && TH.look.tint, TH.sunCol])');
