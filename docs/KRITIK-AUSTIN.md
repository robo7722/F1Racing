# Austin: Punktliste und Funde (Stand 25.12.2026)

Grundlage: Luftbild Esri World Imagery (Aufnahme 05.11.2025, kurz nach dem Rennen), OpenStreetMap, gefahrene Linie und Höhen aus den Positionsdaten von OpenF1, Geländehöhen USGS 3DEP. Fotos: Rennwochenenden 2022 bis 2025 (austin.culturemap.com, motorsport.com, autosport.com), Zuschauersicht je Kurve (oversteer48.com, motorsporttickets.com), Bauten (architecturalrecord.com, e-architect.com, archdaily.com). Fotos liegen nicht im Repository.

## Gebaut und am vergrößerten Bild geprüft
- [x] AU1 Streckenlinie, Fahrbahnbreiten und Höhen neu, Start- und Ziellinie, Startplätze, Außenbogen von Kurve 12
- [x] AU2 Banden je Seite nach Luftbild, freie Züge an den Ausläufen, nur fiktive Marken
- [x] AU3 Kies, Asphaltausläufe und dunkle Ausbesserungsfelder nach Luftbild, gefräste Felder mit geraden Kanten
- [x] AU4 Randsteine beidseitig von Hand am abgerollten Luftbild abgelesen (48 Abschnitte, Feldlänge 2,5 m), Farbbänder Rot und Grün, weiße Querstriche, gestrichelte Linie zur Boxeneinfahrt
- [x] AU5 Bemalung an Kurve 1, 12 und 16 bis 18 (Sterne, Streifen, Texas-Flagge); Rot und Grün an Rennfotos gemessen
- [x] AU6 Boxengebäude mit zwei Balkonen, Gästen und weit auskragendem Dach, Rückseite, Fahrerlager; Boxengasse an Ein- und Ausfahrt geschlossen
- [x] AU7 Haupttribüne mit gestaffelten Segeln und Kopfbau, Tribünen Kurve 1, 9, 12, 15, 19 und Gegengerade
- [x] AU8 Aussichtsturm mit rotem Schleier, Bühne, Positionsturm, Gittermast
- [x] AU9 Brücken an Kurve 3 und 16, verkleidete Treppenbrücke vor Kurve 10, Werbeportale, Startportal, Kragarm mit Werbetafel vor Kurve 20
- [x] AU10 Hallen am Fahrerlager und Betonbau an Kurve 20 am heutigen Standort, Festzelte und Zeltreihe
- [x] AU11 Trockene Wiese, Gehölze aus dem Luftbild, Parkplätze und Wege hinter den Banden als Wiese
- [x] AU12 US-Fahne und Texas-Fahne wehen (zwei Bilder verglichen)

## Alte Funde
- [x] vier Klipp-Funde der alten Fassung (Bauten ersetzt) · [x] Boxenschild RACING BULLS vollständig lesbar · [x] Reste in der Boxengasse · [x] Segel der Haupttribüne gestaffelt · [x] Haube und Plattform des Turms · [x] Hangtribünen am Foto abgeglichen · [x] Betonmauern im Schatten blaugrau: Weißabgleich neutral, graue Hallenwände im Schatten noch leicht kühl

## Sichtbarkeit beim Fahren (`sicht.js`, größter Sehwinkel)
Boxengebäude 45 Grad, Tribüne Kurve 12 45, Haupttribüne 44, Tribüne Kurve 15 44, Tribüne Kurve 1 43, Tribüne Kurve 9 33, Festzelt 16, Bühne 14, Brücke Kurve 3 14, Treppenbrücke Kurve 10 14, Aussichtsturm 9, Positionsturm 4, US-Fahne 3, Texas-Fahne 3.

## Prüfläufe
| Prüfung | Ergebnis |
|---|---|
| Rundgang alle 40 m, beide Richtungen, dazu Boxengasse von innen | vollständig angesehen (vor den letzten Änderungen), Funde behoben; Kurve 1, 19 und 20 danach einzeln in Draufsicht und Fahrersicht |
| `boxendicht` | Ein- und Ausfahrt geschlossen, am Bild geprüft; gemeldet werden noch 30 m², davon 18 m² bei m −500 hinter der Einfahrt |
| `gras_im_auslauf` (eigene Fassung) | 24.373 Punkte, 0 Treffer |
| Lochsuche | 31.339 Strahlen, 0 leer |
| `innen_bande` | auf der befahrbaren Seite nichts Unzulässiges |
| `weiss` | Fahrbahn Rot gegen Grün −1,2, Blau gegen Grün 0,0 |
| `klippd` und `klippall` (26.12., Endstand) | `klippd`: 3 Meldungen, alle „Sockel zu hoch“ an Tribünen, aus Fahrersicht unauffällig (vorher 20, davon 17 an den Frontscheiben der Lkw im Fahrerlager, behoben). `klippall` vor dieser Änderung 17, darin 2 am Startportal, angesehen und sauber; danach nicht wiederholt |
| `innen_bande`, Gras im Auslauf | 26.12.: Fläche rundum geschlossen (297.957 m²), innen nur Boden, Reifen und eine Bremstafel; 24.007 Strahlen, kein Gras auf Asphalt |
| Rundgang am Endstand (26.12.) | 276 Blicke alle 40 m in beide Richtungen, alle angesehen: keine Keile, kein Graben. Zwei auffällige Stellen nah geprüft und in Ordnung: m 130 links ist die Querwand der geschlossenen Boxenausfahrt, m 2120 der Schatten des Werbebanners |
| Banden und Boden (26.12.) | `bandenstufe` überall 0,00; `bandenboden` innen höchstens 0,26 m; `bueschel` 3 von 4965 über 12 cm |
| `splitter` | 0 Meldungen |
| `ecken` | 314 Meldungen am Endstand, nicht einzeln angesehen: weiße Linien, Wiesenkanten, Höhensprünge zwischen nahen Streckenteilen, 10 Knicke der Absperrung; im Rundgang nichts Kantiges gesehen |
| `dreiecke` | 17 Keile am Endstand, alle an einem fernen Bau bei m 4360 (45 m), aus Fahrersicht nicht zu erkennen |
| `tex` | gezeichnet nur Schilder, einfarbig nur Kleinteile |
| Ladefehler | `FEHLER_SEITE []`, keine ausgelassenen Bauten, Bemalung vollständig |
| Andere Strecken | Spielberg: Eckpunktsumme unverändert (245 Netze, 11.324.171 Punkte); übrige Strecken nicht geladen |
| Leistung mit 22 Autos (Endstand) | 300 Zeichenaufrufe und 816.000 Dreiecke im Mittel, höchstens 1.049.000 (Verfolgerkamera); Cockpit 309 und 953.000, höchstens 1.155.000. Vor dem Umbau 244 und 686.000 |
| Boxengasse, Weißabgleich | 26.12.: Ein- und Ausfahrt zu (30 m² Messrest); Fahrbahn neutral (0,0 / −0,7) |
| Leistung ohne Autos | 174 auf 199 Zeichenaufrufe, 382.000 auf 485.000 Dreiecke, höchstens 611.000 auf 808.000 |

## Offen
- [ ] Kritiker und Probefahrt des Nutzers (neue Linie, Höhen, Banden)
- [ ] Bildrate am Handy nicht geprüft; Austin kostet jetzt rund 25 Aufrufe und 105.000 Dreiecke mehr als vorher
- [ ] Rennfotos von Kurve 20 zeigen eine überdachte Tribüne hinter dem Kiesbett und ein Festzelt; im Luftbild vom November 2025 stehen beide nicht mehr, dort ist Baustelle. Gebaut ist der Stand des Luftbilds
- [x] (26.12., nach dem Luftbild gebaut, an fünf Blicken geprüft) Brücke Kurve 3 (m 850): schräger Käfigsteg mit abgewinkelter Treppe links, rechts eben auf den Hang; vorher Betonplatte mit Böschungen
- [ ] Bemalung wechselt je Jahr: gebaut ist der Stand vom 05.11.2025, Sponsorenflächen auf dem Lack fehlen
- [ ] Bande links m 4190 bis 4210 steht 1 bis 2 m weiter innen als im Luftbild
- [x] (26.12., am Bild geprüft) Unterstand der Streckenposten stand bei m 124 in der geschlossenen Boxenausfahrt
- [x] (26.12. angesehen: liegt hinter der Bande, aus dem Auto nicht zu sehen) kleiner Wiesenfleck an der Boxeneinfahrt bei m 5090
- [ ] Bandenversatz rechts bei m 105 (Tor in echt): die Tafelschrift wird dort angeschnitten
- [ ] `foldLim`: Kanten werden in engen Kurven breiter als verlangt; kann andere Strecken treffen, dort nicht geändert
- [ ] Dach der Bühne vereinfacht
- [ ] Foto 03 der Mappe ist von etwa 2012, Farben und Werbung sind dort anders als heute

## Kritiker Runde 1 (26.12.2026): durchgefallen, 7 A, 4 B, 1 C
Bilder: Mappe `tools/pruefen/mappen/cota.js`, Pixel im Spielbild 1280 × 520.
- [x] AK1 (A) spiel_15 (40–380, 285–345): Rand des grauen Fahrerlagerplatzes läuft wellig und zackig
- [x] AK2 (A) spiel_15 (0–290, 260–290), spiel_14 (570–745, 228–238): Halle mit schwarzen schrägen Teilen und bunten Rechtecken; in echt schlicht graubeige, davor Lkw, Container, Zelte
- [x] AK3 (A) spiel_03 (400–585, 130–350): Haupttribüne, Stirnseite des Oberrangs offen, vorderes Dach als flache Platte neben den Rängen, dahinter nur Wiese
- [x] AK4 (A) spiel_03 (10–365, 365–520), (0–62, 384–425): Zeltdächer liegen auf der Wiese, Textur verzerrt
- [x] AK5 (A) spiel_01 (775–1280, 140–350): Tribünen am Starthügel, wellige Oberkante, Block schwebt über Betonband, rechter Block auf hoher weißer Wand
- [x] AK6 (A) spiel_12 (800–1280, 175–345): Dach der Bühne läuft flach über den Boden; in echt breit, freitragend auf hohen weißen Schrägstützen; Betonkeil rechts prüfen
- [x] AK7 (A) spiel_15 (735–785, 248–340), spiel_14 (1015–1070, 220–330): weiße Linie und rot-grünes Band mit kleinen Knicken
- [x] AK8 (B) spiel_02, 03, 13: Wiesen einheitlich dunkelbraun; in echt strohgelb mit hellen, dunklen und grünen Stellen
- [x] AK9 (B) spiel_08 (930–1280, 180–300): Hang mit gleichen Kugelbäumen; in echt offener trockener Hang mit Zuschauern
- [x] AK10 (B) spiel_14 (345–570, 235–297): Klubgebäude, Gäste im Boden versunken, viele Zeltspitzen statt eines großen Satteldachs mit Giebel
- [x] AK11 (B) spiel_13 (720–1280, 290–490): Weiß im Auslauf Kurve 12 zu grau, äußeres grünes Band fehlt, harte bogenförmige Asphaltkante
- [x] AK12 (C) spiel_04 (0–1280, 30–205): Gäste auf den Boxenbalkonen in einer gleichmäßigen Reihe

**Behebung (26.12., jeder Punkt am vergrößerten Bild neben dem Foto geprüft):** Fahrerlagerkante auf die gemessene Böschungsoberkante gelegt; Halle neu, davor Lkw und Container; Haupttribüne mit Kopfbau und Vordach; Zeltdorf auf Geländehöhe; Tribüne Kurve 1 mit gerader Oberkante; Turm mit weißen Treppen, Schleierdach auf hohen Schrägstützen; Wiese strohgelb mit Flecken; Hang an Kurve 11 offen mit Zuschauern; Klubhaus mit großem Satteldach; Weiß in Kurve 12 heller, Belagkante weg; Balkone mit Stabgeländern und Gästen in Gruppen; helle Treppengänge in den Tribünen.

**Kleine Reste:** Menge am Hang Kurve 11 von der Tribüne Kurve 9 aus kleiner als auf dem Foto, dort fehlen die Zelte links; Marineblau in Kurve 12 etwas dunkler als im Luftbild; Randstein am grünen Band Kurve 19 in echt blasser; Brücke Kurve 3 in echt ein Käfigsteg; Bande links m 4190 bis 4210 rund 1 bis 2 m zu weit innen; Bildrate am Handy offen.
