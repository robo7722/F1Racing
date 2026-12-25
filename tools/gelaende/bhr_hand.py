# Bahrain: Bodenflaechen aus der Farberkennung an den auffaelligen Stellen durch Handvielecke nach dem Luftbild ersetzen.
# Aufruf: python3 tools/gelaende/bhr_hand.py <spiel.npz mit P (Mittellinie) und H (halbe Breite)>
# 'x' schneidet h und g nur aus. Reihenfolge zaehlt: 'a' Asphalt (schneidet h und g aus), 'h' heller Belag, 'g' Wiese. Ecken ueber 40 Grad bleiben scharf, der Rest wird weich gefuehrt.
import json, sys, numpy as np
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union
F = 'index.html'; t = open(F, encoding='utf8', newline='').read(); D = json.JSONDecoder()
def lies(n):
    i = t.index('const ' + n + ' = ') + len(n) + 9; o, e = D.raw_decode(t[i:]); return o, i, i + e
q = np.load(sys.argv[1]); P = q['P']; H = q['H']; T = np.roll(P, -1, 0) - np.roll(P, 1, 0); T /= np.hypot(*T.T)[:, None]; R = np.c_[-T[:, 1], T[:, 0]]
bahn = unary_union([Polygon([P[i] + R[i] * H[i], P[j] + R[j] * H[j], P[j] - R[j] * H[j], P[i] - R[i] * H[i]]).buffer(.02) for i in range(len(P)) for j in [(i + 1) % len(P)]])
def weich(p, st=2.5):
    p = np.array(p, float); n = len(p); o = []
    d = lambda i: (p[(i + 1) % n] - p[i % n]) / np.hypot(*(p[(i + 1) % n] - p[i % n]))
    ecke = [np.dot(d(i - 1), d(i)) < .766 for i in range(n)]
    tan = []
    for i in range(n): v = d(i - 1) + d(i); tan.append(v / max(1e-6, np.hypot(*v)))
    for i in range(n):
        j = (i + 1) % n; L = np.hypot(*(p[j] - p[i])); m0 = (d(i) if ecke[i] else tan[i]) * L; m1 = (d(i) if ecke[j] else tan[j]) * L; k = max(1, int(L / st)) if not (ecke[i] and ecke[j]) else 1
        for u in np.arange(k) / k: o.append((2*u**3-3*u*u+1)*p[i] + (u**3-2*u*u+u)*m0 + (-2*u**3+3*u*u)*p[j] + (u**3-u*u)*m1)
    return Polygon(o).buffer(0)
fl, a0, a1 = lies('BHR_FL')
G = {k: unary_union([Polygon(p[0], p[1:]).buffer(0) for p in fl[k]]) for k in 'rhg'}
OPS = [
 # Kurve 1 bis 3: Auslauf durchgehend Asphalt, Wiese und Sand nur wo das Luftbild sie zeigt
 ['x', [(-15,-692),(200,-692),(200,-500),(176,-478),(100,-437),(-15,-437)], 0],
 ['g', [(-6,-435),(-6,-500),(-4.5,-540),(-3,-558),(4.5,-558),(3.5,-500),(3,-435)], 0],
 ['g', [(42,-655),(46,-641),(54,-622),(62,-606),(68.5,-590),(75.5,-573),(83,-557),(90,-545),(93,-535),(90,-525),(100,-505),(150,-520),(190,-534),(187,-545),(183,-551),(177,-556),(155,-555.5),(134,-558),(118,-563),(107,-570),(94,-572),(86,-588),(71,-622),(57,-647),(46,-659)]],
 ['h', [(102.2,-563),(119,-521),(120.6,-521),(103.8,-563)], 0],
 ['g', [(20,-560),(33,-562),(50,-542),(70,-522),(88,-507),(84,-505.5),(70,-503),(45,-496),(18,-487.5)]],
 ['g', [(12,-466),(20.5,-470.5),(28,-473),(36,-477.5),(50,-480),(70,-485),(88,-490),(96,-492),(99,-486),(95,-478),(85,-475),(65,-468.5),(45,-458.5),(35,-446.5),(30,-439),(28,-435),(12,-435)]],
 ['g', [(100,-483),(125,-481),(150,-480.5),(176,-486),(160,-476),(140,-472.5),(120,-471),(100,-472.5)]],
 # Kurve 3 aussen: Asphaltlinse mit schmalem Sandsaum zur Fahrbahn
 ['h', [(180,-554),(186,-547),(187,-535),(270,-532),(352,-516),(352,-526),(330,-540),(300,-556),(300,-564),(290,-561),(205,-565),(195,-560)], 0],
 ['a', [(188,-543),(192,-549),(200,-552),(215,-554.5),(235,-556),(255,-555.5),(275,-553),(295,-548),(315,-541),(333,-533),(347.5,-524.2),(345,-515),(300,-522),(262,-529),(258,-536.5),(250,-539),(235,-541.5),(215,-543.5),(200,-543.8)]],
 ['h', [(210,-527),(219,-521),(214,-513),(207,-507.5),(225,-507),(262,-508),(262,-530),(236,-529)], 0],
 ['a', [(232,-528),(240,-526),(213,-505),(206,-506.5)], 0],
 ['h', [(262,-520),(262,-490),(292,-478),(300,-515)], 0],
 ['a', [(270.5,-514.5),(282.5,-512.5),(276,-497),(268.5,-480),(262.5,-464),(256.5,-450),(240,-450),(253.5,-470),(258,-478),(264,-497)], 0],
 # Kurve 10, Auslauf der Gegengeraden
 ['h', [(247.5,-466.5),(254,-470.5),(239,-448)], 0], ['h', [(262.2,-461.5),(266,-456),(255.6,-443)], 0],
 ['a', [(188,-402),(200,-412),(224,-402),(214,-395),(200,-400),(197,-397),(196,-393),(191.5,-391)], 0],
 ['h', [(191,-388),(198,-388),(200,-370),(190,-370)], 0],
 # Kurven 5 bis 8: Asphaltbogen links
 ['h', [(483,-101),(562,-99),(562,-93),(530,-82),(482,-90)], 0],
 ['h', [(456,-172),(430,-171),(400,-166),(372,-158),(350,-146),(330,-130),(312,-110),(299,-88),(292,-72),(284,-50),(277,-30),(271,-5),(268,6),(266,18),(272,28),(285,24),(300,4),(400,-115),(430,-145),(458,-150)], 0],
 ['a', [(456,-162.5),(450,-166),(440,-167),(420,-165.5),(400,-161.5),(380,-155),(360,-145),(340,-131),(325,-116.5),(313,-102),(304,-88),(297,-74),(290,-57),(283.5,-38),(277.5,-18),(273,0),(270.5,9),(271,16),(275,21.5),(279.5,21.5),(283,18.5),(284,13),(286,0),(289,-18),(294,-40),(300.5,-58),(309,-76),(321,-95),(337,-113),(356,-130),(378,-143.5),(400,-152),(420,-155),(440,-156.5),(452,-157.5)]],
 # Kurve 8: grosser Auslauf bis zur Spitze durchgehend Asphalt
 ['a', [(253,-104),(256,-107.5),(258,-105),(257,-98),(254,-80),(249,-66),(247,-45),(243,-15),(242,0),(243,10),(246,18),(251,29),(257,38),(265,44),(275,46.3),(285,45),(293,40),(297,35),(316,35),(316,44),(291,67),(254,101),(236,117),(226,104),(219,92),(216.5,80),(217,60),(219,40),(221,22),(225,0),(229.5,-22),(235,-42),(241,-62),(247,-85)], 0],
 ['h', [(255,-105.5),(261,-120),(262,-60),(252,0),(260,30),(275,40),(298,33),(297,35),(293,40),(285,45),(275,46.3),(265,44),(257,38),(251,29),(246,18),(243,10),(242,0),(243,-15),(247,-45),(250,-62),(254,-80),(257,-98)], 0],
 ['h', [(210.5,68),(217,68),(216.5,80),(219,92),(226,104),(236,117),(233,119),(222,108),(214,92)], 0],
 # Kurve 11
 ['h', [(376,184),(390,162.5),(400,148),(412,134),(425,123),(440,114.5),(455,108.5),(470,104.5),(490,101.8),(505,101),(520,102.3),(535,105.8),(548,111),(561,118.5),(560,130),(500,116),(440,130),(400,170),(384,200)]],
 ['a', [(500,26.8),(524,29),(536,28),(556,40),(480,106),(440,114),(505,50)], 0],
 ['h', [(484,31.6),(484,34.4),(521,38.3),(525.5,34.6)], 0], ['h', [(436.5,115.5),(441,114),(526.5,36.5),(524,33.5)], 0], ['h', [(470,104.6),(474.5,104.2),(554,37.5),(551,34)], 0],
 ['a', [(433,64),(436,52),(445,48),(441,62)], 0],
 # Kurve 12 und 13: bemalter Streifen, dahinter durchgehend Asphalt, aussen heller Saum
 ['h', [(560,372),(600,361.5),(643,351.5),(650,343.5),(666,339),(691,323),(716,303),(736,283),(743,275.5),(753,258.5),(764,243.5),(776,222.5),(786,195.5),(795,172),(794,160),(798,157),(809,130),(812.5,112),(801,100),(792,95),(786,103),(779,118),(768,138),(757,156),(748,168),(735,187),(721,212),(712,226),(703,241),(690,240),(660,270),(600,303),(560,325)], 0],
 ['a', [(560,351),(600,334),(638.4,316),(665,303),(685.5,290),(703,277),(714.6,264.6),(732.5,247),(746,228),(757,210),(768,185),(776,165),(784,140),(792,113),(797,104),(800,95),(813,95),(812,112),(802.5,118),(791,156),(779.5,190),(772,212),(755,243),(739,270),(717,293),(699,308),(676.5,326),(658.6,337.5),(627,346),(600,353),(560,360.5)]],
 # Kurve 14
 ['a', [(-89,600),(-101,640),(-101,668),(-97,686),(-69,699),(-75,640),(-78,605)], 0],
 ['h', [(-87.5,602),(-84.3,611),(-87.5,625),(-92,637.7),(-94.5,650.5),(-93.4,663),(-91,678),(-88,690),(-98,685),(-101,665),(-100,640),(-93,618)]],
]
for o in OPS:
    k, p = o[0], o[1]; g = Polygon(p).buffer(0) if len(o) > 2 else weich(p); g = g.difference(bahn)
    if k == 'x': G['r'] = G['r'].union(unary_union([G['h'], G['g']]).buffer(.3).intersection(g))  # was unter Sand und Wiese lag, wird Asphalt
    if k != 'x': G['r'] = G['r'].union(g)
    for m in 'hg': G[m] = G[m].union(g) if m == k else G[m].difference(g)
def aus(g, tol):
    g = g.buffer(-.05).buffer(.05) if g.geom_type != 'x' else g; o = []
    for p in (g.geoms if isinstance(g, MultiPolygon) else [g]):
        if p.area < 1.5: continue
        p = p.simplify(tol); o.append([[[round(float(x), 2), round(float(z), 2)] for x, z in r.coords[:-1]] for r in [p.exterior, *[h for h in p.interiors if Polygon(h).area > 1]]])
    return o
for k in 'rhg': fl[k] = aus(G[k], .04); print(k, len(fl[k]), sum(len(r) for p in fl[k] for r in p))
J = lambda o: json.dumps(o, separators=(',', ':'), ensure_ascii=False)
t = t[:a0] + J(fl) + t[a1:]
# Lack: durchgehender tuerkiser Grund unter den Dreiecken, dunkle Felder mit Schrift in Kurve 1
mal, a0, a1 = lies('BHR_MAL'); mal = [m for m in mal if m[0][:2] != 'x_']
grund = weich([(300,31),(316,35),(400,-7),(470,-42),(500,-50),(540,-70),(557,-80),(563,-91),(580,-105),(600,-130),(615,-155),(630,-182),(592,-178.5),(585,-168),(560,-150),(520,-142),(480,-146),(450,-150),(420,-138),(395,-108),(330,-20),(300,16)]).difference(bahn.buffer(1.4))
def schrift(s, x, z, b, h):
    from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties
    pp = [Polygon(c).buffer(0) for c in TextPath((0, 0), s, size=100, prop=FontProperties(family='DejaVu Sans', weight='bold')).to_polygons() if len(c) > 3]
    pp.sort(key=lambda p: -p.area); g = Polygon()
    for p in pp: g = g.difference(p) if g.contains(p.representative_point()) else g.union(p)
    x0, y0, x1, y1 = g.bounds; from shapely.affinity import affine_transform
    return affine_transform(g, [b / (x1 - x0), 0, 0, -h / (y1 - y0), x - x0 * b / (x1 - x0), z + h + y0 * h / (y1 - y0)])
aussen = Polygon([(8,-591),(49.5,-591),(49.5,-545),(8,-545)]).difference(bahn.buffer(2.6)); aussen = max(aussen.geoms, key=lambda p: p.area) if hasattr(aussen, 'geoms') else aussen
rand = weich([(20,-556),(34,-560),(47,-543),(50,-528),(53.5,-515.5),(20,-514)]).intersection(Polygon([(20,-560),(60,-560),(60,-500),(20,-500)])).difference(bahn.buffer(1.7)); innen = Polygon([(20,-545.5),(41,-545.5),(43.5,-531),(44.5,-517.5),(20,-517.5)]).difference(bahn.buffer(2.6))
W1, W2 = schrift('KAIROS', 11, -588.5, 35.5, 8.5), schrift('KAIROS', 26.6, -534, 15, 4.6)
mal = [['x_grund', [112, 160, 178], aus(grund, .05)], ['x_rand', [126, 170, 166], aus(rand.difference(innen), .05)], ['x_blau', [44, 58, 92], aus(unary_union([aussen, innen]).difference(W1).difference(W2), .02)], ['x_schrift', [226, 230, 232], aus(unary_union([W1, W2]), .02)]] + mal
t = t[:a0] + J(mal) + t[a1:]
open(F, 'w', encoding='utf8', newline='').write(t)
