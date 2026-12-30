# Nach wand.py: Studioboden mit echtem Spiegelbild, LED-Shader, Dunst (P48)
p='/tmp/claude-0/s/252742676029/scratchpad/v330/index.html'
s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
def cut(a,e,b):
    global s
    i=s.index(a); assert s.count(a)==1,a; j=s.index(e,i); s=s[:i]+b+s[j:]
cut("  const floor = new THREE.Mesh(new THREE.CircleGeometry(40, 96)","\n","  const floor = new THREE.Mesh(new THREE.CircleGeometry(40, 96).rotateX(-Math.PI / 2), studioBoden()); sc.add(floor); SHOW.floor = floor;")
r("new THREE.MeshBasicMaterial({ map: tx, fog: false, toneMapped: false })","studioWand(tx)")
r("SHOW.wall = { cv, tx };","SHOW.wall = { cv, tx }; SHOW.floor.material.uniforms.wand.value = tx;")
i=s.index("    // Bewegung auf der Wand: zwei schräge"); j=s.index("  // Alles (Raum, Licht, Autos) hängt an EINER",i)
s=s[:i]+"    studioDunst(sc); }\n"+s[j:]
r("  if (SHOW.sweep) SHOW.sweep.offset.x = (SHOW.sweep.offset.x - dt * 0.035) % 1;","  STU.t.value = t;")
i=s.index("function showroomMirror(m) {"); j=s.index("\n",i); s=s[:i]+"function showroomMirror(m) {}   /* seit P48: echtes Spiegelbild in studioZeichnen() */"+s[j:]
r("renderer.render(SHOW.scene, SHOW.cam);","studioZeichnen();",3)
js=r'''
/* ---- Studio: LED-Wand, spiegelnder Boden, Dunst (P48) ----
   Spiegelbild: die Bühne wird mit einer am Boden gespiegelten Kamera in ein kleineres Bild gezeichnet (statt einer zweiten, falsch beleuchteten Autokopie unter dem Boden).
   Der Boden liest es am eigenen Bildpunkt; die Tiefe sagt, wie weit das Gespiegelte entfernt ist: am Reifen scharf, nach oben immer weicher. */
const STU = { t: { value: 0 }, farbe: { value: new THREE.Color(0xe10600) }, auto: { value: [new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, 0, 0)] }, rt: null, cam: null };
const STU_VS = 'varying vec2 vUv; varying vec3 vP; varying float vZ; void main() { vUv = uv; vP = position; vec4 m = modelViewMatrix * vec4(position, 1.); vZ = -m.z; gl_Position = projectionMatrix * m; }';
function studioWand(tx) { return new THREE.ShaderMaterial({ uniforms: { map: { value: tx }, t: STU.t }, vertexShader: STU_VS, toneMapped: false, fragmentShader: `
  uniform sampler2D map; uniform float t; varying vec2 vUv; varying vec3 vP; varying float vZ;
  void main() {
    const vec2 N = vec2(880., 275.); vec2 g = vUv * N, f = fract(g) - .5; float fw = max(fwidth(g.x), fwidth(g.y));
    vec3 a = texture2D(map, (floor(g) + .5) / N).rgb, b = texture2D(map, vUv).rgb;
    float r = length(f), p = smoothstep(.47, .47 - clamp(fw, .1, .4), r) * (1.38 - 1.2 * r * r), k = smoothstep(.42, .85, fw);   /* einzelne Leuchtpunkte, in der Ferne glatt (kein Flimmern) */
    vec3 c = mix(a * p, b * .74, k);
    vec3 h = textureLod(map, vUv, 3.5).rgb * .10 + textureLod(map, vUv, 5.5).rgb * .08; { float hm = min(h.r, min(h.g, h.b)); h = max(vec3(0.), h - hm * .9); }   /* Lichtschein auf den Platten rund um helle Flächen */
    float q = vUv.x * 1.0 + vUv.y * .13 - t * .035, s1 = fract(q), s2 = fract(q * 1. + .55), sw = exp(-pow((s1 - .5) / .085, 2.)) + .5 * exp(-pow((s2 - .5) / .03, 2.));   /* wandernde Lichtbänder wie bisher */
    c += h + (c * .38 + mix(p, .7, k) * vec3(.004, .0045, .006)) * sw; c = max(vec3(0.), mix(vec3(dot(c, vec3(.2126, .7152, .0722))), c, 1.14));
    gl_FragColor = vec4(c, 1.);
    #include <colorspace_fragment>
  }` }); }
function studioBoden() { return new THREE.ShaderMaterial({ uniforms: { bild: { value: null }, tiefe: { value: null }, wand: { value: null }, res: { value: new THREE.Vector2(1, 1) }, nf: { value: new THREE.Vector2(.5, 400) }, px: { value: 1 }, t: STU.t, auto: STU.auto }, vertexShader: STU_VS, toneMapped: false, fragmentShader: `
  uniform sampler2D bild, tiefe, wand; uniform vec2 res, nf; uniform float px, t; uniform vec3 auto_[2]; varying vec2 vUv; varying vec3 vP; varying float vZ;
  float h1(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
  float vn(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h1(i), h1(i + vec2(1, 0)), f.x), mix(h1(i + vec2(0, 1)), h1(i + 1.), f.x), f.y); }
  float weit(vec2 u) { float z = texture2D(tiefe, u).x * 2. - 1.; return 2. * nf.x * nf.y / (nf.y + nf.x - z * (nf.y - nf.x)); }
  void main() {
    vec2 u = gl_FragCoord.xy / res; u.y = 1. - u.y;
    float gr = vn(vP.xz * 1.7) * .6 + vn(vP.xz * 5.3) * .4;                       /* geschliffener Boden: Glanz wechselt leicht */
    float d = 0.; for (int i = 0; i < 4; i++) { vec2 o = vec2(float(i) - 1.5, (float(i) - 1.5) * 2.) * 2.5 / res; d += min(weit(u + o) - vZ, 14.); } d = max(0., d * .25);
    float rad = d / (vZ + d) * px * (.0015 + .0026 * gr);                            /* Streukegel in Bildpunkten */
    float lod = log2(max(1., rad * .42)), w0 = h1(gl_FragCoord.xy) * 6.283; vec3 c = vec3(0.); float W = 0.;
    for (int i = 0; i < 10; i++) { float a = w0 + float(i) * 2.39996, q = sqrt((float(i) + .5) / 10.); vec2 o = vec2(cos(a), sin(a) * 2.6) * q * rad / res; vec2 v = clamp(u + o, .002, .998); c += min(textureLod(bild, v, lod).rgb, vec3(3.)); W += 1.; }
    c /= W; c = c / (1. + c * .25);
    vec3 V = normalize(cameraPosition - (modelM * vec4(vP, 1.)).xyz); float fr = .46 + .45 * pow(1. - clamp(V.y, 0., 1.), 4.);
    c *= fr * (.82 + .28 * gr) * mix(1., .62, smoothstep(2., 11., d));
    /* Licht der LED-Wände auf dem Boden */
    float d1 = max(.05, vP.z + 6.5), d2 = max(.05, 8.5 - vP.x);
    vec3 l1 = textureLod(wand, vec2((vP.x + 22.) / 44., .22), 6.).rgb, l2 = textureLod(wand, vec2((vP.z - 1.6 + 22.) / 44., .22), 6.).rgb;
    vec3 sp = l1 * .10 / (1. + d1 * d1 * .10) + l2 * .10 / (1. + d2 * d2 * .10);
    float ao = 1.; for (int i = 0; i < 2; i++) { vec2 e = abs(vP.xz - auto_[i].xy) - vec2(2.5, .75); ao = min(ao, mix(1., smoothstep(-.35, .7, length(max(e, 0.)) + min(max(e.x, e.y), 0.)), auto_[i].z)); }
    vec2 fu = abs(fract(vP.xz / 2.4 + .5) - .5) * 2.4; float fuge = smoothstep(.004, .012 + fwidth(vP.x) , min(fu.x, fu.y));
    c = (c + (sp * (.7 + .6 * gr) + vec3(.0007, .0008, .0011)) * ao) * mix(.62, 1., fuge);
    c += (h1(gl_FragCoord.xy + 7.) - .5) * .0012;
    gl_FragColor = vec4(max(c, 0.), 1.);
    #include <colorspace_fragment>
  }`.replace(/auto_/g, 'wagen').replace('uniform vec2 res', 'uniform mat4 modelM; uniform vec2 res') }); }
function studioDunst(sc) { // Dunst am Fuß der Wände in Teamfarbe und langsam treibende Staubteilchen im Licht
  const m = new THREE.ShaderMaterial({ uniforms: { t: STU.t, farbe: STU.farbe }, vertexShader: STU_VS, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false, fragmentShader: `
  uniform float t; uniform vec3 farbe; varying vec2 vUv; varying vec3 vP; varying float vZ;
  float h1(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
  float vn(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h1(i), h1(i + vec2(1, 0)), f.x), mix(h1(i + vec2(0, 1)), h1(i + 1.), f.x), f.y); }
  void main() { vec2 p = vP.xy * vec2(.35, .9); float n = vn(p + vec2(t * .10, -t * .04)) * .6 + vn(p * 2.3 - vec2(t * .16, 0.)) * .4;
    float a = exp(-vUv.y * 5.) * smoothstep(.15, .95, n) * (1. - vUv.y);
    gl_FragColor = vec4((farbe * 1.05 + .015) * a * .085, 1.);
    #include <colorspace_fragment>
  }` });
  const g = new THREE.PlaneGeometry(44, 3.4); const a = new THREE.Mesh(g, m), b = new THREE.Mesh(g, m); a.position.set(0, 1.7, -5.6); b.position.set(7.6, 1.7, 1.6); b.rotation.y = -Math.PI / 2; sc.add(a, b);
  const n = 110, P = new Float32Array(n * 3); for (let i = 0; i < n; i++) { P[i * 3] = -9 + Math.random() * 16; P[i * 3 + 1] = Math.random() * 3.2; P[i * 3 + 2] = -5 + Math.random() * 11; }
  const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(P, 3));
  const st = new THREE.Points(pg, new THREE.ShaderMaterial({ uniforms: { t: STU.t, farbe: STU.farbe, h: { value: 1 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false,
    vertexShader: 'uniform float t, h; varying float a; void main() { vec3 p = position; float k = fract(p.x * 7.31); p.y = mod(p.y + t * (.02 + .04 * k), 3.2); p.x += sin(t * .2 + k * 40.) * .4; p.z += cos(t * .17 + k * 30.) * .3; a = (.35 + .65 * sin(t * (.5 + k) + k * 50.) * .5 + .3) * smoothstep(0., .3, p.y) * smoothstep(3.2, 2.4, p.y); gl_Position = projectionMatrix * modelViewMatrix * vec4(p, 1.); gl_PointSize = h * (.0022 + .004 * k * k); }',
    fragmentShader: 'uniform vec3 farbe; varying float a; void main() { float r = length(gl_PointCoord - .5) * 2.; gl_FragColor = vec4((farbe * .5 + .5) * a * .5 * smoothstep(1., .1, r), 1.); }' }));
  st.frustumCulled = false; sc.add(st); SHOW.staub = st; }
function studioZeichnen() { const sc = SHOW.scene, cam = SHOW.cam, fl = SHOW.floor, U = fl.material.uniforms, v = renderer.getDrawingBufferSize(new THREE.Vector2()), w = Math.max(2, Math.round(v.x * .5)), h = Math.max(2, Math.round(v.y * .5));
  if (!STU.rt) { STU.rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, depthTexture: new THREE.DepthTexture(w, h, THREE.UnsignedIntType) }); STU.cam = new THREE.PerspectiveCamera(); STU.cam.matrixAutoUpdate = STU.cam.matrixWorldAutoUpdate = false; STU.S = new THREE.Matrix4().makeScale(1, -1, 1); }
  if (STU.rt.width !== w || STU.rt.height !== h) STU.rt.setSize(w, h);
  sc.updateMatrixWorld(); cam.updateMatrixWorld(); const c = STU.cam; c.near = cam.near; c.far = cam.far;
  c.matrixWorld.copy(STU.S).multiply(cam.matrixWorld).multiply(STU.S); c.matrixWorldInverse.copy(c.matrixWorld).invert(); c.projectionMatrix.copy(cam.projectionMatrix); c.projectionMatrix.elements[9] *= -1; c.projectionMatrixInverse.copy(c.projectionMatrix).invert();
  if (SHOW.wall && SHOW.wall.c1) STU.farbe.value.set(SHOW.wall.c1);
  const A = STU.auto.value; for (let i = 0; i < 2; i++) { const m = (SHOW.old || SHOW.cars)[i]; if (m && m.g.visible) A[i].set(m.g.position.x, m.g.position.z, 1); else A[i].z = 0; }
  const su = renderer.shadowMap.autoUpdate, rt0 = renderer.getRenderTarget(); fl.visible = false; if (SHOW.staub) SHOW.staub.visible = false;
  renderer.setRenderTarget(STU.rt); renderer.render(sc, c); renderer.setRenderTarget(rt0);
  fl.visible = true; if (SHOW.staub) { SHOW.staub.visible = true; SHOW.staub.material.uniforms.h.value = v.y * 1.6; }
  U.bild.value = STU.rt.texture; U.tiefe.value = STU.rt.depthTexture; U.res.value.copy(v); U.nf.value.set(cam.near, cam.far); U.px.value = cam.projectionMatrix.elements[5] * v.y * .5; U.modelM.value.copy(fl.matrixWorld);
  renderer.shadowMap.autoUpdate = false; renderer.render(sc, cam); renderer.shadowMap.autoUpdate = su; }   /* Schatten nur einmal je Bild */
'''
js=js.replace("t: STU.t, auto: STU.auto }","t: STU.t, wagen: STU.auto, modelM: { value: new THREE.Matrix4() } }")
r("function initShowroom() {",js.strip('\n')+"\nfunction initShowroom() {")
open(p,'w',encoding='utf8').write(s)
