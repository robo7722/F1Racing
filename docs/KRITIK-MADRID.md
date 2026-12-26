# Madrid (`mad`, Madring): Punktliste und Funde (Stand 26.12.2026)

Grundlage: Rundgang vom 09.09.2026 und Rennfotos September 2026, Luftbild (Baustand Herbst 2025), Positionsdaten OpenF1, Höhenmodell IGN, OpenStreetMap. Kamerastandorte der Mappe: `tools/pruefen/mappen/mad.js`. Der Kritiker hat die Strecke noch nicht geprüft.

## Gebaut und am vergrößerten Bild geprüft
- [x] MA1 Streckenlinie, Breiten und Höhen neu (vorher auf 0,4 gestauchte Höhen); Start/Ziel, Fahrtrichtung und Boxenseite (rechts) stimmen
- [x] MA2 Banden rundum gemessen, drei Ausläufe als freie Züge (Kurve 1/2, Schikane, Kurve 13), Farben je Abschnitt, Marken erfunden; Boxengasse geschlossen
- [x] MA3 Randsteine rot-gelb, Lackflächen mit Schrift nach Rundgangsfotos
- [x] MA4 Boxengebäude mit Gästedecks, Glasbauten, Startbogen, Haupttribüne mit Planendach
- [x] MA5 IFEMA-Hallen und Halle 14 mit türkiser Glasfront und auskragendem Dach
- [x] MA6 Tribünen dem Bogen der Bande folgend, La Monumental mit Querneigung; Dächer nur an den Blöcken, an denen das Foto sie zeigt
- [x] MA7 zwei Unterführungen, Fußgängerbrücken in den Farben des Abschnitts
- [x] MA8 Flagge, Rundbau, Bildwände, Zelte, Tankstellenschild, Palmen
- [x] MA9 Hügel, Bäume, Wohnblöcke mit Kränen, Horizont (Cuatro Torres, Sierra)
- [x] MA10 Licht, Himmel, Weißabgleich
- [x] MA11 Selbstprüfung und Prüfläufe

## Alte Funde
- [x] Außentribünen zu niedrig · [x] Lücken zwischen den Außenblöcken · [x] Hallensockel · [x] weiße Pyramide vor der Tribüne m 2660 · [x] bläuliche Betonmauern · [x] kahler Hintergrund · [x] vier alte Klipp-Funde (alle durch Neubau ersetzt)

## Sichtbarkeit beim Fahren (`sicht.js`, größter Sehwinkel)
Haupttribüne 78 Grad, Außenring Monumental 78, Boxen 73, Halle 14 68, Innenring 66, Halle 1 48, Rundbau 38, Bauten hinter der Monumental 29.

## Prüfläufe
| Prüfung | Ergebnis |
|---|---|
| Rundgang alle 40 m, beide Richtungen (270 Blicke) | Stand 9c891fce, ohne offenen Fund; danach nur die geänderten Abschnitte (Kurve 11, Monumental bis m 2990) neu angesehen, kein zweiter voller Rundgang |
| Banden dicht (waagerechte Strahlen vom Asphalt) | 15.501 Strahlen, 0 Lücken; Flutung endet überall an der Bande |
| `boxendicht` | meldet m 196 bis 312: Fehlalarm am offenen Auslauf Kurve 1/2, mit Strahlen und Bild gegengeprüft |
| Lochsuche von oben | 9.146 Strahlen, 0 leer; drei Punkte 1,3 bis 1,6 m tief hinter der Bande, nicht zu sehen |
| `bandenstufe`, `bandenboden` | alle Übergänge 0,00 m; drei Einzelstellen (m 1344, 3098, 3112), am Bild unauffällig |
| `gras_im_auslauf`, `bueschel`, `splitter` | 0 von 1.505, 0, 0 |
| `dreiecke` | 0 Keile |
| `ecken` | 86 Meldungen, am Stand davor (85) angesehen, glatt |
| `tex` | nur Himmel, Glas und Kleinteile ohne Textur |
| `weiss` | Fahrbahn Rot gegen Grün +2,4, Blau gegen Grün 0,0 |
| `klippf`-Art, alle Netze sichtbar | 76 Meldungen, 892 Objekte, 5.953 Punkte |
| `klippd`-Art, alle Netze sichtbar | 134 Meldungen, 892 Objekte, 17.629 Punkte |
| Meldungen der Klipp-Prüfung | nicht jede einzeln angesehen, aber alle gehäuften Stellen (rund 30 Blicke aus Fahrersicht): kein Flimmern im Bild. Meist bündige Rückseiten an Hallentoren und in den Unterführungen |
| Büsche | 4 von 763 berühren ein Bauwerk (m 680, 2600, 3680), aus Fahrersicht nicht zu sehen; die Lage wechselt je Bau |
| Ladefehler | `FEHLER_SEITE []`, keine ausgelassenen Bauten |
| Andere Strecken | Spielberg unverändert (245 Netze, 11.324.171 Punkte, gleiche Prüfsumme), gemessen vor dem Zusammenfassen der Tribünennetze, das nur im Madrid-Block steht; übrige Strecken nicht geladen |
| Leistung mit 23 Autos, nach Neustart | 332 Zeichenaufrufe (vorher 266), 933.000 Dreiecke im Mittel (vorher 778.000), höchstens 1.441.000 (vorher 1.284.000) |
| Leistung ohne Autos | 259 Zeichenaufrufe (vorher 184), 617.000 Dreiecke (vorher 446.000), höchstens 776.000 (vorher 630.000) |
| Nachprüfung 26.12. nach den Restarbeiten | 342 Aufrufe, 938.000 Dreiecke mit Autos (höchstens 1.452.000); 269 / 623.000 ohne Autos |
| Klipp-Prüfung 26.12., alle Netze sichtbar | 68 und 45 Meldungen (1.589 Objekte, 6.378 und 17.893 Punkte); per Strahl aus Fahrersicht 6 von 81 Stellen möglich, diese 6 nicht einzeln angesehen |
| Splitter, Büsche, Ladefehler 26.12. | 0; 1 von 1.231 Büschen berührt ein Bauwerk (m 1760 rechts, nicht angesehen); `FEHLER_SEITE []` |
| Spielberg 26.12. | unverändert (245 / 11324171 / 2394134697.7) |

## Offen
- [ ] Kritiker; Probefahrt des Nutzers (neue Linie, Höhen, Querneigung, Banden)
- [ ] Leistung liegt 10 Zeichenaufrufe über der Vorgabe (342 statt höchstens 332); Bildrate am Handy nicht geprüft
- [x] rechts m 2700 bis 2790 nur Wiese mit Büschen → Sandplatz an Kurve 12 gebaut 26.12.
- [x] Bildwände an der Schikane kleiner als auf dem Foto und ohne Gerüstrahmen → behoben 26.12.; Büsche davor gelichtet, Tafel 100 steht jetzt 42 m näher an der Schikane, Erde dunkler
- [x] Bremstafeln weiß statt blau → Tafeln 150 und 100 hellblau, die 50 weiß wie auf Foto 04
- [x] Bande um m 1650: Wechsel von Hellblau auf Schwarz liegt anders als auf dem Foto → behoben 26.12.
- [x] Wellendach der Plaza als Drahtgeflecht statt Schachbrettmuster → Schachbrett als Textur 26.12.
- [x] zweite Unterführung innen heller als auf dem Foto, Ziegelfeld neben der Einfahrt fehlt → behoben 26.12.; von innen bleibt die Fahrbahn lesbar
- [x] Palmen dichter und gedrungener als auf dem Foto → schlanker 26.12.
- [ ] Tribünen im Spiel voll besetzt, auf den Rundgangsfotos leer
- [ ] Mappe ohne die Blicke 12, 17, 19 und 22: Standort des Fotos nicht genau getroffen (07 nur weggelassen, um bei 18 Paaren zu bleiben)
- [x] Klipp-Stellen aus Fahrersicht ansehen: m 1294, 2764, 2886, 2894, 4033, 4897; dazu Busch m 1760 rechts → angesehen, nichts zu sehen (26.12.)
- [ ] kein voller Rundgang nach den Restarbeiten, nur Mappe (18 Blicke) und Einzelstellen
- [ ] Foto 06: Stirn der Tribüne GC05 ist eine geschlossene graue Wand, auf dem Foto offenes Gerüst; Hügel dort stärker bewachsen als auf dem Foto
- [ ] Foto 13: Türme der blauen Brücke noch etwas höher und näher als auf dem Foto
- [ ] Foto 02: Dachaufbauten des Rundbaus aus diesem Blick nicht zu sehen; Foto 09: rechts Mauer statt Baum; Foto 15 und 18: Kamerastandort nicht deckungsgleich

## Kritiker Runde 1 (26.12.2026): durchgefallen, 4 A, 6 B, 2 C (Bildnamen aus der Mappe)
- [x] DK1 A Bild 05: Hang vor der Brückenwand als spitzes, schnurgerades Dreieck; Foto: bewachsene Böschung mit trockenem Gras bis zur Flügelmauer → Böschung bis fast an die Deckoberkante, Beton nur neben der Öffnung (26.12.)
- [x] DK2 A Bild 18: sechs glatte rote Quader hinter der Bande → Container entfernt (26.12.)
- [x] DK3 A Bild 11: Lack in Kurve 11 bonbonrosa statt mattes Weinrot, Schrift unlesbar → matter, größere Schrift (flach gesehen weiter stark gestaucht) (26.12.)
- [x] DK4 A Bild 20: Plane über der Unterführung wirkt wie verbogene Betonwand, Pfostenstummel darüber → Knitterfolie zwischen Pfosten vor der Folie (26.12.)
- [x] DK5 B Bild 21: IFEMA-Halle, Glas gleichmäßig türkis, Dach kragt zu weit aus, Schriftzug fehlt → Glas in Blautönen, Dach bündig, Schriftzug an der Stirn (26.12.)
- [x] DK6 B Bild 01: Boxentore bei voller Startaufstellung geschlossen → offene Garagen auch im Ostteil (26.12.)
- [x] DK7 B Bild 01: Tribünendach von unten sandgelb mit losen Zickzacklinien statt dunkler Blechrippen → dunkle Untersicht mit Rippen (26.12.)
- [x] DK8 B Bild 10: Tribünenwange sägezahnartig, graue Lücke, gelbes Motiv zu dünn → gerade Oberkante, breiter Blitz (26.12.)
- [x] DK9 B Bild 15: Busch an der Innentribüne des Monumental → Bewuchs im Innenfeld gesperrt, Busch weg (26.12.)
- [x] DK10 B Bild 06: Tribünenstirn geschlossen statt Gerüst, Kugelkronen am Hang → offenes Gerüst, Sträucher statt Kronen (26.12.)
- [x] DK11 C Bild 09: Palmenkronen wie Schirme → Krone rund, oben aufrechte Fächer, unten trockener Behang, am Bild geprüft (26.12.); Mauer rechts bleibt
- [~] DK12 C Bild 14: Fahnen zu kurz, Bildschirm über der linken Tribüne fehlt → Fahnen länger (26.12.), Bildschirm offen
- [x] Weißabgleich Fahrbahn R-G +0,0, B-G -1,4 (vorher +3,4 / -4,0); Rundgang alle 80 m in beide Richtungen (134 Blicke) angesehen (26.12.)
