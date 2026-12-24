# Montréal: Punktliste und Funde (Stand 24.12.2026)

Ablauf wie Spielberg, Schritte 1 bis 4. Der Kritiker ist hier noch NICHT gelaufen. „Geprüft“ heißt: Bild aus einer Spielkamera vergrößert angesehen, neben Foto oder Luftbild, soweit vorhanden.

Fotos und Luftbild nur zum Vergleich benutzt, nicht im Repository. Lage der Strecke, Absperrungen, Gebäude und Gewässer aus OpenStreetMap.

## Wichtigste Änderung: Streckenverlauf
Die alte Linie lag bis 40 m neben der echten Fahrbahn, die Boxen standen auf der falschen Seite. Beides ist neu nach OpenStreetMap: Länge 4.329,9 m (vorher 4.352 m, echt 4.361 m), Boxen links. Alte Bestzeiten und Geister sind damit nicht mehr vergleichbar; gefahren wurde die neue Linie noch nicht.

## Sichtmessung (`sicht.js`, größter Sehwinkel beim Fahren)
Zelt 76° (Dach, ab 49 m), Boxen 59° (ab 24 m), Tribünen nah, Pavillon Kanada 40° hoch (ab 82 m), Pavillon Tunesien 32° (ab 39 m), Casino 28° (ab 151 m), Turm m 3042 23° (ab 38 m), Jacques-Cartier-Brücke 18° (ab 1,2 km), Biosphère 13° (ab 336 m), Habitat 67 6° (ab 1,2 km), Hafen 5° (ab 1,4 km), Hochhäuser der Innenstadt als Reihe über dem Wasser. Biosphère, Habitat 67 und Hafen blieben deshalb unverändert.

## Punktliste
- [x] Boden: Wiese, Asphaltausläufe und fünf Notausgänge nach Luftbild (`MTL_RAND`, `MTL_FREI`), Draufsicht daneben gelegt; ein Belag je Auslauf
- [x] Randsteine rot-weiß nach Luftbild
- [x] Absperrungen: Mauer und Zaun an der Lage aus der Karte, 0 Stufen; rot-weiße Kunststoffblöcke vor den Notausgängen
- [x] Mauer der Champions mit Schrift „BIENVENUE AU QUÉBEC“; der Text ist belegt, Farbe und heutiger Zustand nicht
- [x] Boxengebäude von 2019: Holzdach auf schrägen Stützen, Glasbrüstung, Teamschilder je Team zusammen
- [x] Zelt am Ende der Boxen mit Glasfront
- [x] 26 Tribünen nach Luftbild, Haupttribüne mit Dach, Gerüste offen; keine Büsche und kein Baum mehr darin
- [x] Fünf Fußgängerbrücken (m 485, 2232, 2418, 3015, 3705)
- [x] Zuschauer: Einzelpersonen, 19.622 (vorher 9.714)
- [x] Bäume: Bestand als 6-m-Raster aus dem Luftbild; 24 Fahrerblicke rundum angesehen
- [x] Wasser, Ruderbecken, Inselufer und Häuser an echter Lage; Schuppen unter 45 m² und der offene Parkpavillon an der Haupttribüne entfernt
- [x] Bremsspuren: sechs Anbremsstellen angesehen, nur auf der Ideallinie
- [x] Gegenrichtung: vier Blicke, nichts schwarz
- [~] Klipp-Prüfung: `klippd` und `klippf` je 46 Meldungen (vorher 51), alle „Flimmern“ an der Boxenfront. 44 davon liegen am Fuß der Garagenpfeiler, vermutlich verdeckte Stoßflächen zwischen den Einheiten; im Standbild aus der Nähe nichts zu sehen, in Bewegung nicht geprüft. Alle echten Durchdringungen (fünf Büsche, ein Baum, ein Brückenbanner) behoben
- [x] Rasennaht bei m 1300 behoben; danach 4.332 Punkte zwischen Fahrbahn und Mauer abgetastet, nirgends liegt die Grundebene frei
- [x] Ladefehler keine, `__wzWeg` leer, `FEHLER_SEITE []`
- [x] Zeichenaufrufe an fünf Blicken 280 bis 652 (vorher 236 bis 460), Dreiecke 0,68 bis 1,33 Mio. (vorher 0,50 bis 1,50 Mio.); Spielberg an fünf Blicken 342 bis 664 Aufrufe und 1,0 bis 2,2 Mio. Dreiecke
- [x] `tex.js`: einfarbig sind nur noch Glas (Casino, Habitat), Wasser und Netze mit Eckfarben; gezeichnet sind Schriften und Planen

- [x] Selbstprüfung Hauptsitzung 24.12.: Blaustich aus der Farbabstimmung genommen (Asphalt vorher 46/58/72, jetzt 55/58/64), Grasschlitz am Randstein m 400 bis 420 geschlossen, 46 Kunststoffblöcke standen auf der falschen Mauerseite in der Wiese, Blockenden haben jetzt Stirnflächen

## Regeln und Selbstprüfliste
Die acht Punkte der Selbstprüfliste sind durchgegangen: 1 bis 7 am Bild geprüft, 8 mit den Meldungen oben. Aus `REGELN.md` offen: Nr. 3 (Flimmern in Bewegung), Nr. 5 (Pavillons ohne Foto), Nr. 12 (Licht ohne Vergleichsfoto), Nr. 17 (Leistung am Handy).

## Offen
- [ ] Zeichenaufrufe auf den Geraden um rund die Hälfte gestiegen (m 3100: 652 statt 424); am Handy messen
- [ ] Neue Streckenlinie einmal fahren (Ideallinie, Gegner, Boxenein- und -ausfahrt)
- [ ] Alte Funde: Habitat 67 zu geschlossen, Hafenfront dünn bebaut, Vorbau des Casinos zu flach, Kugelgitter der Biosphère zu grob; nicht bearbeitet
- [ ] Pavillons Kanada und Tunesien: Umrisse nach Karte, kein Abgleich mit einem Foto
- [ ] Licht nicht mit einem Foto derselben Tageszeit verglichen
- [ ] Belag im Fahrerlager in der Draufsicht grün statt grau; aus Fahrersicht nicht aufgefallen
- [ ] Kritiker

## Fotoabgleich mit Bildern des Veranstalters (gpcanada.ca, 24.12.2026)
Quelle: Tribünenseiten von gpcanada.ca (Grandstand 1, 11, 12, 24, 31, 34, 46, 47) und Mercedes-Galerien 2025/2026.
- [x] (24.12. gebaut, am Bild neben dem Foto geprüft) M1 Kurve 2: Wiesenkeil hinter dem inneren Randstein schwarz bemalt, gelbe Schrift
- [x] (24.12. gebaut, am Bild neben dem Foto geprüft) M2 Haarnadel: Auslauf außen blau, zur Mauer hin grün, große weiße Schrift (statt grauem Asphalt mit kleiner Schrift)
- [x] (24.12. gebaut, am Bild neben dem Foto geprüft) M3 Haarnadel innen: abgesperrte Fläche mit Banden, Großbildschirm auf dunkelrotem Pfosten mit Lautsprechern
- [x] (24.12. gebaut, am Bild neben dem Foto geprüft) M4 Kurve 8/9: Wiesendreieck mit grünem Lackfeld
- [x] (24.12. gebaut, am Bild neben dem Foto geprüft) M5 Tribünen: helle Treppengänge zwischen den Blöcken, blaue Verkleidung unten, volle Ränge
- [x] (24.12. gebaut, am Bild neben dem Foto geprüft) M6 Hochhäuser der Innenstadt und Biosphère über den Bäumen aus der Haarnadel sichtbar
- [x] (24.12. gebaut, am Bild neben dem Foto geprüft) M7 Mauern in Kurve 1/2, 8/9 und Haarnadel durchgehend mit Banden (Fotos zeigen dort kein nacktes Beton)

## Selbstprüfung 24.12.
- [x] `klippf` 65 auf 6 Meldungen gesenkt: Pfeiler und Sockel der Boxenfront sowie Bildfläche und Gehäuse des Großbildschirms lagen deckungsgleich
- [x] die übrigen 6 (m 126 zweimal, 188 zweimal, 4036, 4328) aus Fahrersicht und Nähe angesehen: Tribünenrückseite, Baum hinter der Tribüne, Kante des Boxendachs, nichts davon beim Fahren zu sehen
- [ ] `tex` (24.12.): noch per Code gezeichnet oder einfarbig: Z8751 (9.200 m²), Z4210 (5.800), Z8873 (3.100), kleinere Schilder, einfarbig ffffff 8.700 und 1c252b 7.700

## Vorprüfung vor dem Kritiker, 24.12. abends
- [x] Belag nach Fotos heller (Fahrbahn, Randasphalt und Ausläufe gemeinsam), kein dunkler Streifen mehr neben der weißen Linie
- [x] Baumreihen wirkten wie einzelne Kugeln: 4.947 Sträucher als Unterholz, nur wo das Luftbild Gehölz zeigt und höchstens 110 m neben der Strecke; danach 247 Aufrufe und 537.000 Dreiecke im Schnitt (Cockpit 251 und 654.000)
- Kamerastandorte der Mappe: `tools/pruefen/mappen/mtl.js`

- [x] Sträucher aus Tribünen und Bauten ausgesperrt; `klippf` 5 Meldungen, aus Fahrersicht angesehen, nichts sichtbar
- [x] Schwarzes Lackfeld Kurve 2 als Sichel am Randstein um die ganze Spitze (vorher loses Dreieck in der Mitte), neben Foto geprüft
- [x] Unterseite der Straßenbrücke m 1900 war tiefschwarz: Baustein `unterLicht(m, s)`, am Bild geprüft

## Kritiker Runde 1 (24.12.2026): durchgefallen, 4 A, 6 B, 2 C
Bildnamen aus `tools/pruefen/mappen/mtl.js`, Bildpunkte bei 1280 × 520.
- [x] MT1 (A) Schwarze glatte Löcher in Baumkronen: 09 (1040, 95), 17 (1190, 195), 10 (145, 180); in 10 steckt ein Gerüst scheinbar in der Krone → Ursache: Der Kronenkern trug eine kleine, über Meter gezogene Kachel. Er zeigt jetzt dieselben Blätter bzw. Nadelzweige wie die Krone (`treeMat`, alle Strecken außer Spielberg). Kameratürme bekommen Abstand zu Bäumen und Sträuchern (24.12.)
- [x] MT2 (A) Gebäude nach dem Boxentrakt: geschlossener Block statt langem weißem Zelt mit Satteldach, schlanken Stützen und offener Seite: 03 (0–380, 190–290), 04 (0–510, 185–270) → Paddock-Zelt neu: weißes Dach mit First längs, schlanke Stützen, offenes Deck mit Gästen, dunkles Untergeschoss (24.12.)
- [x] MT3 (A) Wasser wie gestreiftes Wellblech: 15 (1100–1215, 258–292), (945–985, 275–287) → Ursache: regelmäßige Sinuswellen. `wellenNeu` mit Rauschen und Böenfeldern (alle Strecken mit Wasser außer Spielberg) (24.12.)
- [x] MT4 (A) Hellgrauer Kasten mit schwarzem Halbkreis neben der Brücke: 12 (385–560, 187–275) → Es ist der frühere Pavillon Tunesien der Expo 67; der Bogen war erfunden. Jetzt fensterloser weißer Quader mit Kachelsockel und Holzportal. Lage des Portals an der Streckenseite ist nicht belegt, ein heutiges Foto fehlt (24.12.)
- [x] MT5 (B) Tribüne letzte Schikane: dunkler Keil hängt über die letzte Stütze: 18 (680–1015, 105–270) → Ursache: Das alte Gerüst folgte nicht den Sitzreihen. Neues Gerüst aus den Reihen mit Stützen, Riegeln, Kreuzen (24.12.)
- [x] MT6 (B) Tribüne hinter der Brücke wirkt leer: 12 (685–770, 212–270) → Ursache: Man sah durch die Reihen in den Himmel. Dunkle Untersicht unter den Reihen (24.12.)
- [x] MT7 (B) Bildschirminhalt wirkt gezeichnet: 16 (985–1280, 40–170) → Bildschirm zeigt eine Aufnahme aus dem Spiel ohne lesbare echte Marken (`wz_mtl_tv.jpg`) (24.12.)
- [x] MT8 (B) Kurve 2 außen nur glatte Wiese, im Foto Zuschauer und Posten auf getretenem Boden: 07 (0–850, 260–520) → Zuschauer am Zaun, getretener Boden nur in ihrem Streifen, Hochsitz für Posten (24.12.)
- [x] MT9 (B) Harte Ecken am Auslauf und Knick in der Mauer: 07 (1030, 398) bis (1200, 500), (1200, 298), (598, 430) → Freie Mauern in Kurve 1/2 als glatte Kurve, Wiese beginnt als spitzer Keil (24.12.)
- [x] MT10 (B) Publikum dünn und eintönig: 11 (975–1240, 365–520), 15 (0–1280, 350–520, viele gleiche Strohhüte) → Ursache: feste Hutfarben und wenige auffällige Figuren. Hüte je Figur gefärbt, breite Hüte selten, Hemden kräftiger, Reihen 1,12 m statt 1,55 m tief (24.12.)
- [x] MT11 (C) Randsteinende Haarnadel hart: 14 (270–335, 290–300) → Randsteine laufen auf 10 m spitz und flach aus (alle Enden der Strecke) (24.12.)
- [x] MT12 (C) Einzelner Kugelbaum zwischen zwei Tribünen: 04 (950, 222), 03 (495, 250) → Luftbild zeigt dort mehrere Bäume; Gruppe an den gemessenen Plätzen ergänzt (24.12.)

### Selbstprüfung nach der Behebung (24.12.)
- [x] `klippf` 6 und `klippd` 3 Meldungen, alle aus Fahrersicht angesehen, nichts sichtbar; `splitter` 0
- [x] `ecken` 16 Knicke, die auffälligen angesehen, glatt; `FEHLER_SEITE []`, `page_errors []`, `__wzWeg` und `__standWeg` leer
- [x] Leistung vorher/nachher: 249/250 Aufrufe und 537.000/552.000 Dreiecke, Cockpit 253/254 und 655.000/670.000 (gemessen vor dem Entfernen von vier Bäumen an den Kameratürmen)
- [x] Spielberg unverändert (245 Netze, gleiche Eckpunktsumme); Shanghai und Suzuka je acht Blicke, sauber
- [ ] `tex`: weiter offen Z9174 (9.200 m²), Z4333 (5.800), Z9311 (3.100), einfarbig ffffff und 1c252b
- [ ] Pavillon Tunesien: heutiges Foto fehlt, Lage des Portals nicht belegt
