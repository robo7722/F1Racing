# Mexiko: Punktliste und Funde (Stand 26.12.2026)

Grundlage: Luftbild Esri World Imagery (Wayback 02.12.2022 und 24.02.2025), OpenStreetMap, gefahrene Linie und Höhen aus den Positionsdaten von OpenF1. Fotos: Zuschauersicht je Tribüne (gpdestinations.com, oversteer48.com, thef1spectator.com), Rennwochenenden (autosport.com, Mercedes, Aston Martin). Kamerastandorte der Mappe: `tools/pruefen/mappen/mex.js`. Kritiker Runde 1 am 26.12.2026, Funde unten.

## Gebaut und am vergrößerten Bild geprüft
- [x] MX1 Streckenlinie, Fahrbahnbreiten und Höhen neu, Startplätze
- [x] MX2 Banden je Seite nach Luftbild, freie Züge an den Ausläufen, nur fiktive Marken; Ein- und Ausfahrt der Boxengasse geschlossen
- [x] MX3 Asphaltausläufe, Rasen und Randsteine nach Luftbild, Lackflächen (Kurve 1 bis 3, Esses, Stadion)
- [x] MX4 Stadion (Foro Sol) mit umlaufendem Kragdach, Rängen, Gästen, Durchfahrt und Bemalung; Podium
- [x] MX5 Boxengebäude mit zwei Balkonen, Gästen, elf Teamfeldern, Kommandoständen, Belag bis unter die Tore
- [x] MX6 Haupttribüne mit Segeldächern, übrige Tribünen an ihrem Standort, Zeltsuiten mit Gästen vor der Zielkurve
- [x] MX7 Palacio de los Deportes, ovale Halle mit türkisem Dach, Hallen östlich von Kurve 4 bis 6
- [x] MX8 Fußgängerbrücken als Stahlfachwerk, Straßenbrücke, zwei Brücken am Stadionausgang, Startbogen
- [x] MX9 Park aus dem Luftbildraster bepflanzt, niedrige Parkbauten statt erfundener Wohnblöcke, keine Wege hinter den Banden

## Alte Funde
- [x] VELOCE-Tafel m 2211 · [x] Lücken im Publikum und braune Dachunterseite im Stadion m 3700 · [x] grobe Tribünenrückseiten m 3764 (alle durch Neubau ersetzt)

## Sichtbarkeit beim Fahren (`sicht.js`, größter Sehwinkel)
Boxengebäude 62 Grad, Haupttribüne 58, Tribüne m 2000 38, Tribüne Kurve 5 37, türkise Kuppel 34, Stadion Südrang 31, Nordrang 30, Palacio-Kuppel 27, Fußgängerbrücke 18, Hallen östlich m 1100 17, rotes Haus im Fahrerlager 2 (schlicht gebaut), Teamhäuser nicht zu sehen (entfallen).

## Prüfläufe (Endstand, Commit f6b69ec)
| Prüfung | Ergebnis |
|---|---|
| Rundgang alle 40 m, beide Richtungen (216 Blicke), dazu Boxengasse von innen | vollständig auf Übersichtsblättern angesehen, kein neuer Fund |
| `boxendicht`, `boxen_flutung` | 0 offene Stellen; Boxengasse von der Fahrbahn aus nicht erreichbar (`boxen_flutung` zuletzt auf f431410, danach nur Büsche entfernt), Ein- und Ausfahrt am Bild geprüft |
| `innen_bande` | nichts Unzulässiges auf der befahrbaren Seite, am Stadionausgang nur Überhang ab 2,4 m Höhe |
| `gras_im_auslauf` | 7.155 Punkte, 0 Treffer |
| Lochsuche | 23.724 Strahlen, 0 leer |
| `splitter`, `dreiecke` | 0 Meldungen, 0 Keile |
| `ecken` | 103 Meldungen, überwiegend weiße Linien; zwölf Stellen angesehen, unauffällig, die übrigen nicht einzeln |
| `weiss` | Fahrbahn Rot gegen Grün −1,5, Blau gegen Grün +3,0 |
| `klippf` | 8 Meldungen, 70 geprüfte Objekte, 5.316 Punkte |
| `klippd`, alle Netze sichtbar, 1.500 Stichproben je Netz | 17 Meldungen, 120 Objekte, 17.692 Punkte |
| `klippf`, alle Netze sichtbar | 19 Meldungen, 120 Objekte, 5.484 Punkte. Arten angesehen, am Bild kein Flimmern: Lagen im Hausbausatz, Boxendecke, Startportal, Stadionstahl gegen Geländer; ein Busch im Wald bei m 3336 unauffällig |
| `tex` | gezeichnet nur Schilder und Ziellinie, einfarbig nur Kleinteile und Fernflächen |
| Ladefehler | `FEHLER_SEITE []`, keine ausgelassenen Bauten |
| Andere Strecken | Spielberg unverändert: 245 Netze, 11.324.171 Punkte, wie die Referenz; übrige Strecken nicht geladen |
| Leistung mit 22 Autos | 281 auf 328 Zeichenaufrufe, 811.000 auf 798.000 Dreiecke im Mittel, höchstens 1.496.000 auf 1.532.000 (Autos schwanken je Messung) |
| Leistung ohne Autos | 217 auf 253 Zeichenaufrufe, 532.000 auf 534.000 Dreiecke, höchstens 833.000 auf 838.000 |

## Offen
- [ ] Kritiker und Probefahrt des Nutzers (neue Linie, Höhen, Banden)
- [ ] Bildrate am Handy nicht geprüft; rund 40 Zeichenaufrufe mehr als vorher
- [ ] Frage an den Nutzer: Das Baseball-Stadion Alfredo Harp Helú steht in echt rechts der Startgeraden. In v2.33 wurde es auf Wunsch entfernt, deshalb nicht gebaut
- [ ] Die echte Ziellinie liegt rund 230 m von der Startlinie entfernt, im Spiel sind beide gleich
- [ ] Baumarten aus den gemeinsamen Fototafeln, darunter Fichten und Birken, nicht die Arten des Parks
- [ ] Bemalung im Stadion wechselt je Jahr: die Schmetterlinge eines Fotos und Sponsorenflächen fehlen
- [ ] helle Tribüne westlich der Boxen nicht gebaut
- [ ] Berge sind vom Auto aus hinter den Bäumen kaum zu sehen
- [ ] Fotos 07 und 11 der Mappe sind von 2015/16, die Hallen östlich von Kurve 4 bis 6 fehlen darauf

## Kritiker Runde 1 (26.12.2026): durchgefallen, 6 A, 5 B, 1 C
| Nr. | Stufe | Fund (Pixel im Spielbild 1280 x 520) | Stand |
|---|---|---|---|
| MK1 | A | Haupttribüne, Dach (spiel_02 x 800-1280 y 0-240; spiel_03 x 0-445 y 0-220): dünne glatte helle Platten, wenige Rohre, die an der Dachkante frei enden. foto_02: geschlossenes, leicht gewölbtes Dach, dunkle Stahlträger dicht und gleichmäßig, Längsträger, Strahler. | offen |
| MK2 | A | Wiese zwischen Haupttribüne und Strecke (spiel_02 x 400-785; spiel_03 x 335-800): leerer Rasenstreifen breiter als die halbe Fahrbahn. In foto_02/03 reichen die Ränge fast bis Zaun und Mauer. | offen |
| MK3 | A | Dunkle Hallen innen Kurve 4 bis 6 (spiel_07 x 745-1280 y 235-345; spiel_08 x 0-510; spiel_11 x 0-635; spiel_09 x 888-1055 y 222-278): lange graublaue Kästen mit Fensterband direkt hinter der Bande, in spiel_09 ohne Weg im Rasen. foto_07/11 (2015/16): offene Betriebsfläche, Bildschirme, Masten, Bäume. Am Luftbild 2025 klären: Stehen die Hallen dort, dann nach neuerem Foto gestalten; stehen sie nicht, weg. | offen |
| MK4 | A | Auslauf Kurve 4 bis 6 als eckige Vielecke (spiel_07 x 735-1105 y 320-520, Ecken 775/395 und 890/320; spiel_11 Knick 880/325): foto_07 weich geschwungene Fläche, gleichmäßig breites grünes Band entlang der weißen Linie, gelbes Feld. | offen |
| MK5 | A | Offene Stirnseite und Unterbau der Stadiontribüne (spiel_04 x 0-300 y 130-365; spiel_06 x 703-865 y 160-290): nackte Blechwand, schräg angeschnittener Beton, schwarzer Kasten, Pfosten im Leeren. foto_06: helles Stahlfachwerk, Treppen, Geländer. | offen |
| MK6 | A | Lackflächen im Stadion bruchstückhaft (spiel_05 x 0-860 y 305-368 und x 272-392 y 316-344; Keil 560-860/310-365; spiel_01 x 358-520 y 318-346 spitzes graues Vieleck). foto_04/05: durchgehend bemalt, große Schriften, Stern, Schmetterlinge. | offen |
| MK7 | B | Falsche Bäume (spiel_12 x 890-1280; spiel_07 x 180-215; spiel_04 x 285-440): Birken, Fichten, dichte Kronen bis zum Boden, hellgrüne Buschkissen. foto_12/11: hohe, lichte, graugrüne Kasuarinen mit dunklem Stamm, eine Palme. | offen |
| MK8 | B | Durchblick am Stadiondurchbruch (spiel_06 x 560-718 y 190-295; spiel_14 x 525-605 y 238-292; spiel_05 x 715-792): nur Bäume und Flachbauten. foto_06/14: groß die graue gefaltete Kuppelhalle (Palacio), davor Stahltreppen. | offen |
| MK9 | B | Boxengebäude (spiel_02 x 0-690 y 155-345; spiel_03 x 675-1280 y 130-345): Bürofassade mit Glas und dünner Gästereihe. foto_03: zwei tiefe, offene, verschattete Zuschauerdecks, dicht besetzt, weit auskragende Dachplatte. | offen |
| MK10 | B | Randsteine ohne Farbflächen dahinter (spiel_08 x 40-465 y 305-520; spiel_09; spiel_11): foto_08 breiter grüner Streifen mit orangem Feld, foto_03/11 grünes Band. | offen |
| MK11 | B | Gelbes Band quert als freies Brett den Durchbruch (spiel_06 x 340-822 y 120-162; spiel_05; spiel_14); foto_14: dunkles LED-Band je Seite, am Durchbruch unterbrochen. Publikum gleichmäßiges Rauschen, keine Trennung Ober-/Unterrang. | offen |
| MK12 | C | Schirme (spiel_04 x 470-765 y 257-340) zu dicht; foto_04: weit verteilt, Picknicktische, sitzende Gruppen, freier Kunstrasen. | offen |
