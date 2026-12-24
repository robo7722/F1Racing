"""Farbstich der Fahrbahn messen. python3 weiss.py <Bilder…>  Je Bild: Median der grauen Bildpunkte im Fahrbahnfeld (Mitte unten),
Stich = R-G und B-G bei Helligkeit 128 gerechnet; dazu die hellsten, wenig bunten Bildpunkte (weiße Linien, Beton)."""
import sys, numpy as np
from PIL import Image
def stich(p):
    m = np.median(p, axis=0); f = 128 / max(m.mean(), 1); return m, (m[0] - m[1]) * f, (m[2] - m[1]) * f
A = []
for d in sys.argv[1:]:
    a = np.asarray(Image.open(d).convert('RGB')).astype(float); h, w, _ = a.shape
    f = a[int(h * .66):int(h * .97), int(w * .28):int(w * .72)].reshape(-1, 3); s = f.max(1) - f.min(1); g = f[s < 45 + .1 * f.mean(1)]
    if len(g) < 500: continue
    m, r, b = stich(g); q = g[g.mean(1) > np.percentile(g.mean(1), 97)]; _, wr, wb = stich(q); A.append((r, b, wr, wb, m.mean()))
    if len(sys.argv) < 8: print(d.split('/')[-1], m.astype(int), 'R-G %+.1f B-G %+.1f | hell R-G %+.1f B-G %+.1f' % (r, b, wr, wb))
A = np.array(A); M = np.median(A, 0); print('Fahrbahn R-G %+.1f  B-G %+.1f | helle Stellen R-G %+.1f  B-G %+.1f | Helligkeit %d | Streuung B-G %.1f' % (*M, A[:, 1].std()))
