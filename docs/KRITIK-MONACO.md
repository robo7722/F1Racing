# Monaco: Punktliste und Funde (Stand 24.12.2026)

Ablauf wie Spielberg, Schritte 1 bis 4. Der Kritiker ist hier noch NICHT gelaufen. „Geprüft“ heißt: Bild aus Fahrersicht vergrößert angesehen, neben Foto oder Luftbild, soweit vorhanden.

Fotos und Luftbild nur zum Vergleich benutzt, nicht im Repository. Lage der Gebäude: OpenStreetMap. Höhen: IGN RGE ALTI. Luftbild: Esri World Imagery, Aufnahme 07.08.2025 (ohne Rennaufbauten).

## Streckenlinie
Linie im Mittel (Median) 0,57 m neben der Karte, Fahrtrichtung und Startlinie richtig, nicht verändert. Das Höhenprofil ist neu nach dem amtlichen Höhenmodell. **Alte Bestzeiten sind dadurch nur bedingt vergleichbar; eine Probefahrt steht aus.**

## Sichtmessung (`sicht.js`, größter Sehwinkel beim Fahren)
Hafenkai 84°, Auditorium 76°, Fürstenfelsen 72°, Fairmont 72°, Yachtclub 70°, Hôtel de Paris 55°, Café de Paris 50°, Boxen 48°, Kasino 48°, Kirche Sainte-Dévote nur 12° (an 2 von 50 Standorten). Palast, Ozeanographisches Museum und Kathedrale verdeckt: schlicht gelassen.

## Punktliste
- [x] Höhenprofil nach dem Höhenmodell, Stützmauern und Böschungen folgen ihm
- [x] Leitplanken an gemessener Lage, Randsteine und Auslaufflächen nach dem abgerollten Luftbild, keine erfundenen Kiesflächen
- [x] Banden mit Planen in eigenen, erfundenen Marken; Schrift nicht angeschnitten
- [x] Neue Schikane: durchgehende Bande um den Notausgang (`MC_FREI`), Asphaltfläche ohne Knick und ohne Flimmern (m 2060 bis 2170)
- [x] Haarnadel: bepflanzte Insel mit Mauer, roter Belag, Mauer außen
- [x] Tunnel: Lamellen zur Seeseite, runde Stützen, Leuchtenreihen
- [x] Rascasse: Restaurant mit Terrasse nach Foto
- [x] Boxengebäude auf die echte Länge begrenzt, Stirnseite mit Glasfront, Platanen davor schlank (steckten im Gebäude)
- [x] Gerüsttribünen am Hafen, an der Start-Ziel-Geraden und in Kurve 1, Einzelpersonen als Zuschauer
- [x] Startportal und Brücken auf richtiger Höhe (vorher nur rund 1 m lichte Höhe)
- [x] Pflaster des Hafenkais lag bei m 2292, 2362 und 2898 quer über der Fahrbahn: entfernt, mit `mco_i.js` über die ganze Runde gegengeprüft
- [x] Mauern als Bruchstein in Metern ausgelegt, Pflaster an steilen Stellen nicht mehr gezogen, Farbe grauer
- [x] Kugelbüsche durch Baumtafeln ersetzt
- [x] Reifenspuren nur auf der Ideallinie (24 Fahrerblicke)
- [x] Ladefehler: `FEHLER_SEITE []`; ein Netz mit ungültigen Zahlen (Rückseite der Tafel an der Boxenstirn) gefunden und behoben
- [x] Lochsuche: 3.469 Strahlen zwischen den Absperrungen, kein Loch, keine tiefer liegende Fläche
- [x] `splitter.js`: 0 Splitter auf der Fahrbahn
- [~] Klipp-Prüfung: `klippf` 91 Meldungen am vorletzten Stand (danach nur noch Mauer- und Fassadenfarbe geändert), `klippd` 86 (vor den letzten Korrekturen), weitgehend dieselben Stellen. Aus Fahrersicht an 24 Blicken in der Nähe der Stellen angesehen, dort nichts sichtbar; **nicht jede Meldung einzeln aus der Nähe geprüft**.
  - „Steckt in“ an den Boxen (Platanen): nachgemessen, Kronen reichen bis rund 13,6 m, die Fassade beginnt bei 15,0 m
  - „Sockel zu hoch“ (17): Gerüsttribünen auf Stahlrohr, in echt ebenfalls aufgeständert
  - „Flimmern“ (19): Stoßkanten an Boxen, Hausfronten und Tunneldecke; in Standbildern nicht zu sehen, in Bewegung nicht geprüft
- [x] `tex.js`: gezeichnet nur Banden, Schriften, Randsteine und Zielflagge; einfarbig Wasser, Glas, Kleinteile und ein Lambert-Werkstoff, der nicht einzeln zugeordnet ist
- [x] `__wzWeg` (Altpunkt): die Zahl zählt in Monaco nur Bäume und Büsche, die aus Häusern entfernt werden, keine fehlenden Gebäude. `__standWeg` ist leer
- [x] Spielberg unverändert (Eckpunktsumme bei festem Zufall gleich: 245 Netze, 11.324.171 Eckpunkte), Singapur und Baku laden ohne Fehler (nur geladen, nicht angesehen)

## Kosten (gleiche Blicke, alter und neuer Stand mit derselben Messung)
| | vorher (fc72abb) | nachher |
|---|---|---|
| Zeichenaufrufe im Mittel | 299 | 323 |
| Dreiecke im Mittel / höchstens | 1,10 Mio. / 1,83 Mio. | 1,04 Mio. / 1,77 Mio. |
| ohne Autos: Zeichenaufrufe | 227 | 254 |
| ohne Autos: Dreiecke im Mittel / höchstens | 782.000 / 1,11 Mio. | 745.000 / 1,10 Mio. |

Die Werte mit Autos schwanken von Lauf zu Lauf.

## Offen
- [ ] **Lage der Boxengasse:** In echt liegen die Garagen zur Hafenseite, die Boxengasse zwischen Gebäude und altem Kai. Im Spiel liegt die Boxengasse an der Geraden, weil die gemeinsame Boxenfahrt das so braucht
- [~] Altpunkt V4 „Monaco-Absturz“ (26.12.: Skriptspeicher von 282 auf 70 MB gesenkt, wahrscheinliche Ursache; Test am Handy offen): in der Cloud nicht nachgestellt (alle Ladeläufe dieser Sitzung ohne Absturz). Ob das Handy genug Speicher hat, zeigt nur ein Test dort
- [ ] 24 bis 27 Zeichenaufrufe mehr als vorher; insgesamt bleibt Monaco mit über 1 Mio. Dreiecken eine der schwersten Strecken
- [x] (26.12. aus zwei Blicken nicht mehr zu sehen) m 2130 rechts: kleiner sandfarbener Fleck an der Bande des Notausgangs
- [ ] Boxengebäude: Bauform nach dem gemeinsamen Generator; auf Fotos ist die Glasfront schräg und durchgehend
- [~] Kurve 1: die große Schirmpinie am Straßenrand (Foto) steht seit 24.12.; offen: Hügelhäuser ferner Bauart oft braun und gleichförmig
- [ ] Portier und Hafenkai: gepflasterte Flächen hinter der Bande wirken leer, keine Laternen, Zelte und Fahrzeuge
- [~] (Yachten seit 24.12. mit rund 3.500 Gästen, offen: Balkone) Keine Menschen auf Balkonen und Yachten, auf Fotos sind sie voll besetzt
- [ ] m 2060 rechts: Pflasterrampe hinter dem Notausgang leicht wellig
- [ ] m 1290: Mauer oben links glatt grau statt Bruchstein
- [ ] m 3044: Unterseite der Brücke sehr dunkel
- [ ] Altfunde aus `wahrzeichen-A` nicht nachgearbeitet: Kasino (Figuren, Stuck), Hôtel de Paris (glatte Rundtürme), Fairmont (Vorfahrt)
- [ ] Licht nicht mit einem Foto derselben Tageszeit verglichen; Flimmern in Bewegung nicht geprüft

## Vergleich mit neuen Fotos (Hauptsitzung 24.12.2026, Galerien 2024 bis 2026)
Quellen: Mercedes-Bildergalerien Monaco 2024, 2025, 2026; Fotos liegen in der Mappe (nicht im Repository).
- [x] MF1 Boxen: drei offene Geschosse mit Gästen, abschnittsweise hellrote Dächer, Markisen; gebaut ist die graue Generatorform → am Bild geprüft 24.12.
- [x] MF2 Haarnadel: Verkehrsinsel mit heller Steinmauer, dichten Blumen und Palmfarnen fehlt bzw. ist kaum bepflanzt; Randstein innen rot-weiß rundum → Insel als durchgehender Tropfen mit Mauer, Palmfarnen und rundum laufendem Randstein, am Bild geprüft 24.12.
- [x] MF3 Haarnadel, linke Innenbande: Knick und Versatz in der Schrift (spiel_07, Bildmitte links) → Ursache war ein Wandsprung von 2,3 m an den Inselenden, behoben 24.12.
- [~] MF4 Haarnadel außen: große dunkle Werbetafel über der Bande und Gerüsttribüne im Hang fehlen (Sicht prüfen) → Tafel (30 m) und Bruchsteinmauer gebaut 24.12.; Gerüsttribüne im Hang fehlt noch
- [x] MF5 Bäume am Felsen zu hell und gelbgrün, im Foto dunkles Grün mit Häuserreihe darüber → Gelände rechts der Anfahrt nach amtlichen Höhen (lag bis 15 m zu tief), dunkler Laubwald darauf, 24.12.
- [x] MF6 (24.12. am Bild geprüft) Tribünen am Hafen: blaue Sitze, Stahlgerüst sichtbar
- [x] MF7 Schirmkiefern hinter Sainte-Dévote mit dunkler flacher Krone
- [x] MF8 (selbst gefunden 24.12.) rund 2.000 Büsche (Hangfuß, Hanggrün, Gärten) wurden nie gezeichnet und 87 Palmenstämme standen ohne Krone; behoben
- [ ] MF9 Rasenkante der Gärten in 4-m-Zacken (nur aus der Luft gesehen, Sicht beim Fahren prüfen)


### Nachtrag 24.12. (Hauptsitzung)
- [x] MF7 Schirmpinien Sainte-Dévote rechts (m 286, 300), am Bild geprüft; ebenso Pinienreihe rechts an der Hafengeraden (m 2304 bis 2373), Kronen enden vor der Stützmauer
- [x] Tunnelausgang rechts (m 2078 bis 2134): Zypressen und Gebüsch vor der hohen Mauer
- [x] Hangwald am Rocher und Hanggrün dunkler, wie auf den Fotos
- [ ] Bougainvillea an der Mauer: mit den Buschkarten nicht überzeugend, weggelassen
- [x] `klippf` 101 Meldungen, 48 verschiedene Stellen aus Fahrersicht angesehen: sauber bis auf eine. Die Stämme der beiden Pinien von Sainte-Dévote kamen eine Ebene tiefer (m 2359, 2369) unten aus der Stützmauer; jetzt 2,7 m weiter von der Kante weg, am Bild geprüft. „Sockel zu hoch“ sind Tribünen auf Gerüst, wie in echt
- [ ] `tex`: Rumpf und Aufbau der Yachten (Z6718), kleinere Schilder und Fensterflächen (Z8919, Z4219) sind noch per Code gezeichnet
- [x] Tunnel (24.12., am Bild gefunden, nicht von `klippf` gemeldet): Betonblende des Hotels hing 10 cm unter der Tunneldecke, eine Ecke des Auditoriums kam bei m 1729 durch die Innenwand, Steinsockel der Stützen steckten im Geländer der Meerseite; alle drei behoben, acht Blicke durch den Tunnel geprüft

## Nachtrag 24.12. (Hauptsitzung)
- [x] m 1290, 2130, 3044, 2060 aus Fahrersicht angesehen: kein Sandfleck, Brückenunterseite hell genug, Mauer links mit Struktur
- Gezackte Pflasterkante in der Boxengasse bleibt: nur bei einer Kamera in der Boxengasse zu sehen, dort fährt im Spiel niemand
- [x] `klippd` 91 Meldungen: Bäume am Boxendach, Hafentribünen auf Gerüsten, Boxenaufbauten; zehn Stellen aus Fahrersicht angesehen, nichts sichtbar. Bereit für den Kritiker

## Kritiker Runde 1 (24.12.): durchgefallen
- [x] MK1 A Tunnel (spiel_09): orange Querlatten links gibt es im Foto nicht (helle Rundsäulen, niedrige Mauer, Geländer); rechts kleinteilige spiegelnde Kacheln statt Großplatten; dichte Reihe eckiger Strahler an der Wandoberkante statt runder Deckenlampen; Decke fleckiger Beton. **24.12. behoben: helle Rundsäulen alle 8 m mit niedriger Mauer und Geländer, rechts Großplatten, Leuchtenband wie auf dem Foto, Decke aus fleckigem Beton (eigene Textur); m 1640**
- [x] MK2 A La Rascasse (spiel_15, 1000–1280/250–300): helle ansteigende Fläche läuft vor die Hauswand bis an die untere Fensterreihe. **24.12. behoben: Riesendreieck des Quai-Pflasters, Höhe jetzt auf die Fahrbahn begrenzt; m 2850, 2925**
- [x] MK3 A Berg als glatter Kugelhügel (spiel_10, 11, 16), darauf fensterlose Klötze; Foto: lange unregelmäßige Bergkette mit Fels und Wald, Häuser mit Fenstern. **24.12. behoben: feineres Raster aus dem Höhenmodell, Fels und Buschwald, Häuser mit Fenstern; m 1985, 2240, 2925**
- [x] MK4 A Schirmkiefern (spiel_12, 02): kantiger Stamm mit Absatz, brettartige Äste, Krone wie ein Deckel, alle gleich. **24.12. behoben: neuer Baustein, jede Kiefer anders, Karten von der Kante ausgeblendet; m 262, 275, 2290, 2310, 2345**
- [x] MK5 A Hang an der Haarnadel (spiel_07, 750–1060/100–275): schwarzgrüne glatte Fläche mit gerader Kante; Foto: dichtes geschichtetes Grün, Treppen, Mauern. **24.12. behoben: geschichtetes Unterholz, Gartenmauer, Treppe; m 1240**
- [x] MK6 A Schikane (spiel_11): Auslauf leer und strukturlos, Busch direkt auf dem Belag (1160–1280/283–325), Randstein endet in roter Spitze. **24.12. behoben: Notausgangsstraße mit Linien, Büsche hinter der Leitplanke, Randstein mit grauer Rampe, Höhensprung von 21 cm geglättet; m 2085, 2100, 2120**
- [x] MK7 B Ste Dévote (spiel_02): hohes Wohnhaus mit vollen Balkonen, Pfeilergang, Balustrade fehlt; Balkone leer. **24.12. behoben: Wohnhaus mit Gästen auf den Balkonen, auch an der Stirnseite, Pfeilergang und Balustrade; m 236, 275, 300**
- [x] MK8 B Start (spiel_01): schwarzes Gerät hängt in der Baumkrone (1018/55), graue Pfeilerstücke mit Zackenkante neben dem Kommandostand. **24.12. behoben: das Gerät war der glatte Kern der Platane, jetzt Laub; Kommandostand vergrößert angesehen, sauber; m 3190**
- [x] MK9 B Hôtel de Paris (spiel_04): dunkelgraue eckige Fläche hinter den Palmen (638–667/224–248), Laubklumpen; links leeres dunkelgrünes Feld mit Steinbalken quer hindurch. **24.12. behoben: Ladenzeile mit Pfeilern, Schaufenstern, Markisen und Terrasse nach Foto, Palmenkronen sitzen am Stamm; m 860**
- [x] MK10 B Portier (spiel_08): Mauer rechts eintönig mit wiederkehrenden Steinen und Helligkeitsnaht bei x 945; links Palmen auf nackter grauer Ebene. **24.12. behoben: Lisenen, Gesimsbänder und Bewuchs an der Mauer, links Hecke und Garten; m 1440. Vergleich nur mit älteren Aufnahmen, ein Rennfoto dieser Stelle fehlt**
- [x] MK11 B Casino-Ausgang (spiel_05): Gesims endet als Spitze im Leeren (965–985/88–110), rote Markisen vor türkisen verdecken ein Schild. **24.12. behoben: drei Kleinstvorsprünge im Umriss entfernt, Schaufenster ohne eigene Markise; m 935**
- [x] MK12 B Rascasse-Anfahrt (spiel_15, 935–985/100–145): dunkle Blattfetzen neben der Dachecke. **24.12. behoben: war dunkler Boden zwischen den Kronen, Unterwuchs dichter, Bodennormale nach oben (die Nordwand lag schwarz im Gegenlicht); m 2790, 2805, 2830, 2850, 2925**
- [~] Mappe: Fotos ergänzt zu Beau Rivage, Hôtel de Paris, Casino, Mirabeau bis Haarnadel (monacolife.net, ohne Rennaufbau), Casino, Tunnel und Hafengerade hinter der Schikane im Rennen (Motorsport Images). Offen: Portier und die Schikane selbst; Fotos liegen nicht im Repository
- [x] Schlussprüfung 24.12.: `klippf` 94 (vorher 101), `klippd` 91 Meldungen, weitgehend dieselben Stellen wie in der früheren Prüfung (Stoßflächen der Boxen und Stände, Tribünen auf Gerüst); 24 Blicke an gemeldeten Stellen angesehen, nicht jede Meldung einzeln. `splitter` 0, `ecken` 57 Meldungen, zwölf Blicke angesehen, glatt. `page_errors` und `FEHLER_SEITE` leer, Spielberg unverändert. `klippf`, `klippd`, `splitter` und `ecken` liefen vor der letzten Änderung (nur die Lichtnormale am Rocher)
- [x] Kosten mit derselben Messung: ohne Autos 273 auf 250 Zeichenaufrufe, 806.000 auf 731.000 Dreiecke; mit Autos 352 auf 337 und 1.154.000 auf 1.122.000

## Beim Zeigen gefunden (24.12.)
- [x] Haarnadel-Ausgang (m 1290): Klinkerfläche zog sich als steile rote Rampe an der Stützmauer hoch. Jetzt Stufe hinter der Beetmauer und verputzte Stützmauer bis zum Bruchstein; am Bild geprüft
- [ ] Tunneleingang: Himmel hinter der Stützenreihe und Notausgangsstraße der Schikane schlicht, Fotos mit Rennaufbau fehlen
- [x] Nutzerfund 24.12.: Tunneleingang rechts: Gesims läuft an den Wandstücken entlang bis in die Pfeiler, lose Büsche entfernt; am Bild geprüft
- [x] Nutzerfund 24.12.: Stützmauer nach der Haarnadel: überall dieselbe Steinart, Relief nicht mehr umgekehrt; am Bild geprüft
- [ ] ganze Strecke danach alle 20 m in beide Richtungen auf solche Mauerstellen durchsehen

### Rundgang 24.12. (Nutzer: „Achte auf solche Fehler“)
- [x] Haarnadel m 1306 (Nutzerfund): Bruchsteinmauer endete frei, dahinter Lücke mit loser roter Kante. Quermauer, Deckel und Mauerkrone gebaut, am Bild geprüft
- [x] Hôtel de Paris m 840: leere Stirnseite des Ladenvorbaus, jetzt Schaufenster mit Markise
- [x] m 1000 links: verzerrte Klimageräte in den Fenstern, jetzt hohe Fenster mit passendem Seitenverhältnis
- [x] Portier m 1426: nackte Stirnwand, jetzt Lisenen, Gesimse und Krone wie an der Front, eine Steinart
- [x] m 0 bis 560 und m 1640 bis 3290 ansehen (25.12.)

### Rundgang-Reste 25.12.
- [x] Dunkle Fensterwand unter der MONACO-Tafel (m 2840): Glas mit Himmelsspiegelung (`zimmerGlas`)
- [x] „Schwebender Kasten“ am Hang: HELIOS-Tafel von der Kante gesehen, steht auf Stützen, in Ordnung
- [x] Graue Platte an der Leitplanke m 1632: Rückseite der 50er-Tafel, in Ordnung
- [~] Leeres Endstück der dunkelblauen Bande vor dem Tunnel (m 1506), einfarbige hohe Mauer m 2120: klein, bleibt
- [~] `klippf` 25.12. nach den Maueränderungen: 104 Meldungen (vorher 94). Alle Flimmerstellen aus Fahrersicht angesehen: Boxen, Boxenende, Mauer m 1456 und Hafenhaus m 2299 im Standbild sauber; im Tunnel (m 1554, 1602, 1791) fehlte den Türnischen die Decke, behoben und am Bild geprüft. Offen: `klippd` erneut

### Nachtrag 25.12.2026 (`klippd`, 92 Meldungen angesehen)
- [x] 30 gemeldete Stellen aus Fahrersicht angesehen, unauffällig bis auf die nächste Zeile
- [x] m 2334 bis 2400 rechts: Portalfuß „MONTE-CARLO“ schwebte mit schwarzer Platte über der Stützmauer (Füße reichen jetzt bis auf den Hang), nackte Pflasterschräge zwischen den Mauern bepflanzt
- [x] Pinienstämme waren mehrfach eingeschnürt (Querschnitt drehte sich um 90 Grad), jetzt glatt
