# Streckenmodell als fotografiertes Architekturmodell (Blender Cycles).
# Aufruf: python modell_blender.py <mc|spa> <daten.json> <ziel.png> <breite> <proben>
import bpy, sys, json, math, random
import numpy as np
from mathutils import Vector, Matrix
K,DAT,ZIEL,BR,PR=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5])
random.seed(4); D=json.load(open(DAT)); M=.01; mc=K=='mc'
C=dict(mc=dict(b=(-440,500,-600,600),st=5,br=6.5,grund=-26,cam=(1180,1150,1290),ziel=(30,0,-20),linse=52,bg=(.60,.70,.76),sonne=(-55,28),baum=2600),
 spa=dict(b=None,st=11,br=15,grund=-120,cam=(2900,3000,2500),ziel=(0,0,60),linse=50,bg=(.62,.70,.62),sonne=(-50,24),baum=26000))[K]
h=np.array(D['h'],float).reshape(-1,D['nx']+1)
def H(x,z):
    u=np.clip((np.asarray(x,float)-D['a'])/D['q'],0,D['nx']-.001);v=np.clip((np.asarray(z,float)-D['c'])/D['q'],0,h.shape[0]-1.001)
    i=u.astype(int);j=v.astype(int);u=u-i;v=v-j
    return (h[j,i]*(1-u)+h[j,i+1]*u)*(1-v)+(h[j+1,i]*(1-u)+h[j+1,i+1]*u)*v
L=np.array(D['L'],float)
# Linie verdichten
def dicht(L,n):
    P=np.vstack([L,L[:1]]);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T))];t=np.linspace(0,s[-1],n,endpoint=False)
    Q=np.stack([np.interp(t,s,P[:,k]) for k in range(3)],1)
    for _ in range(3): Q=(np.roll(Q,1,0)+2*Q+np.roll(Q,-1,0))/4
    return Q
Lg=dicht(L,2400)
from mathutils.kdtree import KDTree
kd=KDTree(len(Lg))
for i,p in enumerate(Lg): kd.insert((p[0],p[1],0),i)
kd.balance()
def nah(x,z):
    _,i,d=kd.find((x,z,0)); return d,Lg[i,2]
if C['b'] is None:
    m=170;C['b']=(L[:,0].min()-m,L[:,0].max()+m,L[:,1].min()-m,L[:,1].max()+m)
x0,x1,z0,z1=C['b'];mx,mz=(x0+x1)/2,(z0+z1)/2;HO=1.0 if mc else 1.5
def V(x,y,z): return ((x-mx)*M,-(z-mz)*M,y*M*HO)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def netz(n,v,f,m,glatt=False,farbe=None):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new(n,me);sc.collection.objects.link(o)
    for q in (m if isinstance(m,list) else [m]): me.materials.append(q)
    if glatt: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if farbe is not None:
        a=me.color_attributes.new('F','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[farbe,np.ones(len(farbe))].ravel())
    return o
def stoff(n,c,rau=.7,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rau
    for a,w in k.items(): b.inputs[a.replace('_',' ')].default_value=w
    return m
def korn(m,groesse,staerke,c2=None,skala=None):
    t=m.node_tree;b=t.nodes['Principled BSDF'];co=t.nodes.new('ShaderNodeTexCoord');no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=groesse;no.inputs['Detail'].default_value=6
    t.links.new(co.outputs['Object'],no.inputs['Vector']);bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=staerke;bu.inputs['Distance'].default_value=.02
    t.links.new(no.outputs['Fac'],bu.inputs['Height']);t.links.new(bu.outputs['Normal'],b.inputs['Normal'])
# ---------- Gelände
st=C['st'];nx=round((x1-x0)/st);nz=round((z1-z0)/st);X,Z=np.meshgrid(np.linspace(x0,x1,nx+1),np.linspace(z0,z1,nz+1));Y=H(X,Z)
dd=np.zeros_like(Y);e=C['br']
for j in range(nz+1):
    for i in range(nx+1):
        d,r=nah(X[j,i],Z[j,i]);dd[j,i]=d
        if d<e+5: Y[j,i]=r-1
        elif d<e+30: Y[j,i]+= (r-1-Y[j,i])*(1-(d-e-5)/25)
        if mc and d>e+4 and Y[j,i]<2.5: Y[j,i]=min(Y[j,i],0)*3.2-16
g=C['grund'];
rng=np.random.default_rng(3)
def rausch(x,z,s):
    x=x/s;z=z/s;return (np.sin(x*1.7+1.3*np.sin(z*.9))+np.sin(z*1.9+1.1*np.sin(x*1.3+2))+.5*np.sin(x*4.1+z*3.3))/2.5
if mc:
    gz,gx=np.gradient(Y,st);hang=np.hypot(gx,gz);t=np.clip((hang-.45)*2.2,0,1)[...,None]
    hell=np.array([.74,.69,.60]);gr=np.array([.17,.24,.09]);F=hell*(1-t)+gr*t;F=np.where((Y>95)[...,None],F*.5+gr*.5,F);F=np.where((Y<1)[...,None],np.array([.42,.52,.45]),F)
else:
    n=rausch(X,Z,170)[...,None]*.5+.5;F=np.array([.20,.31,.075])*(1-n)+np.array([.36,.42,.13])*n
F=F*(1+.05*rng.normal(size=F.shape[:2]))[...,None]
v=[V(X[j,i],Y[j,i],Z[j,i]) for j in range(nz+1) for i in range(nx+1)];W=nx+1
f=[(j*W+i,(j+1)*W+i,(j+1)*W+i+1,j*W+i+1) for j in range(nz) for i in range(nx)]
def farbig(m):
    t=m.node_tree;a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='F';t.links.new(a.outputs['Color'],t.nodes['Principled BSDF'].inputs['Base Color']);return m
mb=farbig(stoff('boden',(1,1,1),.9));korn(mb,9,.35);netz('boden',v,f,mb,True,F.reshape(-1,3))
# Schnittkante: Holzsockel wie bei einem gebauten Modell
def kante(pts,oben,unten,m):
    v=[];f=[]
    for x,z,y in pts: v+= [V(x,oben if oben is not None else y,z),V(x,unten,z)]
    for i in range(len(pts)-1): f.append((2*i,2*i+1,2*i+3,2*i+2))
    netz('kante',v,f,m)
rand=[(X[0,i],Z[0,i],Y[0,i]) for i in range(nx+1)]+[(X[j,nx],Z[j,nx],Y[j,nx]) for j in range(1,nz+1)]+[(X[nz,i],Z[nz,i],Y[nz,i]) for i in range(nx-1,-1,-1)]+[(X[j,0],Z[j,0],Y[j,0]) for j in range(nz-1,-1,-1)]
ho=stoff('schicht',(.86,.83,.77) if mc else (.30,.19,.11),.75)
if 1: # Schichten in der Schnittfläche
    t=ho.node_tree;b=t.nodes['Principled BSDF'];co=t.nodes.new('ShaderNodeTexCoord');wa=t.nodes.new('ShaderNodeTexWave');wa.bands_direction='Z';wa.inputs['Scale'].default_value=9 if mc else 3.2;wa.inputs['Distortion'].default_value=.0 if mc else 2.5
    mi=t.nodes.new('ShaderNodeMix');mi.data_type='RGBA';mi.inputs['A'].default_value=(.80,.76,.69,1) if mc else (.23,.14,.08,1);mi.inputs['B'].default_value=(.90,.88,.83,1) if mc else (.42,.29,.18,1)
    t.links.new(co.outputs['Object'],wa.inputs['Vector']);t.links.new(wa.outputs['Fac'],mi.inputs['Factor']);t.links.new(mi.outputs['Result'],b.inputs['Base Color'])
kante(rand,None,g,ho)
p=60 if mc else 110;fu=stoff('fuss',(.045,.05,.055),.35);bx=[V(x0-p*.0,g,z0),V(x1,g,z0),V(x1,g,z1),V(x0,g,z1)];sh=g-(22 if mc else 60)
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,(g+sh)/2*M*HO));o=bpy.context.object;o.scale=((x1-x0+12*(1 if mc else 3))*M,(z1-z0+12*(1 if mc else 3))*M,(g-sh)*M*HO);o.data.materials.append(fu)
bv=o.modifiers.new('b','BEVEL');bv.width=.03;bv.segments=3
if mc: # Meer aus klarem Gießharz
    w=stoff('meer',(.10,.42,.55),.04,Transmission_Weight=1,IOR=1.33);t=w.node_tree
    vo=t.nodes.new('ShaderNodeVolumeAbsorption');vo.inputs['Color'].default_value=(.06,.45,.62,1);vo.inputs['Density'].default_value=3.2;t.links.new(vo.outputs['Volume'],t.nodes['Material Output'].inputs['Volume'])
    w.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.75,.93,.97,1);korn(w,14,.12)
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,(1.2+g)/2*M));o=bpy.context.object;o.scale=((x1-x0)*M*.9995,(z1-z0)*M*.9995,(1.2-g)*M);o.data.materials.append(w)
# ---------- Fahrbahn
P=Lg;N=np.roll(P,-1,0)-np.roll(P,1,0);N/=np.hypot(N[:,0],N[:,1])[:,None];nn=len(P)
def band(a,b,y,m,dick,wo=None):
    v=[];f=[]
    for i in range(nn):
        x,z,q=P[i];dx,dz=N[i,0],N[i,1]
        for s,hh in((a,y-dick),(a,y),(b,y),(b,y-dick)): v.append(V(x-dz*s,q+hh,z+dx*s))
    for i in range(nn):
        if wo is not None and not wo(i): continue
        k=(i+1)%nn
        for c in range(3): f.append((i*4+c,i*4+c+1,k*4+c+1,k*4+c))
    return netz('band',v,f,m)
rot=stoff('rot',(.80,.004,.002),.5,Specular_IOR_Level=.25);ws=stoff('weiss',(.88,.88,.86),.4)
b=C['br'];band(-b,b,2.2 if mc else 4,rot,8);r=b*.34;band(-b-r,-b,1.5 if mc else 2.6,ws,8);band(b,b+r,1.5 if mc else 2.6,ws,8)
# ---------- Häuser
belegt=set()
if D['B']:
    def fassade(n,c):
        m=stoff(n,c,.8);t=m.node_tree;N_=t.nodes;lk=t.links.new
        ge=N_.new('ShaderNodeNewGeometry');cr=N_.new('ShaderNodeVectorMath');cr.operation='CROSS_PRODUCT';cr.inputs[1].default_value=(0,0,1);lk(ge.outputs['True Normal'],cr.inputs[0])
        do=N_.new('ShaderNodeVectorMath');do.operation='DOT_PRODUCT';lk(cr.outputs[0],do.inputs[0]);lk(ge.outputs['Position'],do.inputs[1])
        se=N_.new('ShaderNodeSeparateXYZ');lk(ge.outputs['Position'],se.inputs[0]);sn=N_.new('ShaderNodeSeparateXYZ');lk(ge.outputs['True Normal'],sn.inputs[0])
        def ma(op,a,b):
            q=N_.new('ShaderNodeMath');q.operation=op
            for k,w in enumerate((a,b)):
                if hasattr(w,'node'): lk(w,q.inputs[k])
                else: q.inputs[k].default_value=w
            return q.outputs[0]
        def fen(w,per,a,b): z=ma('FLOORED_MODULO',w,per);return ma('MULTIPLY',ma('GREATER_THAN',z,per*a),ma('LESS_THAN',z,per*b))
        k=ma('MULTIPLY',fen(do.outputs['Value'],.044,.28,.72),fen(se.outputs['Z'],.037,.28,.78));k=ma('MULTIPLY',k,ma('LESS_THAN',ma('ABSOLUTE',sn.outputs['Z'],0),.3))
        ro=N_.new('ShaderNodeObjectInfo');mi=N_.new('ShaderNodeMix');mi.data_type='RGBA';mi.inputs['A'].default_value=(*c,1);mi.inputs['B'].default_value=(.07,.10,.13,1);lk(ma('MULTIPLY',k,.85),mi.inputs['Factor']);lk(mi.outputs['Result'],N_['Principled BSDF'].inputs['Base Color'])
        lk(ma('SUBTRACT',.8,ma('MULTIPLY',k,.6)),N_['Principled BSDF'].inputs['Roughness']);return m
    wa=[fassade('w%d'%i,c) for i,c in enumerate([(.86,.80,.70),(.88,.86,.82),(.84,.66,.47),(.83,.72,.60),(.88,.84,.74)])]
    zi=stoff('ziegel',(.50,.155,.065),.85);korn(zi,60,.5);fl=stoff('flachdach',(.66,.63,.58),.9)
    sam={i:([],[]) for i in range(7)}
    for r,h0,l in D['B']:
        r=np.array(r,float)
        if len(r)<3: continue
        if (r[:,0]<x0+3).any() or (r[:,0]>x1-3).any() or (r[:,1]<z0+3).any() or (r[:,1]>z1-3).any(): continue
        cx,cz=r.mean(0);k2=np.roll(r,-1,0);gr=np.ptp(r[:,0])>55 and cx>100 and cz<-140
        if not gr and any(nah(*(a+(q-a)*t))[0]<b+2 for a,q in zip(r,k2) for t in(0,.33,.66)): continue
        if H(cx,cz)<1.5 and nah(cx,cz)[0]>45: continue
        A=((r[:,0]*k2[:,1]-k2[:,0]*r[:,1]).sum())/2
        if abs(A)<25: continue
        if A>0: r=r[::-1]
        q=int(abs(round(r[0,0]*7+r[0,1]*3)));ho_=max(h0 or l*3.1,21)*1.5 if gr else (h0 or l*3.1 or [9,12,16,19,22,26][q%6])
        yy=[float(H(*p)) for p in r];ob=(np.mean(yy) if gr else min(yy)+ (max(yy)-min(yy))*.4)+ho_;un=min(yy)-14;n=len(r)
        ro=ho_<24;vv,ff=sam[q%5];o_=len(vv)
        for p_ in r: vv+= [V(p_[0],un,p_[1]),V(p_[0],ob,p_[1])]
        for i in range(n): k=(i+1)%n;ff.append((o_+2*i,o_+2*k,o_+2*k+1,o_+2*i+1))
        # Dach: Ziegel als flach geneigter Aufsatz, sonst Brüstung
        vv,ff=sam[5 if ro else 6];o_=len(vv);c=r.mean(0)
        if ro:
            for p_ in r: d_=p_-c;d_=p_+d_/max(np.hypot(*d_),1)*.7;vv.append(V(d_[0],ob,d_[1]))
            for p_ in r: d_=c+(p_-c)*.35;vv.append(V(d_[0],ob+min(3.4,abs(A)**.5*.2),d_[1]))
            for i in range(n): k=(i+1)%n;ff.append((o_+i,o_+k,o_+n+k,o_+n+i))
            ff.append(tuple(o_+n+i for i in range(n)))
        else:
            for p_ in r: vv.append(V(p_[0],ob-.6,p_[1]))
            ff.append(tuple(o_+i for i in range(n)))
        for a in np.arange(r[:,0].min()-4,r[:,0].max()+5,6):
            for c_ in np.arange(r[:,1].min()-4,r[:,1].max()+5,6): belegt.add((int(a//6),int(c_//6)))
    for i,(vv,ff) in sam.items():
        if ff: netz('haus%d'%i,vv,ff,wa[i] if i<5 else (zi if i==5 else fl))
# ---------- Bäume (Instanzen über Punkte)
def streu(objs,pts): # pts: (x,y,z,s,winkel,art)
    for k,o in enumerate(objs):
        q=[p for p in pts if p[5]==k]
        if not q: continue
        v=[];f=[]
        for i,(x,y,z,s,w,_) in enumerate(q): # Dreieck als Träger der Instanz
            c=Vector(V(x,y,z));e=s*M
            for a in(0,2.0944,4.18879): v.append(c+Vector((math.cos(a+w)*e,math.sin(a+w)*e,0)))
            f.append((3*i,3*i+1,3*i+2))
        t=netz('traeger%d'%k,v,f,ws);t.instance_type='FACES';t.use_instance_faces_scale=True;t.show_instancer_for_render=False;o.parent=t
def laub(n,c,art):
    m=stoff(n,c,.95);t=m.node_tree;oi=t.nodes.new('ShaderNodeObjectInfo');hs=t.nodes.new('ShaderNodeHueSaturation');hs.inputs['Color'].default_value=(*c,1);mr=t.nodes.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.6;mr.inputs['To Max'].default_value=1.45
    t.links.new(oi.outputs['Random'],mr.inputs['Value']);t.links.new(mr.outputs['Result'],hs.inputs['Value']);t.links.new(hs.outputs['Color'],t.nodes['Principled BSDF'].inputs['Base Color'])
    import bmesh;bm=bmesh.new()
    if art=='laub':
        for a in range(5):
            bmesh.ops.create_icosphere(bm,subdivisions=2,radius=.42 if a else .6,matrix=Matrix.Translation((0 if not a else .42*math.cos(a*1.57),0 if not a else .42*math.sin(a*1.57),.75 if not a else .5+.12*(a%2))))
        for q in bm.verts: q.co*=1+random.uniform(-.1,.1)
    else:
        for a in range(4): bmesh.ops.create_cone(bm,cap_ends=True,segments=9,radius1=.62-.13*a,radius2=.12 if a<3 else 0,depth=1.0,matrix=Matrix.Translation((0,0,.55+.62*a)))
        for q in bm.verts: q.co.x*=1+random.uniform(-.14,.14);q.co.y*=1+random.uniform(-.14,.14)
    me=bpy.data.meshes.new(n);bm.to_mesh(me);me.materials.append(m);o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
KF=1.14 # Ausgleich: Instanzgröße = Wurzel der Trägerfläche
pts=[]
if mc:
    ob=[laub('l1',(.10,.17,.045),'laub'),laub('l2',(.15,.20,.07),'laub')]
    for _ in range(60000):
        x=random.uniform(x0+8,x1-8);z=random.uniform(z0+8,z1-8);d,_r=nah(x,z)
        if d<b+8 or (int(x//6),int(z//6)) in belegt: continue
        i=round((x-x0)/st);j=round((z-z0)/st)
        if Y[j,i]<2.6: continue
        if hang[j,i]<.45 and random.random()>.13: continue
        pts.append((x,Y[j,i]-1,z,random.uniform(3.6,6.5),random.random()*6,random.random()<.4))
        if len(pts)>=C['baum']: break
else:
    ob=[laub('f1',(.028,.062,.028),'n'),laub('f2',(.045,.085,.03),'n'),laub('l1',(.085,.14,.035),'laub')]
    for x in np.arange(x0+12,x1-12,13):
        for z in np.arange(z0+12,z1-12,13):
            X_=x+random.uniform(-6,6);Z_=z+random.uniform(-6,6);wi=math.sin(X_/260+1.3)+math.sin(Z_/210+X_/500)+.35*math.sin(X_/70)*math.sin(Z_/60)
            if wi>.35+random.uniform(-.12,.12) and random.random()>.012: continue
            if nah(X_,Z_)[0]<44: continue
            i=round((X_-x0)/st);j=round((Z_-z0)/st);a=2 if random.random()<(.55 if wi>.12 else .13) else int(random.random()<.4)
            pts.append((X_,Y[j,i]-1,Z_,random.uniform(8,13)*(1.05 if a==2 else 1),random.random()*6,a))
print('Bäume',len(pts));streu(ob,[(a,b_,c,s*.78,w,int(k)) for a,b_,c,s,w,k in pts])
# ---------- Boote
if mc:
    import bmesh
    def boot():
        me=bpy.data.meshes.new('boot');v=[];f=[]
        um=[(-.5,-.13),(.18,-.14),(.38,-.08),(.5,0),(.38,.08),(.18,.14),(-.5,.13)]
        for y,s in((0,.8),(.1,1)): v+=[(a*s,c*s,y) for a,c in um]
        n=7;f+=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n,2*n))]
        for a,c,q,u,o_ in((-.32,.16,.09,.1,.17),(-.24,.06,.07,.17,.23)):
            k=len(v);v+=[(a,-q,u),(c,-q*.8,u),(c,q*.8,u),(a,q,u),(a,-q,o_),(c-.06,-q*.8,o_),(c-.06,q*.8,o_),(a,q,o_)];f+=[(k,k+1,k+5,k+4),(k+1,k+2,k+6,k+5),(k+2,k+3,k+7,k+6),(k+3,k,k+4,k+7),(k+4,k+5,k+6,k+7)]
        me.from_pydata(v,[],f);me.materials.append(stoff('rumpf',(.9,.9,.88),.25));return me
    me=boot();c=0;be=[]
    for i in range(30000):
        q=i*.61803%1;w=i*.75487%1;x=x0+20+(x1-x0-40)*q;z=z0+20+(z1-z0-40)*w;d=nah(x,z)[0];i_=round((x-x0)/st);j_=round((z-z0)/st)
        if d<24 or d>150 or (Y[max(j_-3,0):j_+4,max(i_-3,0):i_+4]>-1).any(): continue
        if ((x*3+z)%95)>58: continue
        gl=random.uniform(13,20) if random.random()<.86 else random.uniform(28,44)
        if any((x-a)**2+(z-c_)**2<(7+(gl+g_)*.33)**2 for a,c_,g_ in be): continue
        be.append((x,z,gl));o=bpy.data.objects.new('b',me);sc.collection.objects.link(o);o.location=V(x,1.2,z);o.scale=(gl*M,)*3;o.rotation_euler.z=[.35,1.05][int((x*3+z)//95)%2]+random.uniform(-.06,.06)
        if len(be)>150: break
    print('Boote',len(be))
# ---------- Raum, Licht, Kamera
bo=stoff('raum',C['bg'],.9);bpy.ops.mesh.primitive_plane_add(size=900,location=(0,0,sh*M*HO));bpy.context.object.data.materials.append(bo)
wo=bpy.data.worlds.new('w');sc.world=wo;wo.use_nodes=True;wo.node_tree.nodes['Background'].inputs[0].default_value=(*[c**.8 for c in C['bg']],1);wo.node_tree.nodes['Background'].inputs[1].default_value=.5
s=bpy.data.lights.new('s','SUN');s.energy=6.2;s.angle=math.radians(2.2);s.color=(1,.89,.74);o=bpy.data.objects.new('s',s);sc.collection.objects.link(o);az,el=map(math.radians,C['sonne'])
ri=Vector((math.cos(az)*math.cos(el),-math.sin(az)*math.cos(el),math.sin(el)));ri=Vector((-.80,-.28,.62));o.rotation_euler=ri.to_track_quat('Z','Y').to_euler()
ca=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',ca);sc.collection.objects.link(co);sc.camera=co;ca.lens=C['linse'];ca.clip_end=900
a=Vector((C['cam'][0]*M,-C['cam'][2]*M,C['cam'][1]*M));z_=Vector((C['ziel'][0]*M,-C['ziel'][2]*M,C['ziel'][1]*M));co.location=a;co.rotation_euler=(a-z_).to_track_quat('Z','Y').to_euler()
ca.shift_x=-.17;ca.shift_y=.0;ca.dof.use_dof=True;ca.dof.focus_distance=(a-z_).length;ca.dof.aperture_fstop=.22 if mc else .12
sc.render.engine='CYCLES';sc.cycles.samples=PR;sc.cycles.use_denoising=True;sc.cycles.max_bounces=8;sc.cycles.transmission_bounces=6;sc.cycles.use_adaptive_sampling=True
sc.render.resolution_x=BR;sc.render.resolution_y=round(BR*412/915);sc.view_settings.view_transform='AgX'
for l_ in('AgX - High Contrast','High Contrast'):
    try: sc.view_settings.look=l_;break
    except Exception: pass
sc.render.filepath=ZIEL;sc.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
