# baut index.html von wzA immer frisch aus dem Ausgangsstand + Bausteinen in wzA_src
import subprocess,json,os,re
R=r'C:/Users/robo7/Documents/AI Spiele/F1Racing/_bots/wzA'; Q='wzA_src/'
s=subprocess.run(['git','show','08bde06:index.html'],cwd=R,capture_output=True).stdout.decode('utf8').replace('\r\n','\n')
rd=lambda f:open(Q+f,encoding='utf8').read().rstrip('\n')+'\n'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
def block(a,z,b):   # von a (einschl.) bis z (ausschl.)
    global s
    i=s.index(a); assert s.count(a)==1,(s.count(a),a[:80]); j=s.index(z,i); s=s[:i]+b+s[j:]
rep('function horizonRing(',rd('kit.js')+'function horizonRing(')
# --- Singapur ---
bay=json.load(open('wzA_bay.json'))
block('const SG_BAY = [','// Kartbahnen: Streckenverlauf','const SG_BAY = '+json.dumps(bay,separators=(',',':'))+';   // Marina Reservoir (OSM, © OpenStreetMap-Mitwirkende, ODbL), um Strecke und schwimmende Plattform beschnitten\n')
rep("TRK.lake[0].map(([x, z]) => new THREE.Vector3(x, 0, z)), true, 'centripetal'), P = cv.getPoints(260).slice(0, -1).map(v => [v.x, v.z]);","TRK.lake[0].map(([x, z]) => new THREE.Vector3(x, 0, z)), true, 'centripetal'), P = TRK.lake[0]; void cv;")
rep('  const cv = new THREE.CatmullRomCurve3(TRK.lake[0].map(([x, z]) => new THREE.Vector3(x, 0, z)), true, \'centripetal\'), P = TRK.lake[0]; void cv;','  const P = TRK.lake[0];')
# Kaimauer mit Gehrung statt überlappender Streifen; keine schwebenden Lichtpunkte auf dem Wasser
i=s.index("      qp.push(ax - nx * w, 0.6, az - nz * w,"); j=s.index("      acc += l; if (acc > 24)",i)
s=s[:i]+"      { const k = (i + 1) % P.length, [a0, a1, b0, b1] = [KA[i], KA[k], KB[i], KB[k]]; qp.push(a0[0], .6, a0[1], a1[0], .6, a1[1], b0[0], .6, b0[1], b0[0], .6, b0[1], a1[0], .6, a1[1], b1[0], .6, b1[1]); for (const [u, v] of [[a0, a1], [b0, b1]]) kw.push(u[0], 0, u[1], v[0], 0, v[1], u[0], .6, u[1], u[0], .6, u[1], v[0], 0, v[1], v[0], .6, v[1]); void nx; void nz; void w; }\n"+s[j:]
rep("    const qp = [], kw = [], lampsP = []; let acc = 0;","    const KA = offsetPoly(P, 1.2), KB = offsetPoly(P, -1.2), qp = [], kw = [], lampsP = []; let acc = 0;")
i=s.index("    const sp = []; for (let k = 0; k < 900; k++)"); j=s.index("  else if (TRK.marina || TRK.lake)",i); s=s[:i]+"  }\n"+s[j:]
block("    // nur bauen, wenn die ganze Grundfläche (Kreis) frei von Strecke und Mauern ist\n","    // Sterne (wenige, Stadthimmel)\n",rd('sgp.js'))
rep("TRK.sgp, D2M = 111194.93;\n","TRK.sgp, D2M = 111194.93;\n")
block('    const grp = (x, z, rot = 0, merge = true) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rot; if (merge) g.userData.merge = true; trackGroup.add(g); return g; };\n    // verschiebt','    // =====','') if '    // verschiebt' in s else None
rep('// Kartbahnen: Streckenverlauf',rd('data_sgp.js')+'// Kartbahnen: Streckenverlauf')
for k in ('mc','baku'):
    if os.path.exists(Q+k+'.py'): exec(rd(k+'.py'))
rep("camera.lookAt(...f.t); camera.updateMatrixWorld(); }   // Testansicht","camera.lookAt(...f.t); if (f.fov) { camera.fov = f.fov; camera.updateProjectionMatrix(); } camera.updateMatrixWorld(); }   // Testansicht")
# Drei-Wege-Zusammenführung: gemeinsamer Stand (GM) + meine Änderungen seit dem letzten gemeinsamen Stand (GB)
GB,GM=open('wzA_stand.txt').read().split(); alt=lambda c:subprocess.run(['git','show',c+':index.html'],cwd=R,capture_output=True).stdout.decode('utf8').replace('\r\n','\n')
for n,t in (('n',s),('b',alt(GB)),('m',alt(GM))): open(f'wzA_3{n}.tmp','w',encoding='utf8',newline='').write(t)
z=subprocess.run(['git','merge-file','-p','wzA_3m.tmp','wzA_3b.tmp','wzA_3n.tmp'],capture_output=True); s=z.stdout.decode('utf8')
for n in 'nbm': os.remove(f'wzA_3{n}.tmp')
print('Konflikte',z.returncode)
for k,v in (('mc',"'mc'"),('sgp',"'sgp', 'nacht'"),('baku',"'baku'")):
    a='\n    '+k+': [],'
    if s.count(a)==1: s=s.replace(a,'\n    '+k+': ['+v+'],')
    else: print('WZ_BILD',k,s.count(a))
open(R+'/index.html','w',encoding='utf8',newline='').write(s.replace('\n','\r\n')); print('ok',len(s))
