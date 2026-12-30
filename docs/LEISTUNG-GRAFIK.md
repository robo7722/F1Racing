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

## Startgitter und Autoschatten (26.12.2026)
- **Gegner beim Aufstellen:** Alle Autos begannen in der feinsten Stufe und blendeten dann über, dabei wurden beide Stufen gezeichnet. Solange die Ampel läuft, schaltet `lodStep` jetzt sofort um. Barcelona, 22 Autos, Verfolgerkamera: 379 auf 355 Aufrufe, 1,47 auf 1,02 Mio. Dreiecke. Nach dem Start bleibt die weiche Überblendung.
- **Autoschatten:** 9 statt 17 Abfragen der Schattenkarte je Bildpunkt (3 x 3 mit weicher Gewichtung, im Baustein `shadowmap_pars_fragment`). Am Bild in Barcelona sauber. Zeitgewinn am Handy noch nicht gemessen. Gegenprobe mit `window.__altSchatten` vor dem Laden.
- **Regen am Tag:** Die Schattenkarte wird nicht mehr gezeichnet (Sonne nur 7 bis 12 %). Barcelona, Startgitter: 365 auf 343 Aufrufe, 1.464.000 auf 1.411.000 Dreiecke, kein sichtbarer Unterschied. Nachtregen unverändert.
- **Startgitter ohne laufende Überblendung gemessen:** Spa 250 Aufrufe und 955.000 Dreiecke (letzter Startplatz 280 und 1.215.000), Singapur 295 und 825.000.
- **Geprüft nach dem Bündeln der Säume, je sechs Fahrerblicke:** Montréal, Melbourne, Suzuka, Ungarn sauber, Las Vegas (vier Blicke) ebenso.

## Speicher und Mondlicht (26.12.2026)
- **Speicher Stadtstrecken:** Der Gebäude-Baustein `wzABau` hielt nach dem Bau seine Rohlisten fest. Skriptspeicher in Monaco 282 auf 70 MB; danach Singapur 60 MB und Baku 73 MB (beide vorher nicht gemessen), Vergleich Barcelona 83 MB. Bilder unverändert. Wahrscheinliche Ursache des alten Absturzes in Monaco, Beweis nur am Handy möglich.
- **Messen:** `python3 tools/pruefen/probe.py <strecke> --port P --halde` zeigt, welche Funktionen nach dem Bau Skriptspeicher festhalten.
- **Mondlicht aus:** Auf reinen Nachtstrecken lief neben dem Flutlicht ein zweites, unsichtbar schwaches Richtungslicht mit. Es ist jetzt aus (Jeddah im Mittel 2 % dunkler, mit bloßem Auge gleich). Abu Dhabi behält die Sonne für den Rennverlauf. `window.__mond = 1` schaltet es zum Vergleich wieder ein.
- **Spielberg** nach Autostufen und Schattenfilter: Netzsumme unverändert.
- **Schatten des eigenen Autos (26.12.):** auch dieses Auto wirft den Schatten jetzt über die einfache Schattenfigur. Schattenwerfer Verfolgerkamera 10 Netze mit 52.407 auf 3 mit 10.911 Dreiecken, Cockpit 7 mit 112.076 auf 2 mit 32.632. Schatten und Cockpit vergrößert verglichen, praktisch gleich; Spielberg-Summe unverändert. Vergleich mit `window.__noShp = 1`.
- **Noch möglich, nicht gebaut:** Normalen der Bauten mit halber Genauigkeit (Speicher), einseitige Fassaden.

- **Arbeitsspeicher aller Strecken (26.12.2026, `speicherFrei()`):** Netze und Zeichnungen liegen nach dem Laden auf der Grafikkarte, die Kopie im Arbeitsspeicher wird geleert. Gespart in MB (Netze + Zeichnungen): baku 170+51, mad 85+128, mc 111+32, mex 68+73, sgp 79+57, yas 74+60, spa 66+43, cota 70+37, sil 88+18, bhr 86+18, jed 49+55, bcn 52+51, chn 73+23, rbr 71+23, mia 47+42, mtl 43+46, bra 67+21, qat 43+42, suz 67+17, vegas 58+26, mel 39+36, hun 40+22, zan 44+17, monza 42+14. Im Mittel 107 MB, 24 Strecken geprüft mit `probe.py <strecke> --race --frei --script tools/pruefen/speicherfrei.js` (Fahrt, Regen, Verlust der Grafikkarte): keine Fehler. Nordschleife: Prüflauf in der Zeit nicht fertig geworden, wird allein wiederholt.

- **Grafikspeicher der Texturen (26.12.2026, gerechnet aus Breite × Höhe × 5,33):** Madrid 520 auf 461 MB, weil eine einzige Lackzeichnung (Schrift LUMEA, m 2104) mit 2048 × 7281 Bildpunkten 79 MB belegte; jetzt 1024 × 3640, am Bild gleich. Montréal 343, Mexiko 464, Monaco 291 MB, dort keine einzelne Zeichnung über 27 MB. Richtwert für Bodenschriften: 20 bis 40 Bildpunkte je Meter.
- Ebenso gemessen: Las Vegas 273, Bahrain 287, Jeddah 344, Katar 378 MB (größte Einzeldatei `wz_qat_teppich.jpg`, 45 MB, nicht geändert).

## 60-Bilder-Modus, Cockpit und TV-Kamera (3.27, 30.12.2026)
Anlass: Nutzer 29.12.2026 „60FPS Modus erzeugt noch Rückler, ohne Cap läuft es flüssig aber Handy wird heiß.“ Am Handy noch nicht bestätigt.
- **Fester Zeigetakt:** Bei 120-Hz-Anzeige wird ein Bild berechnet und erst beim nächsten Anzeigetakt gezeigt, dazu läuft die Spielzeit geglättet. Nachgestellt (`zeigetakt.js`): 16,67 ms je Bild, mit Zittern 16,26 bis 16,94. Preis: rund 8 ms mehr Verzögerung. Bei 60 Hz unverändert.
- **Durchsichtige beidseitige Flächen in einem Durchgang** (`einPass`): Neuaufbereitung von Werkstoffen je Bild 10 bis 16 auf 0. Bildvergleich (`doppelpass.js`): Monaco und Spielberg 0 Bildpunkte, Singapur höchstens 141 mit kleiner Abweichung.
- **Zeichenaufrufe vorher/nachher je Kamera (0/1/2 Cockpit/3 TV):** Barcelona 239/406/200/155 auf 224/386/187/143, Spielberg 230/355/189/187 auf 207/325/167/173.
- **Vier Texturen (Ärmel, Handschuh, Fahrer, Stoff)** wurden erst beim ersten Bild im Cockpit hochgeladen, jetzt beim Laden (`spaetshader.js`: 4 auf 0). Neue Shader im Rennen: keine.
- **Cockpitteile:** Alle Netze über 1.500 Dreiecke sind im Bild zu sehen (`unsichtbar.js`, geradeaus und zu beiden Seiten), dort ist nichts zu sparen.

## Ladezeit (26.12.2026)
- **Bauzeit der Strecke, alt auf neu** (Millisekunden in der Cloud, nur als Verhältnis brauchbar): Spielberg 12.740 auf 8.924, Monaco 14.499 auf 6.148, Abu Dhabi 21.611 auf 8.645, Suzuka 31.627 auf 17.023, Shanghai 13.276 auf 8.746, Bahrain 17.912 auf 14.072, Barcelona 12.139 auf 7.610, Ungarn 10.643 auf 7.397, Zandvoort 15.875 auf 9.986, Baku 14.980 auf 10.799, Interlagos 29.961 auf 18.076, Katar 11.186 auf 6.811, Silverstone 27.483 auf 12.543, Spa 18.195 auf 10.247, Nordschleife 24.841 auf 18.452. Kein klarer Gewinn: Singapur, Melbourne, Monza, Las Vegas (3.880 auf 5.458), Montréal, Madrid, Austin, Mexiko. Jeddah und Miami: Zeit wegen Überlast des Rechners nicht verwertbar. Je ein Lauf, Rechner nebenher belegt. Eckpunktsummen auf allen 25 Strecken alt und neu genau gleich.
- **Wodurch:** Zwischenspeicher für die Bodenhöhe (`TERRZ`), Vorprüfung bei Vielecken (`VIELECK`), Zellenlisten bei Suzuka, schnellere Lochsuche.
- **Autobilder** (`liveries/`, 21 MB) wurden bei jedem Start einzeln am Server nachgefragt, jetzt liegen sie mit Prüfsumme im Dauerspeicher.
- **App:** Einstellungen, Extras: alles einmal herunterladen (314 Dateien, 94 MB). Nicht dabei: Musik und Modelle der Klassiker. Am Handy nicht gemessen.

## Ruckler nach 3.13 (3.14, 27.12.2026)
Anlass: Nutzer nach dem Test von 3.13 „Weniger wärme, dafür mehr ruckler“. Wahrscheinliche Ursache, am Gerät noch nicht bestätigt: Die neue Begrenzung auf 60 Bilder ging von 60 oder 120 Hz aus. Schaltet das Handy auf 80 oder 96 Hz oder wechselt es, kamen die Bilder ungleichmäßig.
- Begrenzung misst jetzt den wirklichen Bildschirmtakt und lässt jedes zweite Bild nur ab 92 Hz aus. Gerechnet mit `tools/pruefen/bildtakt.js`: 60 Hz 60 Bilder, 80 Hz 80, 96 Hz 48, 120 Hz 60, jeweils gleichmäßig.
- Bewuchs wird beim Umschalten wieder als ganze Liste hochgeladen, weiter über mehrere Bilder verteilt; viele kleine Teilstücke können auf dem Handy stocken.
- Neue Shader während der Fahrt als Ursache unwahrscheinlich: Spa, 420 Bilder, keine neuen.
Die übrigen Einsparungen aus 3.13 bleiben.

## Wärme und kleine Ruckler am Handy (3.13, 26.12.2026)
Anlass: Nutzer nach dem Test von 3.12 „Handy wird noch zu heiß und es gibt kleine Rückler“. Ohne Bildverlust geändert, gemessen in voller Fahrt (Spielberg, Spa) alt gegen neu:

| Was | vorher | jetzt |
|---|---|---|
| Kantenglättung zusammenrechnen, Helm- und TV-Kamera, je Bild | 3 | 1 |
| Tiefenbild mitkopieren (trocken, Grafik „Schön“), je Bild | 1 bis 3 | 0 (nur Regen und Ultra) |
| Funken, Rauch, Staub hochladen, je Bild sobald ein Teilchen lebt | 112 KB | 4 bis 20 KB |
| Bewuchs nah/fern umschalten (Spa) | alle Gruppen im selben Bild, Spitze 249 KB | über mehrere Bilder verteilt, Spitze 158 KB (noch samt altem Teilchenpuffer) |
| Bildtakt am Handy | so schnell wie der Bildschirm (120 Hz) | 60 als Vorgabe, auch in Menü und Showroom; Schalter bleibt |

Dazu: Nachschärfen und Farbsaum werden in unscharfen Bildteilen nicht mehr gerechnet, das Raster des Lenkrad-Displays wird nur einmal gezeichnet, alte Bildspeicher werden beim Umschalten der Grafik freigegeben.
Offen: Temperatur und Ruckler sind nur am Handy messbar. Nächste mögliche Stufe, leicht sichtbar und nur mit Go: Auflösung am Handy von 1,1 auf 0,9 Megapixel (`basePR`).

### Historische Cockpits (W1, 30.12.2026)
Zeichenaufrufe je Bild und Tausend Dreiecke, Spielberg, höchste Grafikstufe, volles Feld; Cockpitansicht (Kamera 2), alle 3 KB Daten je Bild:

| Auto | vorher | neu |
|---|---|---|
| Ferrari 312 | 360 / 1556 | 368 / 1552 |
| Lotus 49C | 366 / 1555 | 372 / 1560 |
| McLaren MP4/4 | 356 / 1577 | 368 / 1598 |
| McLaren MP4/13 | 376 / 1573 | 381 / 1581 |
| Ferrari F2004 | 360 / 1569 | 369 / 1574 |
| Red Bull RB8 | 367 / 1559 | 370 / 1559 |

Nach der Überarbeitung, frisch gebaut, Grafikstufe `high`, Kamera 2: Ferrari 312 369 / 1537, Lotus 375 / 1543, MP4/4 368 / 1588, MP4/13 382 / 1568, F2004 368 / 1560, RB8 372 / 1550; Kamera 3: 359 bis 384 Aufrufe. Rund 600 Aufrufe in einer späteren Messung kamen von der Stufe `ultra`: Umgebungsverdeckung (`GTAOPass`) zeichnet die Szene ein weiteres Mal, rund 229 Aufrufe.

Zwischenstand vor der Überarbeitung, TV über dem Helm (Kamera 3): alle +2 bis +12 Aufrufe. Zwischenstand vor dem Zusammenlegen der Knöpfe: bis +34. Wärme und Bildrate nur am Handy messbar.
