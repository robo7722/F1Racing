# Silverstone: Punktliste und Funde (Stand 24.12.2026)

Ablauf wie Spielberg, Schritte 1 bis 4. Kritiker Runde 1 am 24.12. durchgefallen, alle 12 Funde danach behoben und am Bild geprüft: vorerst fertig (Stand Spielberg). „Geprüft“ heißt: Bild aus einer Spielkamera vergrößert angesehen, neben einem Foto, soweit eines vorlag.

Fotos nur zum Vergleich benutzt, nicht im Repository: Tribünen National Pits, Woodcote und Copse, Clubhaus, The Wing. Luftbild: Ursprung 52.06831 / -1.02331.

## Sichtmessung (`qc/sicht.js`)
Alle Bauten sind beim Fahren zu sehen. Größter Sehwinkel: Reihe Woodcote 57°, National-Boxen Süd 67°, Nord 63°, Hotel 58°, Podium 25°, Clubhaus 21°. Die Rückseiten der National-Boxen bleiben schlicht.

## Punktliste
- [x] Boden: Asphalt bis 6 m vor das Kiesbett, Licht neutral statt bläulich, Kies und Wiese aus den gemeinsamen Bausteinen
- [x] Randsteine: schwarz-weiß, dahinter grüner Lackstreifen, der mit dem Randstein endet
- [x] The Wing: Karowand mit größeren Feldern, unter dem Podium offen mit Stützen und Rücksprung, Zielflaggenwand, Garagen mit Tiefe
- [x] Reihe zwischen Clubhaus und National-Boxen: Ziegel-Erdgeschoss, Galerie, rotes Band, Kanzel auf zwei Säulen; dahinter Bau mit drei Geschossen
- [x] Clubhaus: Brüstungsbänder, Wappen, Schrift. Verhältnis Breite zu Höhe am Foto und am Modell 3,6
- [x] National-Boxen: Räume mit Boden, Decke, Licht, Werkbank und Rückwand, jedes dritte Tor geschlossen; Räume auch hinter der Schrägverglasung
- [x] Tribünen: blaue Sitze, National Pits grün; Einzelpersonen (29.837)
- [x] Hintergrund und Bäume: 24 Blicke rund um die Strecke, nichts kahl oder abgeschnitten
- [x] Bremszonen: acht Blicke, Spuren nur auf der Ideallinie
- [x] Banden und Tafeln: keine Tafel mehr in den National-Boxen
- [x] Texturen (`tex.js`): keine einfarbige Fläche ohne Struktur; gezeichnet sind nur die vereinbarten Ausnahmen (Randsteine, Werbeplanen, Reifenspuren aus eigener Textur)

## Funde
- [x] A National-Boxen mit flachen Garagenfotos
- [x] A Podiumswand unten geschlossen
- [x] B Büsche in einem hellen Bau: Fehlalarm der Klipp-Prüfung. Eigene Messung gegen alle Wände: einer berührte eine Halle an Becketts und ist entfernt, danach 0 von 608 Büschen und 0 von 6195 Bäumen
- [x] B Flimmern der Tribünen: Dachstützen lagen 2 cm hinter der Rückwand, jetzt 10 cm (alle Strecken); Sockel benachbarter Blöcke überlappen kaum noch
- [x] B Rotes Band zu breit
- [x] B Clubhaus-Proportion: nachgemessen, war richtig
- [x] (24.12.) Streckenlinie, Wände, Tribünen, Hallen und alle Bodenflächen nach Luftbild vom 18.06.2025 neu vermessen
- [x] (24.12.) Mauern liefen an sechs Stellen schräg durch Kies und Wiese (m 410, 680, 1196, 1755, 3068, 5306)
- [x] (24.12.) Startaufstellung links: Wiese zwischen Lack und Kies war falsch, jetzt Asphalt; grüner Streifen 3 statt 10 m; Boxeneinfahrt als glatte Fläche; graue Kartenflecken weg
- [x] (24.12.) Schriftzug SILVERSTONE am Wing ergänzt; Werbetafel aus der Boxengasse entfernt; Zelt und Gerüsttribüne an Copse entfernt (im Luftbild nicht vorhanden)
- [x] (24.12.) Bäume wie Kugeln auf Stielen: Hecken und Unterholz ergänzt (3.562 Sträucher, `__silHolz`); weit hinten in Blick f22 noch einzelne freie Stämme
- [x] (24.12.) `splitter.js`: 16 Meldungen waren Fehlalarme (Vielecknetze), Skript berichtigt, jetzt 0

- [x] (24.12.) Büsche steckten in den Wänden der National-Boxen, am Wing und bei Stowe: dort entfernt; `klippf` jetzt 17 Meldungen, alle angesehen

## Offen
- [ ] Gelände ist eben gebaut, in echt rund 11 m Höhenunterschied
- [x] Kritikerlauf (Runde 1, Funde unten)
- [ ] Kleine Reste 24.12.: `klippf` 12 und `klippd` 11 bekannte Meldungen (Flaggenfarben 3 cm übereinander, Stoßflächen); winziger grüner Zipfel an der Kiesspitze m 5449; Zaunzacke m 5357 bis 5400; Teich fehlt; Kartenhaus links m 2500 und 2800 ohne Foto
- [ ] `klippd.js` meldet noch 10 Stellen: Innenflächen, Dachflächen von oben und drei Fehlalarme „steckt in“; Fahne am Clubhaus (2,8 cm Abstand der Farben, 25 m hoch) nicht aus der Nähe geprüft
- [ ] Wiese im Spiel grüner als auf dem Foto aus dem trockenen Sommer (oversteer48, Copse); so gelassen
- [ ] Hotel, Porsche Centre, UTC und Escapade-Häuser nur aus Fahrersicht angesehen, nicht neben einem Foto

## Kritiker Runde 1 (24.12.2026): durchgefallen
- [x] A1 The Wing: Dachspitze stumpfe Haube mit olivbeiger Füllfläche (m01, m15), im Foto schlanke, scharfe, aufragende Spitze, innen hell weißgrau → Dachblatt neu mit scharfer Spitze, innen hell
- [x] A2 Tribüne National: Foto grüne Sitze, grüne Brüstung, offenes Stahlgerüst, schlanke Stützen vorn; Spiel blau, graue Wand (m08) → offenes Stahlgerüst, grüne Sitze und Blende (m 2548 bis 2596 links; Mappenblick m08 zeigte vorher Woodcote)
- [x] A3 Auslauf vor der National-Tribüne: Foto breites Kiesbett (Standort des Fotos erst klären), Wiesenkante gewellt → war der falsche Bildstandort; Kiesbett vor der Tribüne sitzt
- [x] A4 Wiesenkanten wie ausgeschnitten: Stowe (m13), Vale (m14), kein Saum → Flächenumrisse geglättet, Woodcote, Copse, Vale, Stowe am Luftbild neu eingemessen, schmaler grüner Saum
- [x] A5 Brücke vor The Wing: Unterseite schwarz, linke Kante gestrichelt (m16) → helle Untersicht
- [x] B6 Fassade am Schriftzug: Fachwerk fehlt, Schriftzug blassgrau (m16) → Fachwerk, blaue Folie, weißer Schriftzug, Wappen
- [x] B7 Karierte Podiumswand: Felder zu groß, wirkt wie dünne Platte (m01) → Felder kleiner
- [x] B8 Clubhaus: Terrasse leer, keine Balkone, Zeltdach ohne Zeichnung (m09) → 358 Gäste auf Terrasse, Balkonen und Vorplatz, Streben und Nähte im Zeltdach, Wappen über den Segeln
- [x] B9 Grüne Farbflächen halb durchsichtig (m04), gelbgrüne Linie am Startband (m01) → automatischer Grünstreifen entfernt
- [x] B10 dünne gelbgrüne Linie im Asphalt (m14) → gleiche Ursache wie B9; Grasschlitz hinter Randsteinen mit Asphaltband geschlossen
- [x] B11 Rasen zu gleichmäßig, keine Mähstreifen und trockenen Stellen (m15, m07) → trockene Stellen (`dryGrass` .42); Mähbahnen zeigt das Luftbild nicht
- [x] C12 Startplätze: orange Markierungen fehlen (m01) → orange Linien ergänzt
