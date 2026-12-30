// Autobilder fürs Menü: node tools/menue/autobilder.js '' v,s <ordner>, danach autobilder.py <ordner>
const {spiel}=require('/home/user/F1Racing/tools/textur/spiel.js');const fs=require('fs');const O=process.argv[4]+'/';
const only=(process.argv[2]||'').split(',').filter(Boolean);const views=(process.argv[3]||'v,s').split(',');
(async()=>{const {b,p,ev}=await spiel({w:915,h:412,dpr:1,query:'?qc=none'});
await p.waitForFunction(()=>typeof window.__race==='function',null,{timeout:300000});await p.waitForTimeout(1500);
await ev(`window.__noPre=true;window.__noWarm=true;S.sound=false;S.music=false;1`);
await ev(`window.__av=async(ser,code,view)=>{if(SER!==ser)setSeries(ser,1);const d=ALL.find(c=>c.code===code);if(!d)return 'kein '+code+' '+ALL.map(c=>c.code).join(' ');
 S.driver=code;if(HIST_CAR[d.team]&&!HIST.tpl[d.team])await histLoad(d.team);SHOW.team=null;showroomTeam(d.team);await new Promise(r=>setTimeout(r,1800));
 const m=SHOW.cars.find(x=>x.code===code)||SHOW.cars[0];const hid=[];m.g.visible=true;
 const inC=o=>{for(let q=o;q;q=q.parent)if(q===m.g)return true;return false};
 SHOW.scene.traverse(o=>{if((o.isMesh||o.isSprite||o.isLine)&&!inC(o)&&o.visible){hid.push(o);o.visible=false}});
 m.g.updateMatrixWorld(true);const bx=new THREE.Box3();const mir=m.g.children.filter(c=>c.scale.y<0);mir.forEach(c=>c.visible=false);
 const st=SHOW.stage;const c=m.g.getWorldPosition(new THREE.Vector3());c.y+=.5;
 const fw=new THREE.Vector3(0,0,1).applyQuaternion(m.g.getWorldQuaternion(new THREE.Quaternion()));const si=new THREE.Vector3(fw.z,0,-fw.x);
 const kl=ser==='kart'?.42:(d.team&&/mx/i.test(d.team)?.85:1);
 const V={v:[4.6,.95,3.3,30],s:[0,.75,11,28],f:[7.2,.55,0,22],o:[3.2,3.4,3.6,34]}[view];
 const cam=new THREE.PerspectiveCamera(V[3],2,.1,100);cam.position.copy(c).addScaledVector(fw,V[0]*1.35*kl).addScaledVector(si,V[2]*(view==='s'?1:1.35)*kl);cam.position.y+=V[1]*kl;cam.lookAt(c.x,c.y,c.z);cam.updateMatrixWorld(true);
 const bg=SHOW.scene.background,sz=renderer.getSize(new THREE.Vector2()),pr=renderer.getPixelRatio();renderer.setPixelRatio(1);renderer.setSize(2000,1000,false);renderer.setRenderTarget(null);
 const out=[];for(const h of [0,0xffffff]){SHOW.scene.background=new THREE.Color(h);renderer.render(SHOW.scene,cam);out.push(renderer.domElement.toDataURL('image/png'))}
 SHOW.scene.background=bg;hid.forEach(o=>o.visible=true);renderer.setPixelRatio(pr);renderer.setSize(sz.x,sz.y);return out};1`);
const L=JSON.parse(await ev(`(()=>{const o=[];for(const s of ['f1','f2','kart']){setSeries(s,1);for(const t of Object.keys(TEAMS)){const d=ALL.filter(c=>c.team===t);if(d[0])o.push([s,d[0].code,t,(d[1]||{}).code||''])}}return JSON.stringify(o)})()`));
console.log(L.map(l=>l[0]+':'+l[2]).join(' '));
for(const [s,c1,t,c2] of L){if(only.length&&!only.includes(t))continue;for(const v of views){const zw=v==='v2',c=zw?c2:c1;if(!c)continue;const f=O+s+'_'+t+'_'+v;if(fs.existsSync(f+'1.png'))continue;const r=await ev(`window.__av('${s}','${c}','${zw?'v':v}')`);if(typeof r==='string'){console.log(r.slice(0,200));continue}
 r.forEach((u,i)=>fs.writeFileSync(f+i+'.png',Buffer.from(u.split(',')[1],'base64')))}}
await b.close();console.log('FERTIG')})().catch(e=>{console.log('ERR',String(e).slice(0,600));process.exit(1)})
