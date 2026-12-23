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
rep('function horizonRing(',rd('kit.js')+rd('jacht.js')+'function horizonRing(')
# --- Singapur ---
bay=json.load(open('wzA_bay.json'))
import math
def rund(P,r=5):   # Uferknicke ausrunden (Bogen statt Ecke), Lage der Kante bleibt
    o=[]; n=len(P)
    for i in range(n):
        a,p,c=P[i-1],P[i],P[(i+1)%n]; u=(a[0]-p[0],a[1]-p[1]); v=(c[0]-p[0],c[1]-p[1]); lu=math.hypot(*u) or 1; lv=math.hypot(*v) or 1; w=math.degrees(math.acos(max(-1,min(1,-(u[0]*v[0]+u[1]*v[1])/lu/lv)))); d=min(r,lu*.4,lv*.4)
        if w<14 or d<.8: o.append(p); continue
        A=(p[0]+u[0]/lu*d,p[1]+u[1]/lu*d); B=(p[0]+v[0]/lv*d,p[1]+v[1]/lv*d)
        for t in ((0,1) if w<35 else (0,.33,.67,1)): o.append([round((1-t)**2*A[0]+2*t*(1-t)*p[0]+t*t*B[0],1),round((1-t)**2*A[1]+2*t*(1-t)*p[1]+t*t*B[1],1)])
    return o
bay=rund(bay); print('Ufer',len(bay))
block('const SG_BAY = [','// Kartbahnen: Streckenverlauf','const SG_BAY = '+json.dumps(bay,separators=(',',':'))+';   // Marina Reservoir (OSM, © OpenStreetMap-Mitwirkende, ODbL), um Strecke und schwimmende Plattform beschnitten\n')
rep("TRK.lake[0].map(([x, z]) => new THREE.Vector3(x, 0, z)), true, 'centripetal'), P = cv.getPoints(260).slice(0, -1).map(v => [v.x, v.z]);","TRK.lake[0].map(([x, z]) => new THREE.Vector3(x, 0, z)), true, 'centripetal'), P = TRK.lake[0]; void cv;")
rep('  const cv = new THREE.CatmullRomCurve3(TRK.lake[0].map(([x, z]) => new THREE.Vector3(x, 0, z)), true, \'centripetal\'), P = TRK.lake[0]; void cv;','  const P = TRK.lake[0];')
# Kaimauer mit Gehrung statt überlappender Streifen; keine schwebenden Lichtpunkte auf dem Wasser
i=s.index("      qp.push(ax - nx * w, 0.6, az - nz * w,"); j=s.index("      acc += l; if (acc > 24)",i)
s=s[:i]+"      { const k = (i + 1) % P.length, [a0, a1, b0, b1] = [KA[i], KA[k], KB[i], KB[k]]; qp.push(a0[0], .6, a0[1], a1[0], .6, a1[1], b0[0], .6, b0[1], b0[0], .6, b0[1], a1[0], .6, a1[1], b1[0], .6, b1[1]); for (const [u, v] of [[a0, a1], [b0, b1]]) kw.push(u[0], 0, u[1], v[0], 0, v[1], u[0], .6, u[1], u[0], .6, u[1], v[0], 0, v[1], v[0], .6, v[1]); void nx; void nz; void w; }\n"+s[j:]
rep("    const qp = [], kw = [], lampsP = []; let acc = 0;","    const KA = offsetPoly(P, 1.2), KB = offsetPoly(P, -1.2), qp = [], kw = [], lampsP = []; let acc = 0;")
i=s.index("    const sp = []; for (let k = 0; k < 900; k++)"); j=s.index("  else if (TRK.marina || TRK.lake)",i); s=s[:i]+"  }\n"+s[j:]
rep('lam({ color: 0xb8b2a6, side: THREE.DoubleSide })','lam({ map: TEX.pflaster || null, color: 0x6f6c66, side: THREE.DoubleSide })'); rep('lam({ color: 0x8a8478, side: THREE.DoubleSide })','lam({ color: 0x4f4c47, side: THREE.DoubleSide })')
rep("qg.setAttribute('position', new THREE.Float32BufferAttribute(qp, 3)); qg.computeVertexNormals();\n    trackGroup.add(new THREE.Mesh(qg, lam({ map","qg.setAttribute('position', new THREE.Float32BufferAttribute(qp, 3)); { const u = []; for (let i = 0; i < qp.length; i += 3) u.push(qp[i] / 3, qp[i + 2] / 3); qg.setAttribute('uv', new THREE.Float32BufferAttribute(u, 2)); } qg.computeVertexNormals();\n    trackGroup.add(new THREE.Mesh(qg, lam({ map")
block("    // nur bauen, wenn die ganze Grundfläche (Kreis) frei von Strecke und Mauern ist\n","    // Sterne (wenige, Stadthimmel)\n",rd('sgp.js'))
rep("TRK.sgp, D2M = 111194.93;\n","TRK.sgp, D2M = 111194.93;\n")
block('    const grp = (x, z, rot = 0, merge = true) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rot; if (merge) g.userData.merge = true; trackGroup.add(g); return g; };\n    // verschiebt','    // =====','') if '    // verschiebt' in s else None
rep('// Kartbahnen: Streckenverlauf',rd('data_sgp.js')+'// Kartbahnen: Streckenverlauf')
for k in ('mc','baku'):
    if os.path.exists(Q+k+'.py'): exec(rd(k+'.py'))
rep("camera.lookAt(...f.t); camera.updateMatrixWorld(); }   // Testansicht","camera.lookAt(...f.t); if (f.fov) { camera.fov = f.fov; camera.updateProjectionMatrix(); } camera.updateMatrixWorld(); }   // Testansicht")
# Drei-Wege-Zusammenführung: gemeinsamer Stand (GM) + meine Änderungen seit dem letzten gemeinsamen Stand (GB)
import sys
if len(sys.argv)>1: open('wzA_schnapp.txt','w',encoding='utf8',newline='').write(s); print('Schnappschuss'); sys.exit()   # nach jedem Merge einmal: Stand meiner Quellen im gemeinsamen Stand
GM=open('wzA_stand.txt').read().split()[-1]; alt=lambda c:subprocess.run(['git','show',c+':index.html'],cwd=R,capture_output=True).stdout.decode('utf8').replace('\r\n','\n')
for n,t in (('n',s),('b',open('wzA_schnapp.txt',encoding='utf8',newline='').read()),('m',alt(GM))): open(f'wzA_3{n}.tmp','w',encoding='utf8',newline='').write(t)
z=subprocess.run(['git','merge-file','-p','wzA_3m.tmp','wzA_3b.tmp','wzA_3n.tmp'],capture_output=True); s=z.stdout.decode('utf8')
for n in 'nbm': os.remove(f'wzA_3{n}.tmp')
print('Konflikte',z.returncode)
if z.returncode: open('wzA_konflikt.html','w',encoding='utf8').write(s); sys.exit(1)
def rep2(a,b):   # nach dem Zusammenführen; schon enthalten = nichts zu tun
    global s
    if s.count(b)==1: return
    if s.count(a)==1: s=s.replace(a,b)
    else: assert s.count(b)==1,(s.count(a),a[:80])
rep2("      if (TRK.mc && (demH(cxp, czp) > 300 ||","      if (TRK.belegt && TRK.belegt(cxp, czp)) continue;   /* Kartengebiet: dort stehen die echten Häuser */\n      if (TRK.mc && (demH(cxp, czp) > 300 ||")
rep2("  sgp: { name: 'Singapur',","  sgp: { sitz: [0x3e878c, 0x54989a], name: 'Singapur',")
rep2("color: new THREE.Color(0.3, 0.28, 0.25), transparent: true, depthWrite: false","color: TRK.sgp ? new THREE.Color(0.24, 0.245, 0.25) : new THREE.Color(0.3, 0.28, 0.25), transparent: true, depthWrite: false")
rep2("TRK === TRACKS.mc) grp.userData.ohneDach = grp.userData.sockel = true;","TRK === TRACKS.mc) grp.userData.ohneDach = true;")
rep2("const rock = clamp((0.6 - ny) / 0.2, 0, 1) * clamp((y - 250) / 120, 0, 1);","const rock = clamp((0.86 - ny + nz * .06) / 0.2, 0, 1) * clamp((y - 170) / 150, 0, 1) * .85;")
s=s.replace("new THREE.MeshStandardMaterial({ color: 0x1b5a7a, roughness: .1, metalness: .3, envMapIntensity: 1.3 })","new THREE.MeshStandardMaterial({ color: 0x173f58, roughness: .12, metalness: .3, envMapIntensity: 1.1 })")
rep2("sgp: { b: 40, c: 15, t: [1, 1, 2],","sgp: { b: 45, c: 15, t: [-2, 0, 5],")
rep2("sky: [0x03060f, 0x0b1428, 0x22263a], fog: 0x161c2a, fogNear: 380, fogFar: 3200, sunDir: [-0.3, 0.6, 0.4], sunCol: 0xa8b8ff, sunI: 0.3,","sky: [0x030406, 0x07090e, 0x241f1b], fog: 0x171513,   /* nach Nachtfotos (tools/vorlagen/nacht/n0, n1): fast schwarzer, neutraler Himmel, schwacher warmer Stadtschein */ fogNear: 380, fogFar: 3200, sunDir: [-0.3, 0.6, 0.4], sunCol: 0xc6c6c8, sunI: 0.28,")
rep2("clouds: [0.25, .6, 1, 0], cloudCol: 0x2a2e40,\n    hemi: [0x8a94b8, 0x3a3226, 0.7], flood: 4.6,","clouds: [0.1, .6, 1, 0], cloudCol: 0x1c1b1e,\n    hemi: [0x98969a, 0x34322f, 0.66], flood: 4.6,")
rep2("look: { sh: [0.85, 1.03, 1.1], hi: [1.11, 1.01, 0.85], sat: 1.12, con: 1.16, vig: .36, tint: [1.0, 1.02, .98], lift: [0, .006, .008], bloom: .4, thr: 1.05, rad: .45, warm: .12, fade: [0, .006, .016], grain: .016 }","look: { sh: [0.97, 0.99, 1.03], hi: [1.01, 1.0, 0.985], sat: 1.08, con: 1.13, vig: .34, tint: [1.0, 1.0, .99], lift: [.002, .003, .003], bloom: .38, thr: 1.05, rad: .45, warm: -.08, fade: [.002, .003, .005], grain: .016 }")
open(R+'/index.html','w',encoding='utf8',newline='').write(s.replace('\n','\r\n')); print('ok',len(s))
