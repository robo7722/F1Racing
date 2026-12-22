# Buchstabenumrisse aus DejaVu (freie Lizenz) -> kompakte Pfade
import os,json,matplotlib
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.basePen import BasePen
p=os.path.join(matplotlib.get_data_path(),'fonts/ttf/')
out={}
def glyphs(f,zeichen,key):
    T=TTFont(p+f);G=T.getGlyphSet();cm=T.getBestCmap();u=T['head'].unitsPerEm; H=T['OS/2'].sCapHeight if hasattr(T['OS/2'],'sCapHeight') and T['OS/2'].sCapHeight else 1493
    R={}
    for c in zeichen:
        g=G[cm[ord(c)]];pen=DecomposingRecordingPen(G);g.draw(pen);q=lambda P:'%d,%d'%(round(P[0]/H*100),round(P[1]/H*100));s=''
        for op,a in pen.value:
            if op=='moveTo': s+='M'+q(a[0])
            elif op=='lineTo': s+='L'+q(a[0])
            elif op=='qCurveTo':
                for i in range(len(a)-1):
                    e=a[i+1] if i==len(a)-2 else ((a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2); s+='Q'+q(a[i])+','+q(e)
            elif op=='closePath': s+='Z'
        R[c]=[round(g.width/H*100),s]
    out[key]=R
glyphs('DejaVuSerif-Bold.ttf',sorted(set("VENETIANPALAZZOCAESARSPALACEHARRAH'SHORSESHOETREASUREISLANDROYALECROMWELLPARISBELLAGIOWYNN")),'s')
glyphs('DejaVuSans-Bold.ttf',sorted(set("THECOSMOPOLITANMGMGRANDLINQPARKTRUMPARIAPLATINUMplanethollywoodflamingoFMIRAGESHOPSBARCASINOWYNN")),'g')
s=json.dumps(out,separators=(',',':'));print(len(s));open('wzE_schrift.json','w').write(s)
