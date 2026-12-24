let q = 1; Math.random = () => (q = (q * 16807) % 2147483647) / 2147483647;
const ev = window.__stkEval; ev(`window.__noWarm=true; S.sound=false; S.music=false; 1`); await window.__build(window.__K);
return ev(`(()=>{let n=0,e=0,s=0;trackGroup.traverse(m=>{if(m.isMesh&&!m.isInstancedMesh){n++;const p=m.geometry.attributes.position;e+=p.count;for(let i=0;i<p.count;i+=7)s+=p.getX(i)+2*p.getY(i)+3*p.getZ(i)}});return n+' '+e+' '+s.toFixed(1)})()`)
