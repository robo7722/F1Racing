const ev = window.__stkEval, KEY = window.__K; ev(`window.__noWarm=true; S.sound=false; S.music=false; S.gfx='low'; 1`); await window.__race(window.__build(KEY), 'f1');
return JSON.stringify(ev(`(window.__standGroups||[]).map(g=>[g.position.x,g.position.z,g.rotation.y,g.userData.stand[0],g.userData.stand[1]].map(v=>+v.toFixed(2)))`));
