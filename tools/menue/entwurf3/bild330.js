// node bild.js <ordner> <q|h> <lang> "name=ausdruck" ...
const { spiel } = require('/tmp/claude-0/s/252742676029/scratchpad/v330/tools/textur/spiel.js'); const fs=require('fs');
(async()=>{const [o,m,lang,...a]=process.argv.slice(2);fs.mkdirSync(o,{recursive:true});const [w,h]=m==='q'?[915,412]:m==='h'?[412,915]:m.split('x').map(Number);
const {b,p,ev}=await spiel({w,h,dpr:1.5,handy:true,query:'?qc=none',lang:lang==='de'?'':lang});await p.waitForFunction(()=>window.__race,null,{timeout:60000});await p.waitForTimeout(600);
for(const x of a){const i=x.indexOf('=');const n=x.slice(0,i),c=x.slice(i+1);let r;try{r=await ev(c)}catch(e){console.log(n,'FEHLER',String(e).slice(0,300))}
 if(r!==undefined&&typeof r==='string')console.log(n,r.slice(0,700));await p.waitForTimeout(900);
 const t=await p.evaluate(()=>{const e=[...document.querySelectorAll('.m3s')].filter(e=>e.getClientRects().length).pop();if(!e)return 'kein m3';const W=innerWidth,H=innerHeight;const l=[];e.querySelectorAll('.t,.k,button').forEach(x=>{if(x.closest('[data-sc]'))return;const r=x.getBoundingClientRect();if(r.width&&(r.right>W+1||r.left<-1||r.bottom>H+1||r.top<-1)&&(x.innerText||'').trim())l.push((x.innerText||'').slice(0,20).replace(/\n/g,'/')+' '+[r.left,r.top,r.right,r.bottom].map(Math.round))});return l.slice(0,5).join(' | ')});if(t)console.log(n,'RAND',t);
 await p.evaluate(()=>[...document.querySelectorAll('div')].filter(d=>d.style.zIndex==='99999').forEach(d=>d.style.display='none'));
 await p.screenshot({path:o+'/'+n+'.png'})}
await b.close()})();
