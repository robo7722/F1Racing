# Arbeitsstand (wird nach jedem Teilschritt aktualisiert)

**Nach einem Komprimieren zuerst lesen:** diese Datei, dann `OFFENE-PUNKTE.md`, `CHAT-NOTIZEN.md`, `WAHRZEICHEN.md`.

## Gerade in Arbeit (22.12.2026, abends)
- Landschaft natürlich machen mit echtem Relief (`relief.json`, `fernRelief()`, `nahDem()`, `nahPassend()` gleicht das Raster großräumig an die Fahrbahn an). Angesehen und gut: rbr, bcn, bra, hun, zan, monza, sil, mad, suz, mex. Offen: Spa (Streckenprofil weicht stellenweise 34,7 m vom Höhenmodell ab, Messung `profvgl.js`), Austin mit neuem Boden ansehen, Montreal ansehen; Baku, Las Vegas, Melbourne ohne Kartendatei.
- Trockenes Gras in Weltkoordinaten statt eingebrannter Flecken (`TH.dryGrass` = Anteil 0–1), kein Karomuster mehr.
- Laub und Kiefern: `tools/baum/feiner.py` setzt aus den eigenen Aufnahmen feinere Büschel zusammen (Originale: Commit vor „Laub und Kiefern“).
- Yas-Hotel: `textures/yasglas.jpg` eingebaut. Kritiker 22.12. 20:15: DURCHGEFALLEN. Fotos in Scratchpad/kritik_foto_yas (am wichtigsten ov_7a6bfde5, ov_1e5e8b26, ov_ba11c119, wp_Rob_Alter, wp_Sunset). Zu bauen: (1) Brückenfenster = lange waagerechte, symmetrische Ellipse mit senkrechten Sprossen, Unterkante fast gerade, kurze weiße Pfeiler; (2) Röhre läuft glatt und breiter werdend in die Fassade, Keil/weißes Dreieck weg; (3) Hülle in der Dämmerung blau-violett mit LED-Punkten an den Knoten; (4) langer Flügel auf weißem Sockel mit auskragendem Vordach und warm beleuchteter Restaurantfront; (5) kleiner Flügel steht direkt im Hafenbecken; B: Hülle endet ein Geschoss über dem Boden, wenige lange unregelmäßige Schrägstützen, Trennscheiben durchsichtiger, Flimmern an Geschosskanten. Umbau nach diesen Fotos eingebaut (Brücke, Ellipsenfenster, LED, Sockel mit Restaurant, Stützen) und Hafenbecken nach der echten Kaikante (`marinaP`, `hafenTief`) auf die richtige Seite gelegt; Bilder prüfen (Skript naht.js: e0–e8), dann erneut zum Kritiker.
- ElevenLabs: nimmt nur mit Aussetzern an. Yas-Glas kam an; Monaco, Hochhäuser, Singapur, Baku, Las Vegas, Banden wurden abgelehnt. Immer erst EIN Bild versuchen (Texte: `tools/texturen/bestellungen.json`).
- ElevenLabs: alle hängenden Bilder sind abgebrochen (19:50 Uhr); Neubestellung am Abend abgelehnt (Datenbankfehler bei ElevenLabs, nichts berechnet); regelmäßig erneut versuchen.

## Zuletzt fertig
- Las Vegas: Hoteltürme als Bauteile (`RIP`, `rippe()`), 117.000 Dreiecke; angesehen, wirkt nah am Foto, Kritiker steht aus.
- Wege mit weichem Rand auf sechs Strecken.
- Boxengasse: Bauten folgen dem Gefälle ohne Stufen (`boxenZone`, `elevStetig` in `applyElevation`), gilt für alle Strecken außer Monaco. In Spa angesehen; auf den übrigen Strecken noch ansehen.
- Standardboxen mit Lounge-Geschoss (`boxOben`): Spa, Red Bull Ring, Las Vegas (zwei Geschosse).
- Umgebung nach OpenStreetMap (`umfeld.json`, Werkzeuge in `tools/gelaende`): Red Bull Ring, Spa, Monza, Ungarn, Barcelona, Zandvoort.
- Red Bull Ring: Tribüne Mitte, Bulle, echtes Gelände und Höhenprofil.
- Nürburg, Kaiser-Wilhelm-Turm, fotografierte Waldränder an der Nordschleife (Kritiker steht aus).

## ElevenLabs
Störung seit dem Nachmittag des 22.12. Arbeitsfläche `tZOP7Ehg6tgewoQphfCV`, Testfläche `6qwrW3M8QjHbZX6inKgU`. Verbraucht 914 von 121.659 Credits.
| Bild | Kennung | Stand |
|---|---|---|
| Monaco-Fassaden | uP7EBaMCptZ50h5qELeI | fehlgeschlagen, neu bestellen, wenn der Dienst läuft |
| Yas-Glas (2 Fassungen) | eenJkO4Dblg8CEvaGR0j, LnsjOinpTFq2EnLWm8gt | hängt; Ziel `textures/yasglas.jpg` (1024: Brückenfenster, Hotelfassade, Glasscheibe, weiße Schale) |
| Hochhäuser Nacht | 9Y8tXFb2oIzY76dVZs7R | hängt |
| Singapur | e52B8ON56PgMwRXOo1fX | hängt |
| Baku | iKzFxzal2cfuJEek1vuS | hängt |
| Werbebanden | LRmpV9XIAwM7FSII8azA | hängt |
| Las-Vegas-Hotels | pRpAsb0rl0HNiwPJLl1Z (Testfläche) | hängt |

## Bots (eigene Arbeitskopien, Branches wahrzeichen-A/B/C)
A Singapur, Monaco, Baku · B Bahrain, Dschidda, Katar, Miami, Austin, Mexiko, Madrid · C Silverstone, Shanghai, Montréal, Suzuka, Melbourne, Interlagos. Bei Fertigmeldung: selbst gegen Fotos prüfen, dann zusammenführen.

## Neue Dateien für die Liste in sw.js
bulle.bin, umfeld.json, relief.json, lenkrad.bin, textures/*.jpg des Umbaus, später yasglas.jpg und wz_*.jpg der Bots.
