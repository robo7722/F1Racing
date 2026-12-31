// Entwurf als Bild oder Video: node bild.js <Ausgabeordner> <seite> <t1,t2,…>   oder   node bild.js <ordner> <seite> video <Sekunden>
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const [,,o,s,a,b]=process.argv;fs.mkdirSync(o,{recursive:true});const br=await chromium.launch({args:['--allow-file-access-from-files']});const p=await br.newPage({viewport:{width:915,height:412},deviceScaleFactor:2});p.on('pageerror',e=>console.log('FEHLER',e.message));
await p.goto('file://'+__dirname+'/p55.html?s='+s);await p.waitForFunction('window.fertig');console.log(await p.evaluate('fertig.catch(e=>String(e))'));
const T=a==='video'?Array.from({length:Math.round(b*25)},(_,i)=>i/25):a.split(',').map(Number);
for(let i=0;i<T.length;i++){await p.evaluate(t=>bild(t),T[i]);await p.screenshot({path:`${o}/${s}_${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:93})}await br.close()})()
