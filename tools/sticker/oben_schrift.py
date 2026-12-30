import sys,os;sys.path.insert(0,os.path.dirname(__file__))
from oben_zeichnen import *
from PIL import Image
from collections import Counter
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from shapely.geometry import Polygon
from shapely.ops import unary_union
import shapely.affinity as af
def haupt(k,f):
    a=np.asarray(Image.open(f'liveries/textur/{k}.webp').convert('RGB'))[::7,::7].reshape(-1,3)
    c=Counter(tuple(int(v)//6*6+3 for v in p) for p in a if f(*[int(v) for v in p])); return '#%02x%02x%02x'%c.most_common(1)[0][0]
def text(t,box,font,buf=0,dreh=True):
    "Schrift als Vielecke; Loecher werden als eigene Liste zurueckgegeben. box = x0,y0,x1,y1 im Fotobild"
    P=[Polygon(p) for p in TextPath((0,0),t,size=100,prop=FontProperties(fname=font)).to_polygons() if len(p)>3]
    P=[p.buffer(0) for p in P]; P.sort(key=lambda p:-p.area); aus=[];loch=[]
    for p in P:
        (loch if any(q.contains(p.representative_point()) for q in aus) else aus).append(p)
    B=unary_union(aus).bounds; x0,y0,x1,y1=box; sx=(x1-x0)/(B[2]-B[0]);sy=(y1-y0)/(B[3]-B[1])
    def m(p,b):
        o=[]
        q=af.affine_transform(p,[sx,0,0,-sy,x0-B[0]*sx,y1+B[1]*sy])
        if dreh: q=af.rotate(q,180,origin=((x0+x1)/2,(y0+y1)/2))
        q=q.buffer(b,join_style=2).simplify(.15)
        for g in getattr(q,'geoms',[q]): 
            if g.area>1:o.append([[round(a,1),round(c,1)] for a,c in g.exterior.coords[:-1]])
        return o
    return [r for p in aus for r in m(p,buf)],[r for p in loch for r in m(p,-buf)]
def schrift(n,t,box,font,farbe,grund,rand=None,br=0,dreh=True):
    o=[]
    if rand:
        a,l=text(t,box,font,br,dreh); o+=[F(f'{n}_ra{i}',p,rand,False) for i,p in enumerate(a)]
    a,l=text(t,box,font,0,dreh); o+=[F(f'{n}_{i}',p,farbe,False) for i,p in enumerate(a)]
    if rand: o+=[F(f'{n}_rl{i}',p,rand,False) for i,p in enumerate(l)]; l=text(t,box,font,br,dreh)[1]
    return o+[F(f'{n}_l{i}',p,grund,False) for i,p in enumerate(l)]
def weg(k,pre): return [s['name'] for s in ld(k)['top']['stickers'] if s['name'].startswith(pre)]
LB='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf';IX='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
if __name__=='__main__':
    # Ferrari: ganzes hp-Zeichen auf der Haube
    setz('FER',[],[{'name':'hp_haube','box':[208,1580,258,1621],'kind':'key','key':'#1f4fa8','smooth':2,'at':[0,-.55],'w':.18,'sym':False,'single':True}],'unicredit_nase')
    # Audi
    setz('AUD',['silber_kante'],[F('silber_kante',[[140,985],[345,985],[345,993],[140,993]],'#adb1b6'),F('rot_kasten',rund([(118,993),(256,993),(256,1165),(243,1175),(222,1150),(196,1105),(165,1055),(140,1012)],5),'#e32b1c')],'ring_heck0')
    # Alpine
    blau=haupt('ALP',lambda r,g,b:b>r+60 and b>g+20);print('ALP',blau)
    setz('ALP',['alpine_schrift']+weg('ALP','bwt'),[F('blau_kasten',rund([(135,870),(236,870),(236,1062),(214,1078),(180,1050),(150,1000),(135,940)],6),blau,'L')]+schrift('bwt','BWT',(190,1500,500,1612),IX,'#12307c','#f272b6','#ffffff',4),None)
    s=ld('ALP');L=s['top']['stickers'];i=[x for x in L if x['name']=='pink_heckfluegel'];L[:]=i+[x for x in L if x not in i];json.dump(s,open(D+'ALP.json','w'),ensure_ascii=False,indent=1)
    # Williams
    bw=haupt('WIL',lambda r,g,b:b>r+50 and b>g+30);print('WIL',bw)
    setz('WIL',weg('WIL','atl_'),[F('heck_blau',[[165,1462],[525,1462],[525,1650],[165,1650]],bw,False),F('blau_kasten',rund([(135,870),(240,870),(240,1062),(216,1085),(180,1055),(150,1000),(135,940)],6),bw)]+schrift('atl_','ATLASSIAN',(186,1520,504,1588),LB,'#f2f4f6',bw),None)
    # Aston Martin
    g=haupt('AST',lambda r,g,b:g>r+30 and g>b);print('AST',g)
    setz('AST',[],[F('gruen_kasten',spl([(140,870),(262,870),(262,1120),(246,1170),(226,1150),(196,1105),(165,1050),(145,980)],6),g),F('gelb_kasten',spl([(140,935),(152,930),(175,985),(210,1050),(240,1120),(244,1166),(224,1148),(196,1105),(165,1050),(145,985)],6),'#b9cf1c')],None)
    # Cadillac: Nase laeuft von Weiss nach Schwarz
    n=18;a=np.array([232,232,232]);b=np.array([20,21,24]);V=[]
    for i in range(n):
        t=(i+.5)/n;t=t*t*(3-2*t);c=a*(1-t)+b*t;y0=215+i*7
        V.append(F(f'nase_v{i:02d}',[[306,y0],[384,y0],[384,y0+7.6],[306,y0+7.6]],'#%02x%02x%02x'%tuple(int(v) for v in c),False))
    setz('CAD',weg('CAD','nase_v'),[F('nase_weiss',[[318,40],[372,40],[384,70],[384,216],[306,216],[306,70]],'#e8e8e8',False)]+V,'nase_sponsoren')
