# Abu Dhabi: Punktliste und Funde (Stand 25.12.2026)

Grundlage: Luftbild Esri (Aufnahme 18.10.2025, 0,46 m je Bildpunkt, ohne Rennaufbauten), OpenStreetMap, Fahrhöhen aus den Positionsdaten von OpenF1 (Qualifikation 2025), Fotos von den Tribünen (gpdestinations.com) und vom Rennwochenende 2025 (motorsport.com). Fotos liegen nicht im Repository. Ursprung 24,469355 N, 54,605582 E. Die Blicke der Mappe stehen in `tools/pruefen/mappen/yas.js`.

## Gebaut und am vergrößerten Bild geprüft
- [x] Y1 Streckenlinie nach OpenStreetMap und Luftbild: die alte lag meist bis 4 oder 5 m, höchstens 8,4 m neben der Fahrbahn. Länge 5260 m (echt 5281 m), Fahrbahnbreite je Punkt gemessen (11 bis 22 m). Fahrtrichtung, Start und Boxenseite (rechts) stimmen
- [x] Y2 Höhen: Kuppe von rund 10 m in Kurve 2 bis 4 (m 360 bis 1520). Die übrigen Unterschiede bleiben unter rund 2,5 m und sind bewusst eben gebaut
- [x] Y3 Banden, Ausläufe, Randsteine, Türkisbänder und Lackfelder am abgerollten Luftbild gemessen; Auslauf Kurve 14 mit eigener Bande durch die Ecke
- [x] Y4 Boxengebäude mit Zeltdach, Startportal silbern und gerundet, Shams Tower in der Achse der Zielgeraden
- [x] Y5 Haupt-, West-, Nord- und Südtribüne mit Zeltdächern, Fahnen, Einzelpersonen
- [x] Y6 Hotel mit Netzschale und Brücke, acht Brücken, Yas Plaza, Hallen, Yachthafen mit Kai, Stegen, Booten und Gästen
- [x] Y7 Palmen in den echten Reihen, Rasen und Boden nach Luftbild, keine gezeichneten Straßen hinter den Banden
- [x] Y8 Dämmerung: Fahrbahn neutral (Rot gegen Grün +1,9, Blau gegen Grün +2,0), Strahler als Körper mit Linsen, neuer Horizont mit Bauten und Wipfeln
- [x] Y9 Bewegt: Fahnen und Boote. Riesenrad, Lichtstrahlen und Fontänen sind an der Strecke auf keinem Foto zu finden und deshalb nicht gebaut
- [x] Y10 Punkt V4 (m 1335 bis 1400): im Rundgang in beide Richtungen unauffällig

## Sichtbarkeit beim Fahren (`sicht.js`, größter Sehwinkel)
Straßenbrücke m 2757 91 Grad, Betriebshaus Ost 86, Fußgängersteg am Hafen 77, Hotel Landflügel 72, Hotel Hafenflügel 68, Shams Tower 63, Yas Plaza und Hallen 59 Grad. Alle Bauten sind also zu sehen.

## Prüfläufe
- Rundgang alle 40 m in beide Richtungen (263 Bilder), gefundene Mängel behoben
- `klippf`: 273 Meldungen. 266 davon „flimmern“ am Hotel (Geschossbänder in derselben Ebene mit demselben Werkstoff, aus der Nähe kein Flimmern zu sehen); 7 „steckt in“ sind Pflanzen, deren Orte je Bau wechseln. An einem früheren Bau nachgemessen: von 229 Pflanzen ragte nur eine in ein Teil über 0,5 m Höhe, 104 m neben der Strecke. Beim letzten Bau nicht einzeln angesehen
- `klippd` (vor den letzten Bodenänderungen): 271 Meldungen, 265 davon wie oben, 5 „steckt in“, 1 an der Startampel
- `dreiecke`: 9 Meldungen (m 3720 bis 3740 und 4360, 47 bis 146 m entfernt), aus der Fahrt nichts zu sehen. `ecken`: 90 Meldungen, alle angesehen, glatt
- `splitter` 0, `FEHLER_SEITE []`, `__perr` leer, `__standWeg` leer, `__wzWeg` 0
- Lochsuche mit 4734 Strahlen quer zur Fahrbahn: 5 Treffer genau auf der Bandenlinie (m 2840 bis 2860, 3380), aus der Fahrt keine Lücke
- Bodenlöcher (25.12.): Graben bis 4 m tief zwischen Boxenmauer und Boxengasse und Löcher hinter den Banden behoben (`groundY`); danach rund 21.000 Strahlen zwischen Fahrbahn und Banden: ein einzelner Punkt 8 cm tief (m 2680). Hinter den Banden bleiben zehn Stellen an der Kuppe (m 480 bis 640, 1320, 1400), wo die Wiese rund 1 m unter der Fahrbahn liegt
- Zerfranste Randsteinflicken in der Wiese (m 1820 bis 1960) aus der automatischen Lochfüllung entfernt, von oben und aus Fahrersicht geprüft
- `tex`: gezeichnet sind nur Lack, Markierungen, Spuren, Randsteine, Banden, Schilder und die ferne Horizontlinie
- `nachthell`: außer dem Dämmerungshimmel nichts heller als die Fahrbahn; die Hotelsockel (vorher 164 bis 182) sind danach abgedunkelt worden
- Spielberg unverändert (Eckpunktsumme gleich)
- Leistung, gleiche Messung vorher und nachher: Kamera 0 298 auf 346 Zeichenaufrufe, 696.000 auf 911.000 Dreiecke (höchstens 909.000 auf 1.151.000); Kamera 2 297 auf 349 und 811.000 auf 1.027.000 (höchstens 1.127.000 auf 1.381.000); Texturen 138 auf 150. Bildrate am Handy nicht geprüft

## Kritiker Runde 3 (25.12.2026, Neubau): durchgefallen, 5 A, 5 B, 2 C
- [x] YK1 A Stirnseiten an Start und Ziel kahl: Ende des Boxengebäudes ohne Glasbänder, Dachterrasse und Zeltdach; Ende der Haupttribüne ohne überspannendes Zeltdach
- [x] YK2 A Bauten zu hell für die Dämmerung (Flachbau m 4560, Boxenstirn, Zeltdächer); Fahrbahn 55 bis 68, Wände bis 164
- [x] YK3 A helle Ausläufe wie Holzbretter (gezogene Textur, harte Kanten), helle Flecken in der Wiese
- [x] YK4 A Hotelbrücke: Enden frei in der Luft und im Gebäude, zwei dünne Säulen statt einer mächtigen Trichterstütze
- [~] YK5 A Zacken am Rand der Hotelhülle, weiße Punktlinie an der Brückenunterkante
- [x] YK6 B kantige Farbstreifen und stumpfer Randsteinanfang an der Zielgeraden
- [x] YK7 B Startportal silbergrau mit Platten, breiter Werbefläche und hängenden Ampeln
- [~] YK8 B Yachten: Rumpf harter Wechsel weiß/grau, Wasser nicht erkennbar, Menschen als Block
- [x] YK9 B Fangzaun in der Ferne milchig, Kanten von Feld zu Feld
- [x] YK10 B leere graue Fläche zwischen Tribüne und Zaun
- [x] YK11 C türkiser Lack schuppig · [x] YK12 C Lampenköpfe schwarz mit Lichthof, Masten zu dunkel

Reste (25.12.): YK5 gezackter Rand der Hotelhülle am rechten Bildrand direkt unter der Brücke; YK8 Yachten einfacher als im Foto, Wasser hinter der Kaimauer aus dem Auto nicht zu sehen.

## Offen
- [ ] Kritiker und Probefahrt des Nutzers (neue Linie, Kuppe, Banden)
- [ ] Heller Belag in Kurve 14: Beton oder Kies ist auf den Bildern nicht zu entscheiden, gebaut ist heller Belag
- [ ] Fast alle Vergleichsfotos sind bei Tageslicht oder am Nachmittag; in der Dämmerung gibt es nur wenige
- [ ] Tunnel der Boxenausfahrt nicht gebaut: liegt hinter der Innenbande nach Kurve 1, aus Autohöhe verdeckt
- [ ] Häuser am Hafen (m 4560 bis 4600) schlicht; Versatz zwischen Betonmauer und Kunststoffblöcken bei m 3976 links
- [ ] Westtribüne von den Plätzen aus: Schattenzacken am Fuß der Betonmauer (m 2440 bis 2520); aus dem Auto verdeckt

## Alte Funde (Runden 1 und 2 vom 23.12.2026), abgeglichen mit dem Neubau
Runde 1
- [x] 1 A Boxendach gliedern · [x] 2 A Hafenhäuser · [x] 3 A Hafen mit Kai und Stegen · [x] 4 A Sand durch Rasen und Pflaster ersetzt · [x] 5 A Farbstreifen nach Luftbild · [x] 6 A Horizont
- [x] 7 B Asphalt und Spuren · [x] 8 B Reifenstapel ohne Stufe · [x] 9 B Palmen und Dach gedämpft · [x] 10 B Dachträger enden an der Membran

Runde 2
- [x] 1 A Boden wie Tarnmuster · [x] 2 A Turm in der Achse der Zielgeraden · [x] 3 A Türkis nach Luftbild · [x] 5 A Bandenschrift
- [~] 4 A Ostufer: Hallen neu, runde helle Dächer und heller Turm dort nicht einzeln nachgebaut (in der Fahrt sehr klein)
- [x] 6 B Startbrücke silbern
- [~] 7 B Boxendach neu, Treppenbauten zur Hafenseite nicht gebaut (Rückseite)
- [~] 8 B Ostende der Haupttribüne nicht gerundet
- [x] 9 B Yachten verschieden · [x] 10 B Punktraster, Kegel und Klötze am Horizont
- [~] Parkplatz nördlich der Haupttribüne nur angedeutet, Piste am Ostufer entfällt (keine Straßen hinter den Banden)

## Abschlussprüfung 25.12.: vorerst fertig (Stand Spielberg)
- [x] Nachtmessung: Bahn 78 bis 90, heller sind nur Abendhimmel, Fenster, Hotelhülle, Lampen und weiße Lack- und Werbeflächen
- [x] Weißabgleich: Fahrbahn R-G 0,0, B-G +3,1
- [x] `klippf` 269, `klippd` 271 Meldungen: 266 am Hotel sind der bekannte Fehlalarm, die übrigen Stellen aus der Nähe angesehen, sauber
- [x] Rundgang alle 40 m in beide Richtungen (m 0 bis 5000) angesehen, keine Keile, keine Risse; Katar geladen, unverändert; Spielberg-Prüfsumme gleich
- [~] Reste: Yachten einfacher als im Foto, Rand der Hotelhülle aus einem Blick gezackt, Ostende der Haupttribüne; feine Linie bei m 2000 nur, wenn die Kamera genau auf der Mittellinie steht; Probefahrt am Handy

## Sonnenuntergang über das Rennen (26.12.2026, Wunsch des Nutzers)
Start bei tiefer Sonne, Abendrot um die Rennmitte, danach blaue Stunde, mit Beginn der letzten Runde Nacht unter Flutlicht; unabhängig von der Rundenzahl (Fortschritt des Führenden). Regen, Zeitfahren und Qualifying behalten das bisherige Licht. Baustein `ABEND` in `index.html`. Bildrate am Handy offen.

**27.12.2026 (Nutzer: „Die Sonne in Abu Dhabi geht nicht unter“):** Ab 50 Bildern je Sekunde stand der Verlauf still (`ABEND.tick` verwarf jeden Schritt unter 0,0004). Behoben in 3.14, mit einem echten 5-Runden-Rennen bei 60 Bildern geprüft. Regen lief über dieselbe Stelle und ist mit behoben.
