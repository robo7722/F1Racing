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

## 26.12.2026: neuer Stand gegen `main` (Frage des Nutzers: „sollte das Spiel jetzt nicht langsamer laufen als vor den Umbauten?“)
Gleiche Messung für beide Stände (`vgl.js`): 22 Autos im Bild, zwölf Punkte je Strecke, volle Bildkette samt Schatten. Deshalb höhere Zahlen als in der Tabelle darüber; nur alt gegen neu vergleichen.

| Strecke | alt, Aufrufe / Tsd. Dreiecke | neu | Unterschied |
|---|---|---|---|
| Spielberg | 291 / 1469 | 295 / 1412 | +1 % / −4 % |
| Monaco | 297 / 1522 | 282 / 1416 | −5 % / −7 % |
| Singapur | 300 / 1322 | 299 / 1378 | 0 % / +4 % |
| Spa | 326 / 1397 | 340 / 1572 | +4 % / +13 % |
| Ungarn | 287 / 1303 | 348 / 1327 | +21 % / +2 % |
| Baku | 325 / 1668 | 321 / 1858 | −1 % / +11 % |

Nach dieser Messung kam die Bündelung der Bodensäume dazu (`saumBuendel`): Ungarn an der schwersten Stelle 438 auf 368 Aufrufe (−16 %), in der Tabelle noch nicht enthalten.

Danach neu gebaut, angesehen (je sechs Fahrerblicke, keine Ladefehler) und an der schwersten von sechs Stellen gemessen, Aufrufe / Tsd. Dreiecke: Austin 409 / 1097, Miami 384 / 956, Spa 369 / 1261, Singapur 362 / 989, Zandvoort 414 / 1201, Interlagos 424 / 1343. Unter der Grenze von 450 Aufrufen bleiben alle; über 1,2 Mio. Dreiecken liegen Spa und Interlagos. Am Startgitter mit 22 Autos samt Schatten sind es überall 600 bis 700 Aufrufe und 3,3 bis 3,8 Mio. Dreiecke, in `main` etwa ebenso viele: Das meiste davon sind die Autos.

Aufrufe und Dreiecke zeigen nur einen Teil: Aufwendigere Shader und mehr Texturen kosten zusätzlich Zeit, das misst nur ein echtes Gerät. Letzte Messung am Surface (23.12., Spielberg, vor den Leistungsarbeiten): neu 10,0 bis 10,4 ms gegen 7,7 bis 8,0 ms, im Cockpit 12,8 bis 13,7 gegen 8,4 bis 8,5 ms. Am S26 wurde nie gemessen.
