# Suzuka: Punktliste und Funde (Stand 24.12.2026)

Ablauf wie Spielberg, Schritte 1 bis 4. Der Kritiker ist hier noch NICHT gelaufen. „Geprüft“ heißt: Bild aus einer Spielkamera vergrößert angesehen, neben Foto oder Luftbild, soweit vorhanden.

Fotos und Luftbild nur zum Vergleich benutzt, nicht im Repository. Luftbild und Höhen: Geospatial Information Authority of Japan; Lage der Gebäude: OpenStreetMap.

## Streckenlinie
Gegen Luftbild und Karte gelegt: Der Verlauf stimmt und blieb unverändert (5.802,7 m). Neu ist das Höhenprofil der Fahrbahn nach dem amtlichen Höhenmodell (GSI DEM5A): Höhenunterschied 40.3 m (vorher 46.3 m). Alte Bestzeiten und Geister sind dadurch nur noch bedingt vergleichbar.

## Sichtmessung (`sicht.js`, größter Sehwinkel beim Fahren)
Boxen 27° (ab 58 m), Haupttribüne 26° (ab 62 m), Riesenrad 23° (ab 105 m), Center House 21° (ab 105 m), Nordende der Boxen 17° (ab 52 m), Haus über Tribüne Q2 8° (ab 109 m), Südende der Boxen 6° (ab 162 m), Hotel und Südtor je 2° (ab 974 und 442 m). Ein weiteres Hotel und die Schule sind nie zu sehen.

## Punktliste
- [x] Boden: Wiese, Asphalt, Kies und grüner Lack aus dem abgerollten Luftbild (`SUZ_RAND`), freie Flächen als Vielecke (`SUZ_FLAECHE`), Draufsicht daneben gelegt
- [x] Casio-Dreieck mit Motorradschikane: Asphalt, grüne Insel und Kies sauber; gefaltete Wiese über dem Belag entfernt
- [x] Randsteine nach Luftbild
- [x] Absperrungen an gemessener Lage; Mauerband rot-weiß-grün in Kurve 2 (m 965 bis 1185); Zaunpfosten dunkelgrün
- [x] Boxengebäude: Rückseite, Röhren und verglaste Rundschale am Nordende nach Foto; erfundene Zusatzboxen und Portale entfernt
- [x] Fahrerlager: Belag aus der Bodenkarte, doppelte Platte entfernt
- [x] Tribünen: Hangtribünen sitzen im echten Hang, Sitze anthrazit, keine Blöcke mehr am Riesenrad
- [x] Kreuzung: Brücke und Flügelmauern ohne Lücke
- [x] Zuschauer: Einzelpersonen, 54.773 (vorher 32.456)
- [x] Bäume: Bestand als Raster aus dem Luftbild (`SUZ_WALD`), Laubwald statt Nadelbäumen, Gehölzsaum am Teich
- [x] Werbetafeln zwischen zwei Streckenteilen entfernt (zeigten eine leere Rückseite)
- [x] Bremsspuren nur auf der Ideallinie (16 Fahrerblicke)
- [x] Gegenrichtung: fünf Blicke, nichts schwarz
- [~] Klipp-Prüfung: `klippd` 14, `klippf` 12 Meldungen (nach der Übernahme von `grafik-modelle`). Fünf „Sockel zu hoch“ (1,6 bis 2,1 m) sind die Frontmauer der Haupttribüne; zwei „steckt in“ bei m 1680 betreffen einen Kirschbaum auf freier Wiese (Falschmeldung); fünf „Flimmern“ an Boxendächern und Rundschale: im Standbild nichts zu sehen, in Bewegung nicht geprüft
- [x] Ladefehler keine, `FEHLER_SEITE []`. `__wzWeg` enthält 16 Einträge: Häuser aus der Karte, die beim Bau bewusst wegfallen
- [x] Zeichenaufrufe an sieben Blicken 140 bis 516 (vorher 128 bis 434), Dreiecke 0,34 bis 1,18 Mio. (vorher 0,33 bis 1,14 Mio.)
- [x] `tex.js`: einfarbig nur Wasser, Glas, dunkle Kleinteile und Netze mit Eckfarben; gezeichnet nur Linien, Randsteine, Schriften, Banner, Mauerband und das ferne Hügelband

- [x] Abgleich mit den Sitzplatzfotos des Betreibers (24.12.): Oberrang B2 mit Werbetafeln auf der Oberkante und am Vorderband, weiße Reifenstapel, 16 Kartenhäuschen dicht an der Strecke als weiße Streckenposten mit blauem Dach; am Bild geprüft
- [x] Kantenprüfung: 24 Fahrerblicke glatt

## Regeln und Selbstprüfliste
Die acht Punkte der Selbstprüfliste sind durchgegangen: 1 bis 7 am Bild geprüft, 8 mit den Meldungen oben. Aus `REGELN.md` offen: Nr. 1 (gezeichnetes Mauerband und Hügelband mit `AUSNAHMEN-TEXTUREN.md` abgleichen), Nr. 3 (Flimmern in Bewegung), Nr. 5 (Bauten ohne Foto), Nr. 9 (Kosten des Hintergrundbewuchses nicht einzeln gemessen), Nr. 12 (Licht ohne Vergleichsfoto), Nr. 17 (Leistung am Handy).

## Offen
- [ ] Zeichenaufrufe an vier Blicken um 15 bis 23 % gestiegen; am Handy messen
- [ ] Hotels, Parkhaus und Nebengebäude: Umrisse nach Karte, kein Abgleich mit einem Foto
- [ ] Rückwände der Tribünen ohne Zugänge
- [ ] Licht nicht mit einem Foto derselben Tageszeit verglichen
- [ ] Strecke nach dem Umbau nicht probegefahren
- [ ] Kritiker

## Nachtrag 24.12. (Hauptsitzung), bereit für den Kritiker
- [x] Löcher zwischen zwei Hängen geschlossen (`hangSpalten`), über 30 Stellen
- [x] Unterer Rang unter Tribüne B2 läuft jetzt durch (m 636 bis 722, Foto B1/B2)
- [x] Kiesflecken auf dem Randsteinanfang entfernt, ferner Wald heller und mit wechselnder Höhe
- [x] `klippf` 8, `klippd` 10 Meldungen, alle angesehen: Frontmauer der Haupttribüne, Kirschbaum m 1680, Uferbewuchs am Teich m 984. Boxendächer werden nicht mehr gemeldet
- [ ] offen: Kritiker, Probefahrt, Bänke im Oberrang türkis, gleichförmige Baumkronen, Hallen bei m 1880 und 2300

## Kritiker Runde 1 (24.12.2026): durchgefallen, 3 A-Funde
- [x] R1-1 **A** Tribüne C (Blick vom Rang): Wiese sticht zwischen den Sitzreihen durch die Stufen → 24.12.: Wiese unter die Stufen gezogen, Bänke dünner und blasser, am Bild geprüft
- [x] R1-2 **A** Schikane: spitzer grüner Keil zwischen zwei Tribünenblöcken, flaches Grasstück vor grauer Front → 24.12.: gerade Blöcke mit Umgang; ein kleines Wiesen-V zwischen den rechten Blöcken bleibt als Rest, am Bild geprüft
- [x] R1-3 **A** Innenseite der Zielkurve: große leere Wiese, auf dem Foto Fahrerlager mit weißen Zelten, Hallen, Masten → 24.12.: Boxeneinfahrt, weiße Mauern, Zelthallen, Zaun, Masten, Nadelbäume, am Bild geprüft
- [x] R1-4 B Stirnseite des Boxengebäudes: fensterloser Kasten, im Foto gerundete Nase mit Fensterbändern und Terrassen → 24.12.: Obergeschoss mit Fensterband und Terrassengeländer, am Bild geprüft
- [x] R1-5 B Haarnadel: graues Haus steckt schräg im Hang, zwei übereinander sitzende Buschkugeln davor → 24.12.: drei Hallen mit Satteldach nach Luftbild, gestapelte Büsche weg, am Bild geprüft
- [x] R1-6 B Zielkurve: grauer Betonkasten auf der Oberkante der Tribüne R vor dem Riesenrad → 24.12.: flacher heller Bau und Zelte, am Bild geprüft
- [x] R1-7 B Rasen durchgehend sattgrün; zur Kirschblüte strohgelb mit grünen Flecken → 24.12.: Strohanteil .5 und wärmere Tönung, Randstreifen angeglichen, am Bild geprüft
- [x] R1-8 B S-Kurven: Baumgruppe aus Kugelkronen auf dünnen Stämmen, Himmel darunter → 24.12.: Unterholz an den Baumgruppen (`__suzHolz`), am Bild geprüft
- [ ] R1-9 B Punktraster am nahen Auto (Startaufstellung, Überblendung an der stehenden Prüfkamera)
- [x] R1-10 B Tribüne D/E: Zuschauerweg und türkisgrüner Innenzaun fehlen vor den Rängen → 24.12.: Betonweg und türkisgrüner Zaun vor D und E (`__suzWeg`), am Bild geprüft
- [x] R1-11 C Spoon: Kiesbett endet als spitze Zunge → 24.12.: Ende schmal auslaufend; die schräge Kante ist laut Luftbild echt, am Bild geprüft
- [x] R1-12 C Zielkurve: Unterkante der Tribüne trifft in Wellen auf die Wiese → 24.12.: Graskante liegt jetzt unter der ersten Stufe, am Bild geprüft


## Abschluss 24.12.: vorerst fertig (Stand Spielberg)
- `klippf` 16, `klippd` 12 Meldungen: Boxendach und Haupttribünendach (Teile liegen verdeckt aneinander) aus Fahrersicht ohne sichtbares Flimmern; `splitter` 7 Meldungen, alle an der Unterführung der Kreuzung, Fehlalarm.
- [x] Kreuzungsbrücke: Unterseite war rein schwarz, Grassaum hing darunter, dunkler Spalt am Widerlager, Fangzaun stieß in die Platte; alles behoben und am Bild geprüft.
- [x] Kiesbett m 975 läuft spitz an wie im Luftbild; die gerade Kante bei m 2650 ist echt.
- [ ] Reste: kleiner Wiesenkeil zwischen den rechten Blöcken der Schikane, Punktraster am stehenden nahen Auto, Hallen m 1880/2300 ohne Foto, Kieskante m 2300 rechts, Zeichenaufrufe 15 bis 23 % höher als vor dem Umbau, Probefahrt.

- [x] (26.12., Selbstfund, Draufsicht und Fahrerblick geprüft) Schikane m 5267 bis 5345 links: fehlender Keil im Asphaltauslauf, Ursache `muldeNetze()`, behoben.
- [x] (26.12.) m 1755 bis 1862 rechts: Asphaltweg stieg vor der Mauer an, Böschung des Nachbarteils verdeckte die Mauer; behoben und am Bild geprüft
