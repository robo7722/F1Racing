# Nordschleife: Punktliste und Funde (Stand 25.12.2026)

Quellen: DOP20 und DGM1 der GeoBasis-DE / LVermGeoRP (dl-de/by-2-0), OpenStreetMap (ODbL).

## Etappe 1: Linie und Höhen
- [x] Linie gegen amtliches Luftbild: Die Kurve im Wehrseifen fehlte ganz (bis 48 m daneben), sonst lag die Linie bis 3 m neben der Fahrbahnmitte. Jetzt aus dem Luftbild vermessen, 20.732 m im Grundriss (vorher 20.590; offiziell 20.832).
- [x] Fahrbahnbreite je Streckenpunkt aus dem Luftbild (meist rund 8 m statt pauschal 9,4 m)
- [x] Höhen aus dem DGM1, Senken unter den fünf Straßenbrücken überspannt
- [x] Leitplankenabstände übertragen, Wehrseifen neu abgelesen; Randsteine am abgerollten Luftbild gemessen (im Baumschatten alte Angabe)
- [x] Kurvennamen nach OpenStreetMap (standen bis über 1 km falsch)
- [x] Brücke m 5719 entfernt (im Luftbild nicht vorhanden)

## Etappe 2: Boden, Ränder, Absperrungen
- [x] Karussell und kleines Karussell mit gemessenem Querschnitt (DGM1): steile Betonbahn innen, flacher Asphalt außen; Plattenfugen, ruhiger graubeiger Beton
- [x] Vier echte Kiesbetten nach Luftbild (Adenauer Forst/Aremberg, Pflanzgarten, Schwalbenschwanz), sonst kein Kies
- [x] Bodenschrift: 471 Schriftzüge in den Bereichen, wo sie im Luftbild liegen, keine echten Marken, keine Namen lebender Personen
- [x] Hang zwischen Zu- und Ausfahrt des Karussells (m 11690 bis 11905): 5-m-Sprung zwischen den Ästen, jetzt stetig von Zaun zu Zaun (`nosZwischen`)

## Etappe 3: Wald und Hintergrund
- [x] Waldband bis 143 m neben der Strecke aus Oberflächenmodell und Luftbild (`NOS_WALD`: Höhe, Buche oder Fichte, Gebüsch, Wiese), statt Zufall
- [x] A2 runde Klumpen: Fototafeln wie auf den übrigen Strecken; B8 Punktraster der Fichten damit ebenfalls weg

## Etappe 4: Bauten
- [x] Brücken m 3996 und 19704 (Betonbalken auf Pfeilern, Werbeband mit erfundener Marke), Schilderbrücke m 17978; Lage und Höhe aus dem Oberflächenmodell
- [x] Breidscheid: Graffitiwand lesbar und ohne echte Marken; Häuser an echter Lage mit Hecken und Gartengehölz
- [x] Zuschauer am Fangzaun: Adenauer Forst, Karussell, Wippermann, Brünnchen, Pflanzgarten

## Etappe 5: Prüfungen (25.12.)
- [x] Rundgang mit 389 Bildern in beide Richtungen und 96 Blicken alle 215 m; Funde behoben: versenkte und schwebende Bäume, Laub in Tafeln, Türen hinter dem Sockel, Straßen und Feldwege hinter den Banden, harte Farbkante am Grasstreifen (B9)
- [x] `klippf` und `klippd` mit eingeblendeten fernen Netzen je 0 Funde (6.041 Punkte), `splitter` 0, Lochsuche 108.542 Punkte ohne Loch, `FEHLER_SEITE []`
- [x] Längsstreifen auf der Fahrbahn m 9000: grobe Schattenkarte, jetzt kubisch gelesen (`BAKE_WEICH`, nur Nordschleife)
- [x] Weiße Innenlinie im Karussell zackte unter den Beton, läuft jetzt spitz aus (`nosLinie`)
- [x] Weißabgleich: Fahrbahn Rot/Grün −18 auf −5, Blau/Grün +17 auf +8 (16 Blicke, `weiss.py`)
- [x] Leistung ohne Autos, 24 Blicke: Aufrufe im Mittel 236 auf 243, Dreiecke 694.000 auf 612.000
- [x] Spielberg unverändert: Eckpunktsumme vor dem Umbau und danach gleich (245 Netze, 11.324.171 Eckpunkte)
Offen (kleine Reste):
- [x] (25.12.) Randsteine neu nach Luftbild gemessen: Lage, Breite 0,85 m, Felder 1,85 m, Enden laufen über 10 m aus; m 3790, 9000, 13700 am Bild geprüft
- [x] (25.12.) Postbrücke m 3996 neu nach Foto: Widerlager, Betonträger, Werbefeld, Gittergeländer; am Bild geprüft
- [x] (25.12.) Asphaltsaum neben der weißen Linie 28 statt 70 cm
- [x] (25.12., am Bild geprüft) Metzgesfeld: Zuschauerzaun und rot-weißer Reifenstapel am Ausgang; Pflanzgarten: Zaun links. Kleine Tafel am Ausgang entfällt
- [x] (25.12.) Postbrücke: bewachsene Böschungen beidseits (`nosPost`), vorher standen die Enden frei; `splitter` 0 mit neuen Randsteinen
- [ ] Glatte Wiese zwischen den Bäumen am Kesselchen (m 10700 links) und über Breidscheid
- [ ] A6: Höfe und Gärten in Breidscheid nicht ausgebaut
- [ ] A1, A3, B7: Burg und Turm sind vom Auto aus nur fern oder verdeckt zu sehen, Mauerwerk deshalb nicht aus der Nähe geprüft
- [ ] 1 % der Rasterpunkte hinter der Bande in Kurveninnenseiten liegen 1,5 bis 5,4 m tiefer (an vier Stellen angesehen, von der Bande verdeckt)
- [ ] Kritiker und Probefahrt stehen aus; Vergleichsfotos stammen von 2015, mehrere Standorte sind nur vermutet
- [x] (25.12.) `klippf` nach Randsteinen, Brücke und Zäunen: 2 Meldungen, beide aus Fahrersicht angesehen, nichts zu sehen; Mappe mit 21 Spielbildern neu aufgenommen, bereit für den Kritiker
- [x] (25.12.) Randsteine m 8821 bis 8988 rechts verlängert, erfundener Randstein m 15835 links entfernt (abgerolltes Luftbild, am Bild geprüft)

## Kritiker Runde 1 der neuen Strecke (25.12.2026): durchgefallen, 4 A, 6 B, 2 C
- [x] (behoben und am Bild geprüft 25.12.) NK1 (A) Karussell und kleines Karussell: Betonplatten mit langen Schlieren wie Marmor, bläulich; Foto: stumpf, graubeige, feinkörnig
- [x] (behoben und am Bild geprüft 25.12.) NK2 (A) Karussell innen: Asphaltstreifen, weiße Linie und Bordstein nicht durchgehend, Bordstein fehlt ganz
- [x] (behoben und am Bild geprüft 25.12.) NK3 (A) Breidscheid m 7800: kahler Buckel mit einzelnen Baumgruppen statt geschlossenem Waldhang
- [x] (behoben und am Bild geprüft 25.12.) NK4 (A) Fuchsröhre m 4180 rechts, Postbrücke m 3915 rechts, Eiskurve m 14690: Parkrasen unter den Bäumen statt dichtem Wald und Böschung
- [x] (behoben und am Bild geprüft 25.12.) NK5 (B) Kameraturm m ~3830 links steckt in einer Fichte
- [x] (behoben und am Bild geprüft 25.12.) NK6 (B) Brünnchen m 14230: Zaunende frei in der Luft, einzelner Zuschauer außerhalb des Zauns
- [x] (behoben und am Bild geprüft 25.12.) NK7 (B) Karussell: Reihen weißer Pünktchen in der Wiese
- [x] (behoben und am Bild geprüft 25.12.) NK8 (B) Breidscheid: langer orangefarbener Flachbau wie ein Platzhalter; ähnlicher Block Antoniusbuche m 19880
- [x] (behoben und am Bild geprüft 25.12.) NK9 (B) Leitplanken fabrikneu und bläulich, Randsteine ohne Fugen und Abplatzungen
- [x] (behoben und am Bild geprüft 25.12.) NK10 (B) Asphalt zu sauber, Bodenschrift zu spärlich und zu ordentlich
- [x] (behoben und am Bild geprüft 25.12.) NK11 (C) Randasphalt springt zurück, loser weißer Strich am Randsteinanfang (m 7800, m 760)
- [x] (behoben und am Bild geprüft 25.12.) NK12 (C) Außenkante des Betons in beiden Karussells mit Knicken

## Abschluss (25.12.): vorerst fertig, Stand Spielberg
- [x] `klippf` 2 Meldungen an den Flügelwänden der Postbrücke (Bäume daneben, am Bild sauber), `klippd` 0, `splitter` 0
- [x] `dreiecke` 5 schwache Keile nur an der Böschung hinter der T13-Tribüne, vom Auto aus nicht zu sehen
- [x] Asphaltflicken mit schmaler Kante angesehen, wirken natürlich
- [x] Spielberg unverändert (Summe aller Eckpunkte gleich)
- [ ] Leistung mit Autos, 25.12.: im Mittel 323 Aufrufe, 845.000 Dreiecke (Verfolgerkamera); Bildrate nur am Handy prüfbar
- [ ] Reste: („BROT FEHLT“ doppelt: 26.12. behoben, am Bild geprüft) Mittelgebirge am Horizont blass, Mauerwerk der Nürburg schlicht, Höfe und Gärten an der Strecke fehlen teilweise, 105 von 126.871 Bäumen schweben rund 0,5 m
- [ ] Ohne passendes Vergleichsfoto: T13, Flugplatz, Adenauer Forst, Wippermann, Kleines Karussell, Döttinger Höhe, Antoniusbuche
- [x] (26.12.) Dunkle Mulden in der Wiese am Karussell (m 12.000) und bei m 190 bis 202: Löcher zwischen Wiesenstreifen geschlossen, von oben und aus Fahrersicht angesehen
