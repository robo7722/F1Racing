// 24 Fahrerblicke rund um die Strecke (r00 bis r23), Einblendung aus. JS=rundblick.js bash tools/pruefen/lauf.sh <strecke> <port>  oder dauer.sh js <strecke> tools/pruefen/rundblick.js
await 0; for(const e of document.querySelectorAll('body *')) if(e.children.length<4 && /Nur Werkzeuge geladen/.test(e.textContent)) e.style.display='none';
const RL_=window.__stkEval('L'); for(let k=0;k<24;k++){ const s=RL_*(k+.4)/24; window.__view(s,0,1.6,s+50,0,1.6); await new Promise(r=>setTimeout(r,1300)); await shot('r'+String(k).padStart(2,'0')); } window.__camFix=null;
