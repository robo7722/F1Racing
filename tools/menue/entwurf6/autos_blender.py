# Fahrzeugklasse als Diorama: vier Spielautos auf einem ausgeschnittenen Streckenstück
# python autos_blender.py <ordner mit autoexport-json> ziel.png [breite] [proben]
import bpy,json,base64,sys,math,random,io,os,numpy as np
from mathutils import Vector,Matrix
from PIL import Image
O,ZIEL=sys.argv[1]+'/',sys.argv[2];BR=int(sys.argv[3]) if len(sys.argv)>3 else 915;PR=int(sys.argv[4]) if len(sys.argv)>4 else 24
W=__file__.split('/tools/')[0];random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def stoff(n,c,rau=.7,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rau
    for a,w in k.items(): b.inputs[a.replace('_',' ')].default_value=w
    return m
def netz(n,v,f,m,par=None):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);me.materials.append(m);o.parent=par;return o
def bild(m,im,uvn='U'):
    t=m.node_tree;i=t.nodes.new('ShaderNodeTexImage');i.image=im;u=t.nodes.new('ShaderNodeUVMap');u.uv_map=uvn;t.links.new(u.outputs[0],i.inputs[0]);return i
def ar(s,d,n=0):
    a=np.frombuffer(base64.b64decode(s),d);return a.reshape(-1,n) if n else a
def auto(datei,lack,par,dreh=1):
    j=json.load(open(O+datei+'.json'));ims={}
    for k,u in j['tex'].items():
        if not u: continue
        p=O+k+'.png';open(p,'wb').write(base64.b64decode(u.split(',')[1]));ims[k]=bpy.data.images.load(p)
    for i,o in enumerate(j['out']):
        P=ar(o['p'],'f4',3);ix=ar(o['ix'],'u4') if o['ix'] else np.arange(len(P));n=len(ix)//3
        if o['tr'] and o['op']<.5 or n<1: continue
        me=bpy.data.meshes.new(datei);Q=np.c_[P[:,0],-P[:,2],P[:,1]].astype('f4')
        me.from_pydata(Q.tolist(),[],ix[:n*3].reshape(-1,3).tolist())
        if o['uv']:
            U=ar(o['uv'],'f4',2);l=me.uv_layers.new(name='U');ii=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',ii);l.data.foreach_set('uv',U[ii].ravel())
        h=o['c'];lin=lambda c:(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)
        c=[lin((h>>s&255)/255) for s in(16,8,0)]
        m=stoff('a',c,max(.18,min(o.get('ro') or .5,.9)),Metallic=0);b=m.node_tree.nodes['Principled BSDF'];q=None
        if o['uvb'] and lack and i==0:
            pf=O+lack+'.png';Image.open(W+'/liveries/textur/'+lack+'.webp').convert('RGB').save(pf);q=bild(m,bpy.data.images.load(pf)).outputs[0];b.inputs['Roughness'].default_value=.28;b.inputs['Coat Weight'].default_value=.6
        elif o['vc']:
            K=ar(o['vc'],'f4',3);a=me.color_attributes.new('F','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[K,np.ones(len(K))].astype('f4').ravel());v=m.node_tree.nodes.new('ShaderNodeVertexColor');v.layer_name='F';q=v.outputs[0]
        if o['map'] in ims and not (o['uvb'] and lack and i==0) and q is None:
            q=bild(m,ims[o['map']]).outputs[0]
            if h!=0xffffff:
                x=m.node_tree.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs['Factor'].default_value=1;x.inputs['B'].default_value=(*c,1);m.node_tree.links.new(q,x.inputs['A']);q=x.outputs['Result']
        if q: m.node_tree.links.new(q,b.inputs['Base Color'])
        me.materials.append(m);ob=bpy.data.objects.new(datei,me);sc.collection.objects.link(ob);ob.parent=par
        bpy.context.view_layer.objects.active=ob;ob.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=.0004);bpy.ops.object.mode_set(mode='OBJECT');bpy.ops.object.shade_auto_smooth(angle=.7);ob.select_set(False)
def klassiker(name,laenge,par):
    vor=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=W+'/modelle/klassiker/'+name+'.glb');neu=[o for o in bpy.data.objects if o not in vor]
    bpy.context.view_layer.update();ec=[o.matrix_world@Vector(c) for o in neu if o.type=='MESH' for c in o.bound_box]
    lo=Vector(min(e[k] for e in ec) for k in range(3));hi=Vector(max(e[k] for e in ec) for k in range(3));print(name,[round(x,2) for x in (*lo,*hi)],len(neu))
    d=hi-lo;s=laenge/max(d.x,d.y);w=bpy.data.objects.new('kw',None);sc.collection.objects.link(w);w.parent=par
    for o in neu:
        if o.parent is None: o.parent=w
    w.scale=(s,)*3;mi=(lo+hi)/2;w.location=(-mi.x*s,-mi.y*s,-lo.z*s)
AUTOS=[('f1',-7.6),('f2',-2.7),('kart',1.5),('alt',5.6)]
WI=math.radians(38)   # Autos schräg zur Bahn, Nase zum Betrachter
for n,x in AUTOS:
    e=bpy.data.objects.new(n,None);sc.collection.objects.link(e);e.location=(x,(0,.1,-.5,.1)[[a for a,_ in AUTOS].index(n)],.02);e.rotation_euler.z=WI if n!='x' else 0
    if n=='f1': auto('f1_FER','FER',e)
    if n=='f2': auto('f2_F2_INV','F2_INV',e)
    if n=='kart': auto('kart_K_NOV',None,e)
    if n=='alt': klassiker('lotus49c',4.3,e)
# ---------- Streckenstück: Schichten, Belag, Randstein, Wiese
def block(x0,x1,y0,y1,z0,z1,m,f=.0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.scale=(x1-x0,y1-y0,z1-z0);bpy.ops.object.transform_apply(location=False,scale=True);o.data.materials.append(m)
    if f: b=o.modifiers.new('b','BEVEL');b.width=f;b.segments=3
    return o
def korn(m,g,s,dist=.02):
    t=m.node_tree;co=t.nodes.new('ShaderNodeTexCoord');no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=g;no.inputs['Detail'].default_value=6;t.links.new(co.outputs['Object'],no.inputs[0]);bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=s;bu.inputs['Distance'].default_value=dist;t.links.new(no.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']);return m
X0,X1=-11.5,8.9
asp=korn(stoff('asphalt',(.055,.057,.06),.85),40,.35);kar=korn(stoff('erde',(.30,.17,.09),.95),6,.6,.06);un=stoff('unterbau',(.42,.40,.36),.9);ho=stoff('holz',(.62,.45,.28),.55)
rot=stoff('rot',(.72,.012,.008),.45);ws=stoff('weiss',(.86,.86,.84),.5);gr=korn(stoff('gras',(.075,.17,.035),.95),30,.9,.05)
block(X0,X1,-4.2,4.2,-.16,0,asp,.01);block(X0,X1,-6.6,8.6,-.42,-.16,un);block(X0,X1,-6.6,8.6,-1.15,-.42,kar);block(X0-.35,X1+.35,-6.95,8.95,-1.6,-1.15,ho,.05)
for y in(-4.02,4.02): block(X0,X1,y-.08,y+.08,0,.012,ws)
n=17;d=(X1-X0)/n
for i in range(n):
    for a,b in((-5.1,-4.2),(4.2,5.1)): block(X0+i*d,X0+(i+1)*d,a,b,-.16,.07,rot if i%2 else ws,.02)
for a,b in((-6.6,-5.1),(5.1,8.6)): block(X0,X1,a,b,-.16,.03,gr)
# Halme
v=[];f=[]
for _ in range(60000):
    y=random.uniform(-6.58,-5.12) if random.random()<.42 else random.uniform(5.12,8.58);x=random.uniform(X0+.02,X1-.02);w=random.random()*3.14;h=random.uniform(.05,.14);k=len(v);c,s=math.cos(w)*.012,math.sin(w)*.012
    v+=[(x-c,y-s,.02),(x+c,y+s,.02),(x+random.uniform(-.04,.04),y+random.uniform(-.04,.04),.03+h)];f.append((k,k+1,k+2))
netz('halme',v,f,stoff('halm',(.11,.24,.05),.8))
# Leitplanke hinten
pl=stoff('planke',(.62,.64,.66),.35,Metallic=.7)
for z in(.35,.72): block(X0,X1,6.62,6.70,z,z+.27,pl,.06)
for i in range(11): x=X0+.5+i*(X1-X0-1)/10;block(x-.06,x+.06,6.7,6.84,0,1.0,pl)
# ---------- Raum, Licht, Kamera
bg=(.60,.70,.76);bo=stoff('raum',bg,.9);bpy.ops.mesh.primitive_plane_add(size=900,location=(0,0,-1.6));bpy.context.object.data.materials.append(bo)
wo=bpy.data.worlds.new('w');sc.world=wo;wo.use_nodes=True;wo.node_tree.nodes['Background'].inputs[0].default_value=(*[c**.8 for c in bg],1);wo.node_tree.nodes['Background'].inputs[1].default_value=.55
def licht(ty,e,ri,c,**k):
    s=bpy.data.lights.new('s',ty);s.energy=e;s.color=c
    for a,w in k.items(): setattr(s,a,w)
    o=bpy.data.objects.new('s',s);sc.collection.objects.link(o);o.location=Vector(ri)*14;o.rotation_euler=Vector(ri).to_track_quat('Z','Y').to_euler()
licht('SUN',5.6,(-.75,-.45,.72),(1,.90,.76),angle=math.radians(2.2));licht('AREA',900,(.3,.5,.9),(.95,.97,1),size=9)
ca=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',ca);sc.collection.objects.link(co);sc.camera=co;ca.lens=70
a=Vector((-1.2,-43,15.5));z=Vector((-1.2,0,1.3));co.location=a;co.rotation_euler=(a-z).to_track_quat('Z','Y').to_euler();ca.dof.use_dof=True;ca.dof.focus_distance=(a-z).length;ca.dof.aperture_fstop=.35
sc.render.engine='CYCLES';sc.cycles.samples=PR;sc.cycles.use_denoising=True;sc.cycles.max_bounces=7;sc.cycles.use_adaptive_sampling=True
sc.render.resolution_x=BR;sc.render.resolution_y=round(BR*412/915);sc.view_settings.view_transform='AgX'
try: sc.view_settings.look='AgX - High Contrast'
except Exception: pass
sc.render.filepath=ZIEL;sc.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
