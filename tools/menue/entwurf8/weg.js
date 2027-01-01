// Klickwege im umgebauten 3.30-Menü: node weg.js <ordner> [lang]
const {spiel}=require('/tmp/claude-0/s/252742676029/scratchpad/neu/tools/textur/spiel.js');
(async()=>{const out=process.argv[2];const {b,p,ev}=await spiel({w:915,h:412,dpr:1,query:'?qc=none',lang:process.argv[3]||''});
const F=[];p.on('pageerror',e=>F.push(String(e).slice(0,200)));
await p.waitForFunction(()=>typeof window.__race==='function',null,{timeout:300000});
await ev('window.__noPre=true;window.__noWarm=true;S.sound=false;S.music=false;1');
const w=ms=>p.waitForTimeout(ms), z=async n=>console.log(n.padEnd(20), await ev('[MENU.scr,MENU.mode,SER,S.driver,S.track,S.laps,S.grid,wxSel(),S.diff,S.line,S.ctrl,S.autogas,S.assist].join()'));
const k=async(sel,n,ms=1800)=>{const r=await p.evaluate(s=>{const e=[...document.querySelectorAll(s)].find(x=>x.offsetParent);if(!e)return 'FEHLT';e.scrollIntoView({inline:'center',block:'nearest'});const q=e.getBoundingClientRect(),h=document.elementFromPoint(q.left+q.width/2,q.top+q.height/2);if(!(e===h||e.contains(h)))return 'VERDECKT von '+(h&&(h.id||h.className));e.click();return ''},sel);if(r)console.log('  >>',r,sel);await w(ms);if(n){await z(n);if(!n.startsWith('r_'))await p.screenshot({path:`${out}/${n}.png`})}};
await k('#qPlay','klasse',3000);await k('#serCards [data-ser=f2]','kl_f2',4000);await k('#serCards [data-ser=kart]','kl_kart',4000);await k('#serCards [data-ser=f1]','kl_f1',3000);
await k('#mNext','team');await k('#teams [data-team=FER]','team_fer',3000);await k('#mNext','fahrer',3000);await k('#drivers > *:nth-child(2)','fahrer2');await k('#mNext','strecke',3000);await k('#tracks [data-trk=cota]','austin',3000);await k('#mNext','rennen',20000);
for(const r of ['grid','laps','wx','diff','line','ctrl','autogas','assist'])await k(`#rr button[data-r=${r}][data-d="1"]`,'r_'+r,600);
await k('#mBack','zurueck_strecke');await k('#mBack','zurueck_fahrer');await k('#mBack','zurueck_team');await k('#mBack','zurueck_klasse');await k('#mBack','zurueck_start',3000);
console.log('FEHLER',JSON.stringify(F));await b.close()})().catch(e=>{console.log('ABBRUCH',String(e).slice(0,300));process.exit(1)});
