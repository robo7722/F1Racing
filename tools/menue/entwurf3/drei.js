const { spiel } = require('/tmp/claude-0/s/252742676029/scratchpad/v330/tools/textur/spiel.js'),fs=require('fs');
(async()=>{const o=process.argv[2],liste=process.argv[3].split(',');fs.rmSync(o,{recursive:true,force:true});fs.mkdirSync(o,{recursive:true});
const {b,p,ev}=await spiel({w:915,h:412,dpr:1.5,handy:true,query:'?qc=none',lang:''});await p.waitForFunction(()=>window.__race,null,{timeout:60000});await p.waitForTimeout(400);
p.on('console',m=>{if(/error|shader/i.test(m.type()+m.text()))console.log(o,'KONSOLE',m.text().slice(0,200))});p.on('pageerror',e=>console.log(o,'SEITE',String(e).slice(0,200)));
const W='for(let i=0;i<45;i++)showroomFrame(.1);1',K={
fer:"S.driver='LEC';S.track='monza';showScreen('team');document.querySelector('[data-team=FER]').click();",
mcl:"S.driver='LEC';S.track='monza';showScreen('team');document.querySelector('[data-team=MCL]').click();",
fahrer:"S.driver='LEC';showScreen('driver');",
f2:"{const T=(re)=>{const e=[...document.querySelectorAll('#menu button,#menu [data-series],#menu [data-team],#menu [role=button],#menu .card')].filter(x=>x.offsetParent&&re.test(x.textContent));if(!e[0])throw 'fehlt '+re;e[0].click()};showScreen('series');T(/formel 2|formula 2|\\bF2/i);showScreen('team');[...document.querySelectorAll('[data-team]')].filter(x=>x.offsetParent)[1].click()}",
kart:"{const T=(re)=>{const e=[...document.querySelectorAll('#menu button,#menu [data-series],#menu [data-team],#menu [role=button],#menu .card')].filter(x=>x.offsetParent&&re.test(x.textContent));if(!e[0])throw 'fehlt '+re;e[0].click()};showScreen('series');T(/kart/i);showScreen('team');[...document.querySelectorAll('[data-team]')].filter(x=>x.offsetParent)[1].click()}",
leg:"{const T=(re)=>{const e=[...document.querySelectorAll('#menu button,#menu [data-series],#menu [data-team],#menu [role=button],#menu .card')].filter(x=>x.offsetParent&&re.test(x.textContent));if(!e[0])throw 'fehlt '+re;e[0].click()};showScreen('team');T(/^\\W*legenden/i)}"};
for(const k of liste){try{await ev(K[k]+"1");await p.waitForTimeout(6000);await ev(W);
const r=await ev(`(()=>{const I=renderer.info,a=I.autoReset;let c=0,t=0;I.autoReset=false;for(let i=0;i<8;i++){I.reset();(typeof studioZeichnen==='function'?studioZeichnen():renderer.render(SHOW.scene,SHOW.cam));c+=I.render.calls;t+=I.render.triangles}I.autoReset=a;return Math.round(c/8)+' Aufrufe, '+Math.round(t/8000)+'k Dreiecke, '+I.memory.textures+' Texturen'})()`);console.log(o,k,r)}catch(e){console.log(o,k,'FEHLER',String(e).slice(0,160))}
await p.waitForTimeout(500);await p.evaluate(()=>[...document.querySelectorAll('div')].filter(d=>d.style.zIndex==='99999').forEach(d=>d.style.display='none'));await p.screenshot({path:o+'/'+k+'.png'})}
await b.close()})();
