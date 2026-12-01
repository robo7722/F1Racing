"""Auslaufprofil je Strecke aus Luftbild-Klassen (erkennen.py) und OSM-Kiesflächen (abgleich.py) ableiten
und als Spieldaten (AUSLAUF.<schlüssel>) ausgeben.

    python tools/auslauf/profil.py SPIEL_ORDNER schlüssel … [--js ausgabe.js] [--bild ordner]

Je 5-m-Station und Seite (Abstände in m ab Fahrbahnrand):
  a  = Ende des Asphalt-Auslaufs (0: nur schmaler Randstreifen)
  k0, k1 = Kiesbett von … bis (0: kein Kies)
  w  = Absperrung (0: Spielwert behalten – Gras ohne klare Grenze, Boxengasse, unsicher)
Kodierung im Spiel: je Wert ein Zeichen, Wert = Zeichencode - 40 (ganze Meter, 0 … 85; Backslash ausgelassen).
"""
import json, os, sys
import numpy as np
HIER = os.path.dirname(os.path.abspath(__file__))
PITOUT = {'yas', 'mia'}
ALPHA = ''.join(chr(c) for c in range(40, 127) if c != 92)   # 86 Zeichen
ZCAP = 36.0   # breitere „Ausläufe“ sind fast immer Fahrerlager, Parkplätze oder Servicewege
# handgebaute Abschnitte (Streckenmeter): Spielwerte behalten – Mexikos Foro Sol (Mauern vor den Rängen), Boxeneinfahrt São Paulo
KORR = {}
_kd = os.path.join(HIER, 'korrekturen')
if os.path.isdir(_kd):
    for _f in os.listdir(_kd):
        if _f.endswith('.json'):
            KORR[_f[:-5]] = json.load(open(os.path.join(_kd, _f)))
AUSNAHMEN = {'mex': [(3500, 3840)], 'bra': [(-360, -200)]}


def enc(v):
    return ''.join(ALPHA[int(max(0, min(85, round(x))))] for x in v)


def runs(s, ch):
    """Längste zusammenhängende Läufe eines Zeichens ab Index"""
    pass


def zone(c, step=0.5, off0=0.4):
    """Auslaufzone aus einer Klassenfolge (A Asphalt, K Kies, G Gras, B Bäume, X Sonstiges).
    Liefert (a, k0, k1, ende, abgeschlossen, hindernis)"""
    n = len(c)
    o = lambda k: off0 + k * step
    k = int((1.5 - off0) / step)              # Randstein überspringen
    # Zonenanfang: erster A/K-Lauf von ≥ 2 m innerhalb der ersten 6 m
    st = None
    while o(k) < 6.0 and k < n:
        if c[k] in 'AK' and all(ch in 'AK' for ch in c[k:k + 4]):
            st = k; break
        k += 1
    obst = None
    for j in range(n - 2):
        if c[j] == 'B' and c[j + 1] == 'B' or c[j:j + 3] == 'XXX':
            obst = o(j); break
    if st is None:
        return 0, 0, 0, 0, False, obst
    gap = {'G': 0, 'X': 0, 'B': 0}
    end = st; closed = False; j = st
    while j < n and o(j) < ZCAP:
        ch = c[j]
        if ch in 'AK':
            end = j; gap = {'G': 0, 'X': 0, 'B': 0}
        else:
            gap[ch] += 1
            if gap['G'] > 4 or gap['B'] >= 2 or gap['X'] >= 4 or sum(gap.values()) > 6:
                closed = 'X' if gap['X'] >= 4 else 'GB'; break
        j += 1
    seg = c[st:end + 1]
    nA, nK = seg.count('A'), seg.count('K')
    # führender Asphaltteil
    a = 0.0
    if seg and seg[0] == 'A':
        q = 0; last = 0
        while q < len(seg):
            w = seg[q:q + 6]
            if w.count('K') >= 4:
                break
            if seg[q] == 'A':
                last = q
            q += 1
        a = o(st + last) + step / 2
    k0 = k1 = 0.0
    if nK >= max(6, 0.3 * len(seg)):
        ks = [q for q, ch in enumerate(seg) if ch == 'K']
        k0, k1 = o(st + ks[0]), o(st + ks[-1]) + step / 2
        if a > k0:
            a = 0.0 if a - k0 > 0 else a
    if not k1 and nA < 4:
        return 0, 0, 0, 0, False, obst
    return a, k0, k1, o(end) + step / 2, closed, obst


def gauss(v, sig, mask=None):
    """Gauß-Glättung auf dem geschlossenen Rundkurs; mit mask nur über die markierten Stationen (andere bleiben, wie sie sind)"""
    v = np.asarray(v, float); n = len(v); r = int(3 * sig) + 1
    w = np.exp(-0.5 * (np.arange(-r, r + 1) / sig) ** 2)
    m = np.ones(n, bool) if mask is None else np.asarray(mask, bool)
    out = v.copy()
    for i in range(n):
        if not m[i]: continue
        idx = [(i + d) % n for d in range(-r, r + 1)]
        mm = m[idx]
        out[i] = (v[idx] * w * mm).sum() / (w * mm).sum()
    return out


def medfilt(v, r):
    v = np.asarray(v, float); n = len(v)
    return np.array([np.median(v[[(i + d) % n for d in range(-r, r + 1)]]) for i in range(n)])


def profil(dirg, k):
    E = json.load(open(os.path.join(dirg, k + '.json')))
    LB = json.load(open(os.path.join(HIER, 'mess', k + '_lb.json')))
    M = json.load(open(os.path.join(HIER, 'mess', k + '.json')))
    N, DS, L = E['N'], E['DS'], E['L']
    HW = np.array(E['HW']); WL = np.array(E['WL']); WR = np.array(E['WR']); KS = np.array(E['KS'])
    ins = 1 if KS.sum() > 0 else -1
    pit = E.get('pit', ins * (-1 if k in PITOUT else 1))
    ns = len(LB['st'])
    # Kies aus OSM (wo erfasst) oder aus der Farberkennung (nur wenn OSM gar keinen Kies kennt): trockenes Gras sieht im Luftbild wie Kies aus
    osm_k = np.mean([bool(r[nm]['gout']) for r in M['st'] for nm in 'LR'])
    nur_osm = osm_k > 0.03
    out = {'_modus': 'OSM-Kies' if nur_osm else 'Luftbild-Kies'}
    for sd, nm in ((-1, 'L'), (1, 'R')):
        A = np.zeros(ns); K0 = np.zeros(ns); K1 = np.zeros(ns); Wn = np.zeros(ns); OB = np.full(ns, 99.0); CL = np.zeros(ns)
        for q, row in enumerate(LB['st']):
            a, k0, k1, end, closed, obst = zone(row[nm].replace('K', 'G') if nur_osm else row[nm], LB['step'], LB['off0'])
            mo = M['st'][q][nm] if q < len(M['st']) else None
            if mo and mo['gout'] and mo['gout'] - mo['gin'] > 2:   # OSM-Kiesfläche: verlässlicher als die Farbe
                g0, g1 = mo['gin'] - HW[row['i']], mo['gout'] - HW[row['i']]
                k0 = min(k0, g0) if k1 else g0; k1 = max(k1, g1); end = max(end, k1); closed = closed or 'GB'
            A[q], K0[q], K1[q] = a, k0, k1
            if end >= 6 and closed:
                Wn[q] = end + 1.0
                gw = (WL if sd < 0 else WR)[row['i']] - HW[row['i']]
                if closed == 'X' and Wn[q] < gw:   # bemalte Flächen/Bauten: unsicher – nur nach außen verschieben
                    Wn[q] = 0
            OB[q] = obst if obst is not None else 99.0
        # 1) Ausreißer weg: Median über 25 m
        A = medfilt(A, 2); K0 = medfilt(K0, 2); K1 = medfilt(K1, 2); Wn = medfilt(Wn, 2); OB = medfilt(OB, 2)
        # 2) Kurveninnenseite: Querschnitte fächern auf – nichts weiter als 70 % des Radius (wie foldLim im Spiel)
        for q, row in enumerate(LB['st']):
            i = row['i']; kk = 0.0
            for d in range(-8, 9):
                k2 = KS[(i + d) % N]
                if abs(k2) > abs(kk):
                    kk = k2
            if abs(kk) > 1 / 400 and (kk > 0) == (sd > 0):
                cap = max(2.0, 0.7 / abs(kk) - HW[i])
                A[q] = min(A[q], cap); K1[q] = min(K1[q], cap); K0[q] = min(K0[q], K1[q])
                if Wn[q] > cap + 1: Wn[q] = cap + 1
        if not nur_osm:   # Kies nur aus der Farbe: nur in Kurvenbereichen (auf Geraden ist Beige fast immer trockenes Gras)
            for q, row in enumerate(LB['st']):
                i = row['i']
                if max(abs(KS[(i + d) % N]) for d in range(-30, 31, 3)) < 1 / 250:
                    K0[q] = K1[q] = 0
        # 3) Rückfallwert der Absperrung (Faustregel, aber nie in Bäume/Gebäude, in Schikanen nicht dicht am Randstein)
        W = WL if sd < 0 else WR
        FIX = np.zeros(ns, bool)
        for q, row in enumerate(LB['st']):
            i = row['i']; s = q * 5.0
            if any(a0 <= s - (L if a0 < 0 and s > L / 2 else 0) <= b0 for a0, b0 in AUSNAHMEN.get(k, [])) or (sd == pit and (s >= L - 420 or s <= 270)):
                FIX[q] = True; continue   # Ausnahmen und Boxengasse: Spielwerte behalten
            if Wn[q] <= 0:
                w = W[i] - HW[i]
                if w < 6 and OB[q] > 10:
                    w = min(10.0, OB[q] - 1.5)
                if OB[q] < 99:
                    w = min(w, OB[q] - 1.0)
                Wn[q] = max(w, 2.2)
        # 4) Korrekturen aus der Bildprüfung (korrekturen/<k>.json) – vor dem Glätten, damit auch sie weich eingebunden werden
        for c in KORR.get(k, []):
            if nm not in c['seite']:
                continue
            for q in range(ns):
                s = q * 5.0
                if not (c['von'] <= s <= c['bis'] or (c['von'] > c['bis'] and (s >= c['von'] or s <= c['bis']))):
                    continue
                if c.get('asphalt_bis') is not None: A[q] = c['asphalt_bis']
                if c.get('kies_bis') is not None:
                    K1[q] = c['kies_bis']; K0[q] = c.get('kies_von') or max(1.5, A[q]) if K1[q] else 0
                if c.get('wand') is not None and not FIX[q]: Wn[q] = c['wand']
        # 5) Glätten: Absperrung in ruhigen Bögen, Flächen mit glatten Umrissen (die Kante zwischen den Belägen bleibt hart – eigene Flächen im Spiel)
        Wn = gauss(Wn, 2.5, ~FIX)
        for _ in range(2):   # höchstens 2,5 m Abstandsänderung je 5 m (≈ 27°, wie echte Auslaufenden), nur nach innen begrenzen
            for q in range(1, 2 * ns):
                a0, b0 = (q - 1) % ns, q % ns
                if not FIX[b0] and not FIX[a0]: Wn[b0] = min(Wn[b0], Wn[a0] + 2.5)
            for q in range(2 * ns, 0, -1):
                a0, b0 = q % ns, (q - 1) % ns
                if not FIX[b0] and not FIX[a0]: Wn[b0] = min(Wn[b0], Wn[a0] + 2.5)
        Wn = gauss(Wn, 1.2, ~FIX)
        Wn[FIX] = 0
        A = gauss(A, 1.4); A[A < 1.0] = 0
        has = K1 - K0 > 0.5
        wd = np.where(has, K1 - np.maximum(K0, 1.5), 0)
        k0f = K0.copy()   # Kiesanfang auch zwischen den Kiesstationen bekannt (für die Auslaufkanten)
        for q in range(ns):
            if not has[q]:
                for d in range(1, 6):
                    if has[(q - d) % ns]: k0f[q] = K0[(q - d) % ns]; break
                    if has[(q + d) % ns]: k0f[q] = K0[(q + d) % ns]; break
        wd = gauss(wd, 1.6)   # Kiesbett läuft an den Enden schräg aus statt im Treppenschnitt
        k0f = gauss(np.maximum(k0f, 1.5), 1.6)
        K0 = np.where(wd > 1.5, k0f, 0); K1 = np.where(wd > 1.5, k0f + wd, 0)
        A[FIX] = 0; K0[FIX] = 0; K1[FIX] = 0
        out[nm] = {'a': A, 'k0': K0, 'k1': K1, 'w': Wn}
    return E, out


def js(k, out):
    return (f"AUSLAUF.{k} = {{ al: '{enc(out['L']['a'])}', kl0: '{enc(out['L']['k0'])}', kl1: '{enc(out['L']['k1'])}', wl: '{enc(out['L']['w'])}',\n"
            f"  ar: '{enc(out['R']['a'])}', kr0: '{enc(out['R']['k0'])}', kr1: '{enc(out['R']['k1'])}', wr: '{enc(out['R']['w'])}' }};")


def neu_wande(E, out):
    """Absperrungsabstand von der Mittellinie je Spielindex (für Vergleichsbilder)"""
    N, DS = E['N'], E['DS']; HW = np.array(E['HW'])
    res = []
    for nm, W0 in (('L', np.array(E['WL'])), ('R', np.array(E['WR']))):
        w = out[nm]['w']; W = W0.copy(); ns = len(w)
        for i in range(N):
            f = i * DS / 5.0; q = int(f) % ns; q2 = (q + 1) % ns; t = f - int(f)
            v = w[q] * (1 - t) + w[q2] * t if w[q] > 0 and w[q2] > 0 else (w[q] if t < .5 else w[q2])
            if v > 0:
                W[i] = HW[i] + v
        for _ in range(2):   # wie im Spiel: höchstens 0,5 m je Meter, dann runden
            for i in range(2 * N): j = i % N; W[(i + 1) % N] = min(W[(i + 1) % N], W[j] + 0.5 * DS)
            for i in range(2 * N, 0, -1): j = i % N; W[(i - 1) % N] = min(W[(i - 1) % N], W[j] + 0.5 * DS)
        W = np.maximum(gauss(W, 3.0), HW + 1.6)
        res.append(W)
    return res


def flaechen(E, out):
    N, DS = E['N'], E['DS']; HW = np.array(E['HW']); r = []
    for nm, sg in (('L', -1), ('R', 1)):
        P = out[nm]; ns = len(P['a'])
        at = lambda v: np.array([v[int(i * DS / 5) % ns] for i in range(N)])
        a, k0, k1 = at(P['a']), at(P['k0']), at(P['k1'])
        r.append((sg, HW, HW + a, (70, 110, 255, 110)))
        r.append((sg, HW + np.maximum(k0, 1.5), HW + k1, (255, 210, 0, 120)))
    return r


if __name__ == '__main__':
    a = sys.argv
    opt = lambda n, d=None: a[a.index(n) + 1] if n in a else d
    dirg = a[1]; keys = [x for j, x in enumerate(a[2:], 2) if not x.startswith('--') and not a[j - 1].startswith('--')]
    lines = []
    for k in keys:
        E, out = profil(dirg, k)
        lines.append(js(k, out))
        print(k, out['_modus'], 'Kies L/R', f"{(out['L']['k1'] > 0).mean():.0%}/{(out['R']['k1'] > 0).mean():.0%}", 'Asphalt L/R', f"{(out['L']['a'] > 2.5).mean():.0%}/{(out['R']['a'] > 2.5).mean():.0%}", 'Wand neu L/R', f"{(out['L']['w'] > 0).mean():.0%}/{(out['R']['w'] > 0).mean():.0%}")
        if opt('--bild'):
            sys.path.insert(0, HIER)
            import luftbild
            nw = neu_wande(E, out)
            os.makedirs(opt('--bild'), exist_ok=True)
            fl = flaechen(E, out)
            luftbild.overlay(E, k, 17, None, None, nw, os.path.join(opt('--bild'), k + '_neu.jpg'), fl)
            if opt('--von'):
                luftbild.overlay(E, k, 18, float(opt('--von')), float(opt('--bis')), nw, os.path.join(opt('--bild'), f"{k}_neu_{opt('--von')}.jpg"), fl)
    if opt('--js'):
        open(opt('--js'), 'w').write('\n'.join(lines) + '\n')
