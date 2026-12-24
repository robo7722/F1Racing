// Für tools/gelaende/abrollen.py: Streckenlinie, Absperrungen und Bodenbelag alle 4 m. Aufruf: dauer.sh js <strecke> tools/pruefen/abroll.js > datei
await 0;
return window.__stkEval(`(()=>{const o=[],K={road:'r',kerb:'k',runoff:'a',grass:'w',gravel:'s'};for(let i=0;i<N;i+=Math.max(1,Math.round(4/DS))){let b='';for(let l=-44;l<=44;l+=2)b+=l<-WL[i]||l>WR[i]?'-':(K[surface(i,l)]||'?');o.push([+(i*DS).toFixed(1),+PX[i].toFixed(1),+PZ[i].toFixed(1),+RX[i].toFixed(4),+RZ[i].toFixed(4),+HW[i].toFixed(1),+WL[i].toFixed(1),+WR[i].toFixed(1),b])}return 'ABROLL'+JSON.stringify(o)+'ENDE'})()`)
