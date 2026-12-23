# Übergabe Monaco, Singapur, Baku (Bot A, 23.12.2026)

Kritiker: Keine der drei Strecken hat bestanden. Letzte Runden: Monaco und Singapur 22.12. (alle Bilder durchgefallen), Baku 22.12. spät (alle durchgefallen). Seitdem wurde viel umgebaut, aber nicht neu geprüft.

## Monaco
**Fertig und am Bild angesehen**
- Hang: 1769 echte OSM-Häuser statt Zufallsklötzen, Grün dazwischen; Häuser an der Strecke in wärmeren Farben
- Hafen: Stege, Mole und Quai Antoine Ier nach Luftbild vermessen, neue Bootsmodelle, dunkleres Wasser
- Rocher zur Hafenseite bewaldet, langer Bau und Restaurant an der Rascasse
- Yacht Club auf niedrigem Kai, Schwimmbad an der echten Stelle, Casino-Terrasse, Hôtel de Paris mit Fotofassade und Wintergarten
- Stützmauer Boulevard Louis II stufenlos, Platanenreihe an der Zielgeraden, Quai durchgehend gepflastert
- Tribüne K offen mit Gerüst; elf erfundene Tribünen entfernt

**Gebaut, aber nicht geprüft**
- Klipp-Prüfung am Endstand fehlt (Lauf abgebrochen). Letzter gültiger Lauf von 03:36 Uhr, vor Booten, Rocherwald und Quai: 36 Funde, überwiegend gemeinsame Boxen und Tribünen; eigene: einzelne Bäume an Hauswänden, Nordende der Tribüne K 2,6 m über dem Boden (danach Quai verlängert, nicht nachgemessen)
- Bergfarbe: Felsanteil in `mcMountains` erhöht (gemeinsame Funktion, nur Monaco)

**Offen**
- Casino: Figuren und Stuck vereinfacht, Vordach zu dünn, Platz leer
- Hôtel de Paris: Rundtürme glatt, nur zwei Kuppeln, Platz leer
- Fairmont: Vorfahrt fehlt weitgehend, Fassade ein gleichmäßiges Raster
- Palast: Portal ohne Wappen
- Kronen des Rocherwalds aus der Nähe (Rascasse) grob und dunkel

Prüfmappe: `scratchpad/pruef_monaco` (10 Fotos `foto_*`, Spielbilder `spiel_*`; `spiel_strecke_*`, Schwimmbad, Tribüne K, Rascasse und Luftbild ohne Foto). Blickwinkel nur beim Casino berechnet, sonst ungefähr. Bis auf Rascasse und Sainte-Dévote vom Stand 568b3b6, danach kam nur das Quaipflaster dazu.

## Singapur
**Fertig und am Bild angesehen**
- Himmel, Licht und Asphalt nach den Nachtfotos n0/n1; offene Tribünen mit türkisen Sitzen
- Nachtfassaden der Hochhäuser, Marina Bay Sands, Hochstraße (OSM-Achse), Ufer ausgerundet, Grünflächen
- Umgebung aus OSM, Stadtgenerator im Kartengebiet aus

**Gebaut, aber nicht angesehen**
- helle Fassaden der niedrigen fernen Häuser, zwei Bauten auf der Promenade entfernt

**Offen**
- Esplanade: Kuppeln wirken als geschlossene Schale statt Glasnetz mit warmem Licht
- ArtScience Museum: Fuß und Eingang vereinfacht; The Shoppes: flache Glasfront
- Flächen am Boxengelände und am Flyer kahl; City Hall gleichmäßig hell
- Dreiecke über dem Richtwert (rund 700.000 bis 765.000 statt 594.000 vorher), Netze weniger (rund 410 statt 513)
- Klipp 03:24 Uhr: 83 Funde, 62 davon Flimmern am gemeinsamen Boxengebäude

## Baku
**Fertig und am Bild angesehen**
- Stadtboden aus OSM (`boden.bin`, Eintrag `baku`), Hügel aus Höhendaten, 826 ferne OSM-Häuser, Generator im Kartengebiet aus
- Stadtmauer mit Fotostein, Regierungsgebäude mit gepflastertem Platz, Flame Towers

**Gebaut, aber nicht angesehen**
- Doppeltor: Türme von der Bande weggerückt, Flimmern im Torbogen, Farbton
- zwei weitere Werbetafeln aus Häusern freigestellt

**Offen**
- Regierungsgebäude: Fotofelder der Kopfbauten heben sich von den glatten Wänden ab
- Flame Towers: Glasteilung verwaschen, Hang darunter dünn bebaut
- Jungfrauenturm: von der Strecke verdeckt, Sitz im Gelände nicht nachgewiesen
- Klipp 03:29 Uhr: 99 Funde, 72 davon am gemeinsamen Boxengebäude; eigene: einzelne Büsche an Hauswänden

## Arbeitsweise
- Quellen der drei Strecken: `tools/wahrzeichen/quellen`, Zusammenbau `bau.py` (führt mit dem gemeinsamen Stand zusammen; nach jedem Merge zuerst `bau.py s`). Direkte Änderungen an diesen Blöcken in `index.html` gehen beim nächsten Zusammenbau verloren.
- ElevenLabs: von Bot A nichts erzeugt.
