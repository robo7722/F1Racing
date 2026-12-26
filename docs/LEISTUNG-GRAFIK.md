# Leistung Grafik-Umbau (Kurzmessung 23.12.2026, Spielberg)

Gemessen mit `qc/leistung.js` auf dem Surface, 1250×625, volles Feld, Mittel aus 8 Stellen; je Stand 2 Läufe. Auf dem S26 noch nie gemessen.

| | v3.09 (main) | Umbau vorher | Umbau jetzt |
|---|---|---|---|
| Zeichenaufrufe Verfolger | 197 | 227 | 211 |
| Dreiecke Verfolger (Mittel / schwerste Stelle) | 652k / 701k | 798k / 1.177k | 674k / 822k |
| Zeit je Bild Verfolger | 7,7–8,0 ms | 11,2 ms | 10,0–10,4 ms |
| Zeit je Bild Cockpit | 8,4–8,5 ms | 13,4 ms | 12,8–13,7 ms |

Zeiten schwanken je Lauf um rund 1–2 ms, Aufrufe und Dreiecke nicht.

Eingebaut: Grasbänder räumlich geteilt (chunkStrips), ferne Ebene zuletzt, einfacher Fahrer in der Verfolgeransicht, Unterholz mit Nahstufe, 3D-Bäume 46 statt 70 m tief, Dreck-Rauschen nur wo Dreck ist.

Offen für den gründlichen Lauf am Schluss: Cockpit rund 4–5 ms teurer als früher, verteilt auf Lenkrad (3 Netze, 22k Dreiecke), Arme/Handschuhe (30k, Stoff-Shader), eigene Karosserie, Spiegel. Der Lack-Shader selbst kostet nur rund 0,4 ms (qc-Abschaltprobe).

## Starkregen, 3.10 gegen 3.11 (23.12.2026, Surface, Spielberg, 1250x600, je 2 Läufe, einzeln gemessen)
| Stelle | 3.10 | 3.11 |
|---|---|---|
| Verfolger, Runde 2 % | 10,2 ms | 11,3 ms (+11 %) |
| Verfolger, Runde 25 % | 9,1 ms | 11,3 ms (+24 %) |
| Cockpit, Runde 50 % | 13,1 ms | 14,0 ms (+7 %) |
| Verfolger, Runde 75 % | 12,3 ms | 14,2 ms (+16 %) |

Auf dem S26 nicht gemessen. Falls Regen dort ruckelt: zuerst die Kameratropfen und die Gischtdichte senken.

## 26.12.2026: Zeichenaufrufe und Dreiecke gesenkt
Gemessen an neun Punkten je Strecke mit Autos, ohne Millisekunden (Cloud ohne Grafikkarte). Ziel: unter 450 Aufrufe, unter 1,2 Mio. Dreiecke.

| Strecke | schwerste Stelle | Aufrufe | Tsd. Dreiecke |
|---|---|---|---|
| Monaco vorher | m 2987 | 461 | 1406 |
| Monaco nachher | m 2987 | 352 | 1097 |
| Singapur | m 609 | 382 | 983 |
| Montréal | m 3909 | 392 | 787 |
| Austin | m 2503 | 430 | 794 |

Bausteine: `kachelGrob()` (Bodenraster), Häuserkästen in größeren Kacheln, Fernstufe ferner Häuser in `chunkInstances`. Bildrate am Handy steht noch aus.
