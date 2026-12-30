const { spiel } = require('/tmp/claude-0/s/252742676029/scratchpad/v330/tools/textur/spiel.js');const fs=require('fs');
(async()=>{const t=process.argv[2],o=__dirname+'/w'+t;fs.rmSync(o,{recursive:true,force:true});fs.mkdirSync(o);
const {b,p,ev}=await spiel({w:915,h:412,dpr:1,handy:true,query:'?qc=none',lang:''});
await p.waitForFunction(()=>window.__race,null,{timeout:60000});await p.waitForTimeout(500);
await ev(fs.readFileSync(__dirname+'/p47.js','utf8'));
await p.evaluate(()=>[...document.querySelectorAll('div')].filter(d=>d.style.zIndex==='99999').forEach(d=>d.style.display='none'));
const K=k=>`document.querySelector('[data-team=${k}]').click();__d47();1`, D=k=>`document.querySelector('#drivers [data-code=${k}],#drivers [data-drv=${k}],#drivers [data-d=${k}]').click();__d47();1`;
await ev("S.track='monza';S.driver='RUS';showScreen('team');1");await ev(K(t==='1'?'MER':'FER'));
if(t==='2')await ev("S.driver='LEC';__d47('driver');1");
await ev("for(let i=0;i<70;i++)showroomFrame(.1);window.__sf=showroomFrame;showroomFrame=()=>{};1");
const E=t==='1'?{0:"__d47();1",10:K('FER'),44:"S.driver='LEC';__d47('driver');1"}:{10:D('HAM'),40:"__d47('track');1",74:"__d47('race');1"},N=t==='1'?80:108;
for(let i=0;i<N;i++){if(E[i])await ev(E[i]);await ev("for(let j=0;j<4;j++)__sf(1/60);1");await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
 await p.screenshot({type:'jpeg',quality:93,path:o+'/'+String(i).padStart(3,'0')+'.jpg'});}
console.log('fertig',t);await b.close()})().catch(e=>{console.log(String(e).slice(0,400));process.exit(1)});
