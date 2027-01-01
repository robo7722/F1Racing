for(const e of document.querySelectorAll('body *')) if(e.children.length<4 && /Nur Werkzeuge geladen/.test(e.textContent)) e.style.display='none';
const weg=()=>{const D=window.__dev;for(const c of D.ALL){const q=Object.getOwnPropertyDescriptor(c,'mesh');if(q&&!q.get){D.scene.remove(c.mesh.g);if(c.mesh.label)c.mesh.label.visible=false}}};weg();
const V=__VIEWS__;for(const [n,v] of V){__view(...v);weg();await shot(n)}return V.length
