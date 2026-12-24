# Shanghai: Punktliste und Funde (Stand 24.12.2026)

Ablauf wie Spielberg, Schritte 1 bis 4. Der Kritiker ist am 24.12. gelaufen (Runde 1, durchgefallen, Funde unten). „Geprüft“ heißt: Bild aus einer Spielkamera vergrößert angesehen, neben Foto oder Luftbild, soweit vorhanden.

Fotos nur zum Vergleich benutzt, nicht im Repository: Bilder des Architekten (Haupttribüne, Türme mit Flügelbauten, Boxen, Lotustribünen), dazu Luftbild.

## Sichtmessung (`qc/sicht.js`)
Größter Sehwinkel beim Fahren: Haupttribüne vorn 60°, ihre Rückseite bzw. ihr Dach 42°, Flügelbauten 27°, Boxenrückseite 9° (ab 260 m), Pavillons im See 5° (ab 180 m). Boxenrückseite und Pavillons bleiben deshalb schlicht; die Baumreihe zwischen Boxen und See entfiel.

## Punktliste
- [x] Boden: Ausläufe, Kiesbetten, Farbflächen und Absperrungen nach Luftbild (`CHN_RAND`), Draufsicht daneben gelegt; Boxenseite von Start/Ziel Asphalt bis zur Mauer
- [x] Rasen einheitlich: harte Naht zwischen zwei Körnungen entfernt (m 255, 3015)
- [x] Randsteine rot-weiß; Bremsspuren an zwölf Stellen angesehen, nur auf der Ideallinie
- [x] Boxen: Obergeschoss als hohes Glasband, grauer Sichtbeton, roter Streifen in der Boxengasse, Stirnseiten mit Fenstern
- [x] Türme mit Flügelbauten: heller blaugrüner Glaszylinder, Treppenskelett dunkler, Stützen enden an der obersten Plattform
- [x] Haupttribüne: zwei Ränge, gemischte Schalensitze (gelb, creme, weinrot, orangerot), Farbkreise unter dem Dach
- [x] Lotustribünen: helle Membran mit Nähten und hellem Ring, keine Büsche, Posten und Tafel mehr in der Tribüne
- [x] Zuschauer: Einzelpersonen, 34.396 (vorher 39.005)
- [x] Bäume und Hintergrund: 24 Blicke rund um die Strecke, runde Laubbäume, nichts kahl
- [x] Kleine weiße Bauten als offene Zeltpavillons, keine unter einer Werbetafel
- [x] Wasser im Umland: eigene Textur statt gezeichneter
- [x] Klipp-Prüfung: `klippd` 21 auf 1, `klippf` 22 auf 1; Ladefehler keine, `__wzWeg` leer
- [x] Dreiecke und Zeichenaufrufe (sechs Blicke, vorher und nachher): 0,33 bis 1,07 Mio. statt 0,38 bis 1,03 Mio.; 136 bis 416 statt 148 bis 400 Aufrufe

- [x] (24.12.) Lackfelder nach Luftbild ergänzt: dunkelgrün m 2595 bis 2664 rechts und m 3437 bis 3582 links, türkis m 4612 bis 4708 links
- [x] (24.12.) Lotusdächer neben den Fotos: Membran beige statt weiß, deutliche Nähte, dunkle Randleiste

## Offen
- [ ] Gemeldetes Flimmern an der Dachkante des Flügelbaus (−169, 38 m hoch, m 184): aus zwei Fahrerblicken im Standbild nicht zu sehen, Ursache nicht behoben, in Bewegung nicht geprüft
- [ ] Stirnseiten der Tribünen an Kurve 1: geschlossene Betonrahmen; das Foto zeigt dort ein offenes Stahlgerüst
- [ ] Zuschauerwälle an den Enden der Lotustribünen: dafür fehlen echte Höhendaten
- [ ] `tex.js`: der größte gezeichnete Rest ist eine nicht zugeordnete Fläche (Z3946, 1,9 Mio.); nur gemessen, nicht geklärt

## Kritiker Runde 1 (24.12.2026): durchgefallen
- [x] A1 schwarzbrauner Balken an der Boxenmauer verdeckt Boxenschilder (Blick Haupttribüne)
- [x] A2 Kurve 6: Betonmauer direkt hinter dem Innenrandstein, im Luftbild offene Fläche m 1360 bis 1475
- [x] A3 kahler grauer Klotz vor dem Turm (Zielkurve, ähnlich Kurve 3)
- [x] B4 Fensterband im Flügel zu lang und spitz (59 % statt rund 43 % der Breite)
- [x] B5 Stirnseite der Haupttribüne geschlossen statt offen mit Stützen
- [x] B6 Haupttribüne: Pfeiler und Lichtspalt zwischen letzter Reihe und Dach fehlen
- [x] B7 Lotustribüne: nur ein Rang statt zwei mit Quergang
- [x] B8 Lotusdächer: schwarzer Streifen statt dickem weißem Rohrring, Fußring und Mastspitzen zu dünn
- [x] B9 Kurve 1 innen: Asphaltstreifen und Leitplanke fehlen
- [x] B10 Betonmauern statt Leitplanken, Zaunpfosten gerade statt oben umgebogen
- [x] B11 hohe Laubbäume hinter der Tribüne an Kurve 1, dort ist offenes Land
- [~] C12 Aufsteller vor „JIADING“; Grassaum an der Boxenmauer; Kies Kurve 8 ohne Korn mit harter Kante

### Behoben am 24.12.2026 (am Bild neben den Fotos geprüft, 24 Fahrerblicke, keine Ladefehler)
Kurve 6 nach Luftbild mit freiem Auslauf und Kiesbett (`CHN_FREI`, `CHN_FLAECHE`); Boxen beginnen erst bei m −157 statt −305; Kommandostände aus `boxenStaende`; Flügel mit rundem Fensterband; offene Tribünenstirn (`userData.stirn`), Pfeilerreihe, helle Dachunterseite; Quergang in den Lotustribünen (`userData.gang`); Rohrring, Fuß und Mast der Schirme; Leitplanken statt Beton, nur die Boxenmauer bleibt Beton (`chnMauer`); Zaun oben umgebogen; Wand Kurve 1 innen näher; Bäume hinter der Kurve-1-Tribüne weg.
C12: Der „Aufsteller“ ist die seitlich gesehene Bremstafel und bleibt, der Grassaum an der Boxenmauer ist weg, offen ist nur das Korn im Kies von Kurve 8.
`klippf` 7, `klippd` ebenfalls 7 Meldungen: Flügelkante aus der Nähe ohne sichtbares Flimmern; Sturz über den Boxentoren (3 Stellen, 5,1 m hoch) am Bild ohne Befund.
Neu als kleiner Rest: kein Asphaltstreifen und kein Schriftzug hinter der Leitplanke in Kurve 1 (liegt hinter der Absperrung, nach der Regel weggelassen).
