# Übergabe: Silverstone, Shanghai, Montréal, Suzuka, Melbourne, Interlagos (23.12.2026)

Zweig `wahrzeichen-C`, Arbeitskopie `_bots/wzC`. Alle sechs Strecken fielen beim letzten Kritikerlauf (23.12., nachts) durch. Danach wurde ein Teil der Funde behoben; **seitdem hat kein Kritiker mehr geprüft**.
Letzter Bildlauf nach dem letzten Einmischen von grafik-modelle (be73ee8): nur Interlagos, Shanghai, Silverstone (je ein Bild, keine Seitenfehler, nichts schwebt). Montréal, Suzuka, Melbourne wurden zuletzt davor gerendert.
Prüfmappen (Foto und Spielbild, gleiche Nummer = gleiches Motiv, nur im Zwischenordner): `C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad/wzC_mappe/<strecke>/`

Werkzeug: `luftbild.py` lag auf manchen Strecken versetzt (Shanghai 36 m, Silverstone 16 m, Montréal 12 m). Berichtigte Fassung: `tools/gelaende/luftbild_umriss.py` (gleicht an der Streckenlinie aus).

## Silverstone
- Fertig, angesehen: The Wing (drei Fotos zurückgerechnet, Fototexturen, dunkle Boxenzone), Hotel und Brücke (Lage am Luftbild; Fassade angenommen, kein Foto), BRDC-Clubhaus, National-Boxen, erfundene Tribüne im Innenfeld entfernt.
- Gebaut, nicht mit Foto verglichen: Museum, Escapade-Häuser, Porsche-Zentrum, Nebengebäude.
- Offen A: National-Boxen haben flache Garagenfotos statt Räume. Offen B: Podiumswand reicht geschlossen bis zum Boden (Foto: offen); Clubhaus zu gedrungen (etwa 3:1 statt 4:1), Wappen ist Platzhalter; rotes Band umfasst die Heckflosse hinten nicht.
- Klipp-Prüfung: viel Flimmern in den allgemeinen Tribünen, etwa 11 Büsche/Fahrzeuge stecken in einem hellen Bau (Stelle nicht gesucht).

## Shanghai
- Fertig, angesehen: Flügelbrücken und Türme (gleicher Blickwinkel wie Foto), Pavillons, Haupttribüne mit Treppengerüst, Lotusdächer, Tribünen Kurve 1 folgen dem Umriss ohne Versatz.
- Offen A: Stirnseite des Boxengebäudes sind weiße Kästen (gemeinsames Modell); Boden an den Türmen ist Gras statt Asphalt (keine Bodenkarte für Shanghai); Lotus-Tribüne hat geschlossene Schmalseite, der Grashang am Ende fehlt (Höhendaten nötig); Haupttribüne hinten mit durchgehenden Schrägen und Blechwand, im Foto offenes Skelett mit einzelnen Treppentürmen.
- Offen B: Schirme unten zu dunkel.

## Montréal
- Fertig, angesehen: Ufer, Seen, Seeweg und Innenstadt nach OSM, Biosphère im Wald, Casino mit lesbarem Schriftzug, goldener Pavillon, Jacques-Cartier-Brücke.
- Gebaut, nicht mit Foto verglichen: Pavillons Kanada/Tunesien, Straßenbrücken.
- Offen A: Habitat 67 wirkt noch wie geschlossene Stufenpyramiden, große Durchblicke fehlen; Casino-Vorbau als flacher Bau statt Terrassen mit Freitreppe; Hafenfront noch dünn bebaut.
- Offen B: Kugelgitter zu grob; Tribüne an der Schikane (etwa −500, −957) im Luftbild nicht zu sehen; helle Flecken im Rasen am Casino; Boxen stehen laut OSM auf der anderen Seite der Geraden. Innenstadt vom Fahrbahnniveau teils von Bäumen verdeckt.

## Suzuka
- Fertig, angesehen: Boxen-Obergeschoss, Anzeigeturm und Medienzentrum (Fotokamera), Haupttribüne mit Kanzel, Riesenrad, gebogene Tribünen am Luftbild ausgerichtet, ohne Dach und ohne Stufen; „Boden in Tribünen“ von 1,9 auf höchstens 0,4 m.
- Gebaut, nicht mit Foto verglichen: Hotel, Parkgebäude, Flügelmauern an der Kreuzung.
- Offen A: Sockel einzelner Hangtribünen zu hoch (G bei −816, −77 bis 3,9 m, Q bei −389, −250 3,2 m); Medienzentrum steht frei statt aus dem Boxengebäude zu wachsen, daneben schwarzer Balken und weißer Kasten; Tribünenende am Riesenrad zerfällt in Blöcke; Lücke am Maueranfang neben der Kreuzungsbrücke (nur von oben gesehen).
- Offen B: Sitze blau statt grau/weiß; Rückwände ohne Zugänge.

## Melbourne
- Fertig, angesehen: Skyline aus rund 410 OSM-Umrissen (gleicher Blickwinkel wie Foto), Seeufer geglättet, The Carousel als zweigeschossiger Glasbau.
- Gebaut, nicht mit Foto verglichen: übrige Parkgebäude.
- Offen A: Säulenpappeln am Ufer fehlen. Offen B: Skyline blasser als im Foto, Uferwiese gelbbraun, Lage von The Carousel im Bild weicht vom Foto ab, Boxengebäude nicht bearbeitet. Die Streckenlinie weicht örtlich um bis zu 40 m vom Luftbild ab.

## Interlagos
- Fertig, angesehen: Boxen mit Membrandach, Tribünen A–C (Stützen aus den Rängen entfernt), Torre mit Fototextur als Wandbild (eigenes Motiv), Veranstaltungshalle auf ebenem Platz, sieben Rohrtürme und fünf Wasserbehälter nach Luftbild; erfundene Tribünen in Auslaufzonen und Innenfeld entfernt.
- Offen A: Membran im Foto flacher und bis zur Terrasse heruntergezogen. Offen B: Stirnseiten der Logen als Kästen statt Balkone; Hintergrund am Ende der Geraden kahl; Pilz-Wasserturm weggelassen (Standort nicht gefunden).
- Annahmen: Platz unter der Halle eingeebnet (Drohnenbild flach, Geländemodell fällt dort 12 m); Gegengerade als zeitweise Tribüne, Foto vom Rennwochenende fehlt.
- Weiße Fläche bei (432, −400): war eine Baum-Bildtafel, kein Fehler.
