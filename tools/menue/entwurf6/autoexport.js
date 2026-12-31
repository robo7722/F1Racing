// node autoexport.js <ordner>: Spielautos als Rohnetze (Lage, UV, Farbe) für modell_blender/auto_blender
const {spiel}=require('/home/user/F1Racing/tools/textur/spiel.js');const fs=require('fs');const O=process.argv[2]+'/';
(async()=>{const {b,p,ev}=await spiel({w:915,h:412,dpr:1,query:'?qc=none'});
await p.waitForFunction(()=>typeof window.__race==='function',null,{timeout:300000});await p.waitForTimeout(1500);
await ev(`window.__noPre=true;window.__noWarm=true;S.sound=false;S.music=false;1`);
await ev(`window.__ax=async(ser,ti)=>{if(SER!==ser)setSeries(ser,1);const d=ALL.find(c=>c.team===ti)||ALL[0];S.driver=d.code;
 if(HIST_CAR[d.team]&&!HIST.tpl[d.team])await histLoad(d.team);SHOW.team=null;showroomTeam(d.team);await new Promise(r=>setTimeout(r,2500));
 const m=SHOW.cars.find(x=>x.code===d.code)||SHOW.cars[0];m.g.visible=true;m.g.updateMatrixWorld(true);const inv=m.g.matrixWorld.clone().invert(),out=[],tex={};
 const b64=a=>{const u=new Uint8Array(a.buffer,a.byteOffset,a.byteLength);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)};
 const bild=t=>{if(!t||!t.image)return null;if(tex[t.uuid]===undefined){try{const im=t.image,c=document.createElement('canvas');const k=Math.min(1,2048/im.width);c.width=im.width*k;c.height=im.height*k;c.getContext('2d').drawImage(im,0,0,c.width,c.height);tex[t.uuid]=c.toDataURL('image/png')}catch(e){tex[t.uuid]=null}}return tex[t.uuid]?t.uuid:null};
 const v=new THREE.Vector3();
 const gehe=(o,sp)=>{if(!o.visible)return;if(o.scale.y<0)return;if(o.isMesh&&o.geometry.attributes.position){const g=o.geometry,P=g.attributes.position,M=inv.clone().multiply(o.matrixWorld);const a=new Float32Array(P.count*3);
  for(let i=0;i<P.count;i++){v.fromBufferAttribute(P,i).applyMatrix4(M);a.set([v.x,v.y,v.z],i*3)}
  const mt=Array.isArray(o.material)?o.material[0]:o.material,ub=g.attributes.uvB||g.attributes.uv,U=mt.userData&&mt.userData.U||{};let tn=null,lk=[];
  for(const k in U){const w=U[k]&&U[k].value;if(w&&w.isTexture)lk.push(k+':'+(w.image?w.image.width:0)+':'+(bild(w)||''))}
  const ix=g.index?new Uint32Array(g.index.array):null,co=g.attributes.color;
  out.push({n:o.name,mn:mt.name,p:b64(a),uv:ub?b64(new Float32Array(ub.array)):null,uvb:!!g.attributes.uvB,ix:ix?b64(ix):null,c:mt.color?mt.color.getHex():0,me:mt.metalness,ro:mt.roughness,op:mt.opacity,tr:mt.transparent,map:bild(mt.map),vc:co&&mt.vertexColors?b64(new Float32Array(Array.from({length:co.count*3},(_,i)=>co.getComponent(i/3|0,i%3)))):null,lk,cls:g.userData.cls?b64(new Uint8Array(g.userData.cls)):null,det:mt.metalnessMap?1:0})}
  for(const c of o.children)gehe(c)};
 gehe(m.g);return JSON.stringify({code:d.code,team:d.team,out,tex})};1`);
for(const [s,t] of JSON.parse(process.argv[3]||'[["f1","FER"],["f2",""],["kart",""],["f1","H12"]]')){try{const tt=t||await ev(`(()=>{setSeries('${s}',1);return ALL[0].team})()`);const r=await ev(`window.__ax('${s}','${tt}')`);fs.writeFileSync(O+s+'_'+tt+'.json',r);const j=JSON.parse(r);console.log(s,j.team,j.code,j.out.length,(r.length/1e6).toFixed(1)+'MB')}catch(e){console.log('ERR',s,t,String(e).slice(0,300))}}
await b.close()})().catch(e=>{console.log('ERR',String(e).slice(0,500));process.exit(1)})
