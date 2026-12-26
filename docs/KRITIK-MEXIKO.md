# Mexiko: Punktliste und Funde (Stand 26.12.2026)

Grundlage: Luftbild Esri World Imagery (Wayback 02.12.2022 und 24.02.2025), OpenStreetMap, gefahrene Linie und Höhen aus den Positionsdaten von OpenF1. Fotos: Zuschauersicht je Tribüne (gpdestinations.com, oversteer48.com, thef1spectator.com), Rennwochenenden (autosport.com, Mercedes, Aston Martin). Kamerastandorte der Mappe: `tools/pruefen/mappen/mex.js`. Kritiker Runde 1 am 26.12.2026, Funde unten.

## Gebaut und am vergrößerten Bild geprüft
- [x] MX1 Streckenlinie, Fahrbahnbreiten und Höhen neu, Startplätze
- [x] MX2 Banden je Seite nach Luftbild, freie Züge an den Ausläufen, nur fiktive Marken; Ein- und Ausfahrt der Boxengasse geschlossen
- [x] MX3 Asphaltausläufe, Rasen und Randsteine nach Luftbild, Lackflächen (Kurve 1 bis 3, Esses, Stadion)
- [x] MX4 Stadion (Foro Sol) mit umlaufendem Kragdach, Rängen, Gästen, Durchfahrt und Bemalung; Podium
- [x] MX5 Boxengebäude mit zwei Balkonen, Gästen, elf Teamfeldern, Kommandoständen, Belag bis unter die Tore
- [x] MX6 Haupttribüne mit Segeldächern, übrige Tribünen an ihrem Standort, Zeltsuiten mit Gästen vor der Zielkurve
- [x] MX7 Palacio de los Deportes, ovale Halle mit türkisem Dach, offene Tribüne Grada 5A innen an Kurve 4 bis 6 (vorher als Hallen gedeutet)
- [x] MX8 Fußgängerbrücken als Stahlfachwerk, Straßenbrücke, zwei Brücken am Stadionausgang, Startbogen
- [x] MX9 Park aus dem Luftbildraster bepflanzt, niedrige Parkbauten statt erfundener Wohnblöcke, keine Wege hinter den Banden

## Alte Funde
- [x] VELOCE-Tafel m 2211 · [x] Lücken im Publikum und braune Dachunterseite im Stadion m 3700 · [x] grobe Tribünenrückseiten m 3764 (alle durch Neubau ersetzt)

## Sichtbarkeit beim Fahren (`sicht.js`, größter Sehwinkel)
Boxengebäude 62 Grad, Haupttribüne 58, Tribüne m 2000 38, Tribüne Kurve 5 37, türkise Kuppel 34, Stadion Südrang 31, Nordrang 30, Palacio-Kuppel 27, Fußgängerbrücke 18, Hallen östlich m 1100 17, rotes Haus im Fahrerlager 2 (schlicht gebaut), Teamhäuser nicht zu sehen (entfallen).

## Prüfläufe (Endstand nach den Kritikerfunden, Commit 9f8d6ff4)
| Prüfung | Ergebnis |
|---|---|
| Rundgang alle 40 m, beide Richtungen (216 Blicke) | vollständig auf Übersichtsblättern angesehen, fünf auffällige Stellen aus der Nähe, kein offener Fund |
| `boxen_flutung`, `innen_bande` | Boxengasse von der Fahrbahn aus nicht erreichbar; auf der befahrbaren Seite keine neuen Stellen |
| `bandenstufe` | alle Übergänge 0,00 m |
| `gras_im_auslauf` | 7.155 Punkte, 0 Treffer |
| Lochsuche | 23.724 Strahlen, 0 leer |
| `splitter`, `dreiecke` | 0 Meldungen, 0 Keile (314 Pfalzkanten von Blechen) |
| `ecken` | 88 Meldungen (vorher 103), nicht alle einzeln angesehen |
| `weiss` | Fahrbahn Rot gegen Grün −1,5, Blau gegen Grün +3,0 |
| Boden gegen Sollhöhe | über 0,2 m Abweichung an 1.024 von 15.053 Punkten (vorher 8.143), tiefste Stelle −0,47 m |
| `klippf`, alle Netze sichtbar | 54 Meldungen, 1.184 Objekte, 5.827 Punkte |
| `klippd`, alle Netze sichtbar | 42 Meldungen, 1.184 Objekte, 18.662 Punkte |
| Meldungen der Klipp-Prüfung | gehäufte Stellen (m 1910, 2206, 3305 bis 3345, 3815 bis 3870, 3972 bis 4015) angesehen: kein Flimmern im Bild; „steckt in“ sind verdeckte Büsche. Frühere Läufe erfassten nur 120 Objekte, die Zahlen sind nicht vergleichbar |
| Ladefehler | `FEHLER_SEITE []`, keine ausgelassenen Bauten |
| Andere Strecken | Spielberg unverändert, 245 Netze, 11.324.171 Punkte wie die Referenz; übrige Strecken nicht geladen |
| Leistung mit 22 Autos, nach Neustart | 311 Zeichenaufrufe (vorher 328), 770.000 Dreiecke im Mittel (vorher 798.000), höchstens 1.530.000 |
| Leistung ohne Autos | 257 Zeichenaufrufe (vorher 253), 543.000 Dreiecke (vorher 534.000), höchstens 870.000 |

## Offen
- [ ] Probefahrt des Nutzers (neue Linie, Höhen, Banden); die behobenen Funde hat der Kritiker nicht erneut geprüft
- [ ] Bildrate am Handy nicht geprüft
- [~] Baseball-Stadion Alfredo Harp Helú wieder eingebaut (Nutzer 26.12.: „ja“): helles Membrandach aus neun Feldern je Flügel mit Fachwerk und V-Stützen, Sockelblöcke, Nebenbau mit Zeltdach, Außenfeldränge, Anzeigetafel; Lage am Luftbild, lichte Baumreihe davor. Kritiker steht aus
- [ ] Die echte Ziellinie liegt rund 230 m von der Startlinie entfernt, im Spiel sind beide gleich
- [ ] Bemalung im Stadion wechselt je Jahr; Sponsorenflächen durch erfundene Marken ersetzt
- [ ] helle Tribüne westlich der Boxen nicht gebaut
- [ ] Berge sind vom Auto aus hinter den Bäumen kaum zu sehen
- [ ] Buschkissen entlang der Bande (Startgerade) nur entschärft, nicht ersetzt
- [ ] Bodenraster neben der weißen Linie stellenweise 13 bis 15 cm unter dem Asphalt (52 Messpunkte), im Bild unauffällig
- [ ] Fotos 07 und 11 der Mappe sind von 2015/16 und zeigen den heutigen Zustand an Kurve 4 bis 6 nicht

## Kritiker Runde 1 (26.12.2026): durchgefallen, 6 A, 5 B, 1 C
| Nr. | Stufe | Fund (Pixel im Spielbild 1280 x 520) | Stand |
|---|---|---|---|
| MK1 | A | Haupttribüne, Dach (spiel_02 x 800-1280 y 0-240; spiel_03 x 0-445 y 0-220): dünne glatte helle Platten, wenige Rohre, die an der Dachkante frei enden. foto_02: geschlossenes, leicht gewölbtes Dach, dunkle Stahlträger dicht und gleichmäßig, Längsträger, Strahler. | behoben: geschlossene, gewölbte Dachhaut, dunkle Träger alle 5 m, Längsfachwerk, Strahler |
| MK2 | A | Wiese zwischen Haupttribüne und Strecke (spiel_02 x 400-785; spiel_03 x 335-800): leerer Rasenstreifen breiter als die halbe Fahrbahn. In foto_02/03 reichen die Ränge fast bis Zaun und Mauer. | behoben: zum Rennen aufgebauter unterer Rang mit Umgang; ein schmaler Rasenstreifen bleibt, er ist auch im Luftbild da |
| MK3 | A | Dunkle Hallen innen Kurve 4 bis 6 (spiel_07 x 745-1280 y 235-345; spiel_08 x 0-510; spiel_11 x 0-635; spiel_09 x 888-1055 y 222-278): lange graublaue Kästen mit Fensterband direkt hinter der Bande, in spiel_09 ohne Weg im Rasen. foto_07/11 (2015/16): offene Betriebsfläche, Bildschirme, Masten, Bäume. Am Luftbild 2025 klären: Stehen die Hallen dort, dann nach neuerem Foto gestalten; stehen sie nicht, weg. | geklärt und umgebaut: Laut Sitzplan und Luftbildern 2022 bis 2025 sind die „Hallen“ die offene Tribüne Grada 5A; so gebaut |
| MK4 | A | Auslauf Kurve 4 bis 6 als eckige Vielecke (spiel_07 x 735-1105 y 320-520, Ecken 775/395 und 890/320; spiel_11 Knick 880/325): foto_07 weich geschwungene Fläche, gleichmäßig breites grünes Band entlang der weißen Linie, gelbes Feld. | behoben: grünes Band gleichmäßig breit aus Streckenpunkten, Ausläufe geschwungen, bemaltes Feld nach Kurve 3 |
| MK5 | A | Offene Stirnseite und Unterbau der Stadiontribüne (spiel_04 x 0-300 y 130-365; spiel_06 x 703-865 y 160-290): nackte Blechwand, schräg angeschnittener Beton, schwarzer Kasten, Pfosten im Leeren. foto_06: helles Stahlfachwerk, Treppen, Geländer. | behoben: Stahlfachwerk, Treppenläufe und Geländer an den Stirnseiten |
| MK6 | A | Lackflächen im Stadion bruchstückhaft (spiel_05 x 0-860 y 305-368 und x 272-392 y 316-344; Keil 560-860/310-365; spiel_01 x 358-520 y 318-346 spitzes graues Vieleck). foto_04/05: durchgehend bemalt, große Schriften, Stern, Schmetterlinge. | behoben: durchgehend bemalte Felder mit Schrift, Stern und Schmetterlingen, Marken erfunden |
| MK7 | B | Falsche Bäume (spiel_12 x 890-1280; spiel_07 x 180-215; spiel_04 x 285-440): Birken, Fichten, dichte Kronen bis zum Boden, hellgrüne Buschkissen. foto_12/11: hohe, lichte, graugrüne Kasuarinen mit dunklem Stamm, eine Palme. | behoben: eigene Baumtafel mit hohen, lichten, graugrünen Bäumen (`wz_wald_mex.jpg`); Buschkissen an der Bande nur entschärft |
| MK8 | B | Durchblick am Stadiondurchbruch (spiel_06 x 560-718 y 190-295; spiel_14 x 525-605 y 238-292; spiel_05 x 715-792): nur Bäume und Flachbauten. foto_06/14: groß die graue gefaltete Kuppelhalle (Palacio), davor Stahltreppen. | behoben: Kuppel im Durchbruch frei sichtbar, Bäume im Sichtkeil entfernt |
| MK9 | B | Boxengebäude (spiel_02 x 0-690 y 155-345; spiel_03 x 675-1280 y 130-345): Bürofassade mit Glas und dünner Gästereihe. foto_03: zwei tiefe, offene, verschattete Zuschauerdecks, dicht besetzt, weit auskragende Dachplatte. | behoben: zwei tiefe, verschattete, besetzte Zuschauerdecks mit auskragender Dachplatte |
| MK10 | B | Randsteine ohne Farbflächen dahinter (spiel_08 x 40-465 y 305-520; spiel_09; spiel_11): foto_08 breiter grüner Streifen mit orangem Feld, foto_03/11 grünes Band. | behoben: grüne Bänder und orange Felder hinter den Randsteinen |
| MK11 | B | Gelbes Band quert als freies Brett den Durchbruch (spiel_06 x 340-822 y 120-162; spiel_05; spiel_14); foto_14: dunkles LED-Band je Seite, am Durchbruch unterbrochen. Publikum gleichmäßiges Rauschen, keine Trennung Ober-/Unterrang. | behoben: dunkles LED-Band je Seite, am Durchbruch unterbrochen; Umgang zwischen den Rängen, Blöcke verschieden voll |
| MK12 | C | Schirme (spiel_04 x 470-765 y 257-340) zu dicht; foto_04: weit verteilt, Picknicktische, sitzende Gruppen, freier Kunstrasen. | behoben: Picknicktische weit verteilt auf freiem Kunstrasen, jeder zweite mit Schirm |

## Baseball-Stadion, Kritiker Runde 1 (26.12.2026): durchgefallen, 2 A, 4 B, 2 C
- [x] (26.12., am Bild geprüft) BS1 A Dachfachwerk: lose Zickzacklinien, weiß aufblitzende Stücke, kein Obergurt erkennbar
- [x] (26.12., am Bild geprüft) BS2 A Sockel: glatte graubraune Wand statt Lamellen mit offenen Fugen, Pfosten und Schatten
- [x] (26.12., am Bild geprüft) BS3 B Freie Trägerenden an der Dachspitze, Randträger fehlt
- [x] (26.12., am Bild geprüft) BS4 B Dachunterseite weich gewellt statt straff mit geraden Nähten
- [ ] BS5 B Pflasterfläche: bleibt, aus dem Auto nur als schmaler Streifen hinter der Bande zu sehen
- [ ] BS6 B Kronen über dem Riegel gehören zu Bäumen dahinter, bleibt
- [x] (26.12., am Bild geprüft) BS7 C Strahlergruppen an der Dachkante
- [x] (26.12., am Bild geprüft) BS8 C schwarzer Riegel hinter den Zelten ohne Struktur
