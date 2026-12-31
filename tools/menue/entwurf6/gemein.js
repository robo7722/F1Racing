// Gemeinsame Helfer der Entwürfe: Streckenform als glatte SVG-Linie, Randsteine an engen Stellen
function punkte(k, w, h, dreh = 0) {
  const c = Math.cos(dreh), s = Math.sin(dreh);
  let p = STR[k].p.map(([x, y]) => [x * c - y * s, x * s + y * c]);
  const X = p.map(q => q[0]), Y = p.map(q => q[1]), a = Math.min(...X), b = Math.min(...Y);
  const m = Math.min(w / (Math.max(...X) - a), h / (Math.max(...Y) - b));
  const ox = (w - (Math.max(...X) - a) * m) / 2, oy = (h - (Math.max(...Y) - b) * m) / 2;
  return p.map(q => [(q[0] - a) * m + ox, (q[1] - b) * m + oy]);
}
function glatt(p, zu = true, von = 0, bis = p.length) {
  const n = p.length, g = i => p[(i + n) % n]; let d = `M${g(von)}`;
  for (let i = von; i < bis - (zu ? 0 : 1); i++) {
    const [a, b, c, e] = [g(i - 1), g(i), g(i + 1), g(i + 2)];
    d += `C${b[0] + (c[0] - a[0]) / 6},${b[1] + (c[1] - a[1]) / 6} ${c[0] - (e[0] - b[0]) / 6},${c[1] - (e[1] - b[1]) / 6} ${c}`;
  }
  return d + (zu ? 'Z' : '');
}
function fein(p, n = 900, gl = 7) {        // gleichmäßig unterteilen und glätten
  const P = p.concat([p[0]]), l = [0]; for (let i = 1; i < P.length; i++) l.push(l[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]));
  const G = l[l.length - 1]; let j = 0, q = [];
  for (let i = 0; i < n; i++) { const s = G * i / n; while (l[j + 1] < s) j++; const t = (s - l[j]) / (l[j + 1] - l[j] || 1); q.push([P[j][0] + (P[j + 1][0] - P[j][0]) * t, P[j][1] + (P[j + 1][1] - P[j][1]) * t]); }
  for (let r = 0; r < 3; r++) q = q.map((_, i) => { let x = 0, y = 0; for (let k = -gl; k <= gl; k++) { const a = q[(i + k + n) % n]; x += a[0]; y += a[1]; } return [x / (2 * gl + 1), y / (2 * gl + 1)]; });
  return [q, G / n];
}
function band(k, w, h, o) {                 // Strecke als Fahrbahn mit Randsteinen
  const [p, ds] = fein(punkte(k, w, h, o.dreh || 0), 900, o.gl || 7), n = p.length, b = o.b, g = i => p[(i + n) % n];
  const d = 'M' + p.map(q => q.map(v => v.toFixed(1))).join('L') + 'Z';
  const K = p.map((_, i) => { const a = g(i - 6), c = g(i), e = g(i + 6); let t = Math.atan2(e[1] - c[1], e[0] - c[0]) - Math.atan2(c[1] - a[1], c[0] - a[0]); return Math.atan2(Math.sin(t), Math.cos(t)) / (6 * ds); });
  const N = i => { const a = g(i - 2), c = g(i + 2), l = Math.hypot(c[0] - a[0], c[1] - a[1]) || 1; return [-(c[1] - a[1]) / l, (c[0] - a[0]) / l]; };
  const st = []; let i = 0; const lim = o.lim || .3 / b;
  while (i < n) { if (Math.abs(K[i]) < lim) { i++; continue; } let a = i, v = Math.sign(K[i]), m = 0; while (i < n && K[i] * v > lim * .6) m = Math.max(m, Math.abs(K[i++])); if ((i - a) * ds > b * .5) st.push([a - 2, i + 2, m * b * .75 > 1 ? -v : v]); }
  const L = (d, f, s, x = '') => `<path d="${d}" fill="none" stroke="${f}" stroke-width="${s}" stroke-linejoin="round" ${x}/>`;
  const R = st.map(([a, e, v]) => { const q = []; for (let i = a; i <= e; i++) { const m = N(i), c = g(i); q.push([c[0] + m[0] * v * b * .62, c[1] + m[1] * v * b * .62]); }
    const z = 'M' + q.map(q => q.map(v => v.toFixed(1))).join('L'); return L(z, '#fff', b * .2) + L(z, o.stein || '#e3131b', b * .2, `stroke-dasharray="${b * .34} ${b * .34}"`); }).join('');
  const a = p[0], m = N(0), r = Math.atan2(-m[0], m[1]) * 180 / Math.PI;
  return `<svg viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" style="overflow:visible">
  ${o.schatten ? `<g transform="translate(${b * .4},${b * .55})">${L(d, o.schatten, b * 1.3)}</g>` : ''}${R}
  ${L(d, o.linie || '#fff', b * 1.1)}${L(d, o.asphalt || '#2b2d31', b)}
  <g transform="translate(${a}) rotate(${r})"><rect x="${-b * .09}" y="${-b * .5}" width="${b * .18}" height="${b}" fill="#fff"/></g></svg>`;
}
