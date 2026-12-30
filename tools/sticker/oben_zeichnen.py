import json,numpy as np
D='tools/sticker/'
def ld(k): return json.load(open(D+k+'.json'))
def M(P):  # Foto -> Modellumriss Seitenkasten
    o=[]
    for x,y in P:
        yy=850+(y-850)*.8 if y>850 else y
        o.append([round(245-(245-x)*.87,1) if x<245 else x,round(yy,1)])
    return o
def spl(P,n=8,zu=True):  # Catmull-Rom, geschlossen
    P=np.array(P,float); N=len(P); o=[]
    for i in range(N if zu else N-1):
        a,b,c,d=(P[(i-1)%N],P[i],P[(i+1)%N],P[(i+2)%N]) if zu else (P[max(i-1,0)],P[i],P[i+1],P[min(i+2,N-1)])
        for t in np.arange(n)/n: o.append([round(float(v),1) for v in .5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)])
    if not zu: o.append([float(v) for v in P[-1]])
    return o
def rund(P,r=6):  # Ecken leicht runden
    P=np.array(P,float);N=len(P);o=[]
    for i in range(N):
        a,b,c=P[i-1],P[i],P[(i+1)%N]
        u=a-b;v=c-b;lu=np.hypot(*u);lv=np.hypot(*v);q=min(r,lu*.4,lv*.4);p=b+u/lu*q;s=b+v/lv*q
        for t in (0,.25,.5,.75,1): o.append([round(float(w),1) for w in (1-t)**2*p+2*t*(1-t)*b+t*t*s])
    return o
def band(L,w):  # Linie mit Breite
    L=np.array(spl(L,6,False));T=np.gradient(L,axis=0);T/=np.hypot(T[:,0],T[:,1])[:,None];Q=np.c_[-T[:,1],T[:,0]]*w/2
    return [[round(float(a),1) for a in p] for p in np.r_[L+Q,(L-Q)[::-1]]]
def F(n,P,c,sym='L'): return {'name':n,'poly':P,'kind':'key','key':c,'fill':True,'sym':sym}
def setz(k,weg,neu,vor=None):
    d=ld(k);s=[x for x in d['top']['stickers'] if x.get('name') not in weg and x.get('name') not in [y['name'] for y in neu]]
    i=next((j for j,x in enumerate(s) if x['name']==vor),0) if vor else 0
    d['top']['stickers']=s[:i]+neu+s[i:]
    json.dump(d,open(D+k+'.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    sil='#c8c3bf';tk='#1bc2ba'
    haupt=[(205,712),(150,760),(128,800),(122,850),(126,885),(138,918),(250,840),(250,790),(262,735),(286,700),(262,690)]
    A=[(136,950),(150,928),(232,880),(230,910),(215,945),(155,1008),(143,1000)]
    B=[(158,1050),(165,1030),(228,972),(225,1010),(178,1073),(168,1070)]
    C=[(180,1105),(188,1090),(238,1045),(235,1085),(192,1130)]
    E=[(201,1163),(210,1145),(248,1110),(248,1140),(217,1175)]
    rand=[(122,900),(128,960),(142,1020),(162,1080),(188,1145),(212,1200),(232,1240)]
    setz('MER',['silber_pods','petronas_pod_l','petronas_pod_r'],[F('silber_haupt',rund(M(haupt),8),sil)]+[F('silber_%d'%i,rund(M(p),5),sil) for i,p in enumerate((A,B,C,E))]+[F('tuerkis_rand',band(M(rand),7),tk)],'tuerkis')
    fw=[(345,586),(318,589),(300,606),(290,640),(287,675),(270,692),(260,730),(245,770),(233,815),(225,870),(222,930),(230,975),(236,1020),(243,1075),(252,1120),(268,1150),(292,1172),(318,1194),(338,1216),(345,1226)]
    w=spl(fw,6,False)
    li=[(236,840),(231,890),(230,930),(238,975),(244,1020),(251,1072),(260,1112),(275,1140),(299,1163),(324,1184)]
    setz('FER',['weiss_l','weiss_r'],[F('weiss',w,'#f2f2f0'),F('rote_linie',band(li,3),'#cf1018'),{'name':'hp_haube','box':[312,1058,374,1146],'kind':'key','key':'#1f4fa8','smooth':2,'sym':False}],'unicredit_nase')
    o='#ff7a00'
    ck=[(222,770),(240,778),(247,850),(246,925),(256,925),(264,908),(282,935),(300,962),(300,1022),(262,1000),(235,975),(217,930),(211,880),(213,825)]
    hk=[(240,1195),(262,1220),(285,1238),(305,1275),(325,1300),(345,1310),(345,1425),(250,1425),(250,1290)]
    rs=[(207,739),(190,745),(160,780),(135,820),(122,860),(119,880),(128,885),(134,850),(152,805),(182,765)]
    pt=[(300,960),(345,960),(345,1150),(312,1120),(300,1085)]
    pv=[(255,690),(275,690),(262,745),(247,770),(235,765)]
    setz('MCL',['orange_mitte','petrol'],[F('orange_flanke',rund(ck,8),o),F('orange_heck',rund(hk,6),o),F('orange_rand',rund(rs,5),o),F('petrol',rund(pt,6),'#0b4f56'),F('petrol_vorn',rund(pv,5),'#0b4f56')],'pirelli')
    d=ld('MCL')
    for s in d['top']['stickers']:
        if s['name'] in('moneyapp','thenew'): s['at'][1]=-1.87
    json.dump(d,open(D+'MCL.json','w'),ensure_ascii=False,indent=1)
    L=[(214,1036),(246,1036),(268,1110),(283,1200),(262,1205),(236,1130)]; R=[(690-x+0,y) for x,y in L]; R=[(476,1036),(436,1050),(404,1200),(420,1206),(462,1130)]
    n=[]
    for nm,P in(('l',L),('r',R)):
        P=[list(p) for p in P]
        n+=[{'name':'redbull_rand_'+nm,'poly':P,'kind':'key','key':'#d8102c','color':'#f4f4f4','smooth':1,'grow':2,'holes':False,'sym':False},{'name':'redbull_'+nm,'poly':P,'kind':'key','key':'#d8102c','sym':False}]
    bu=next(s for s in ld('RBR')['top']['stickers'] if s['name']=='bulle')
    setz('RBR',[],n+[dict(bu,name='bulle_rand',color='#f4f4f4',grow=3)],'bulle')
    bl=[(212,942),(190,1000),(172,1055),(172,1082),(188,1125),(208,1165),(230,1172),(234,1100),(228,1010),(222,960)]
    kr=[(214,962),(222,1010),(226,1080),(222,1140),(210,1160),(201,1115),(204,1030)]
    setz('RB',[],[F('blau_winkel',rund(M(bl),6),'#0c3f9c'),F('kiemen',spl(M(kr),5),'#17191c')])
    d=ld('HAA')
    for s in d['top']['stickers']:
        if s['name'] in('gr_schwarz','gr_rot'): s['sym']=False; s['smooth']=2; s['holes']=False; s['box']=[296,1080,394,1405]
    json.dump(d,open(D+'HAA.json','w'),ensure_ascii=False,indent=1)
    setz('HAA',[],[F('rote_linie',band([(238,835),(236,920),(238,1010),(243,1100),(254,1200),(267,1300),(277,1380)],4),'#e5161a')],'gr_schwarz')
