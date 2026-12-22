# Arbeitsstand (wird nach jedem Teilschritt aktualisiert)

**Nach einem Komprimieren zuerst lesen:** diese Datei, dann `OFFENE-PUNKTE.md`, `CHAT-NOTIZEN.md`, `WAHRZEICHEN.md`.

## Gerade in Arbeit (22.12.2026, abends)
- Landschaft natürlich machen mit echtem Relief: `relief.json` (`fern` = Berge bis 14 km, `nah` = Gelände an der Strecke), `fernRelief()`, `nahDem()`. `fern`: bcn bra cota hun mad mex monza mtl rbr sil spa suz zan; `nah`: bcn hun spa zan. Der mitwandernde Waldstreifen entfällt dort. Angesehen und gut: rbr, spa, bcn, bra. Noch ansehen: hun suz mex mad cota zan monza sil mtl. Baku, Las Vegas, Melbourne: keine Kartendatei für `relief.py` im Scratchpad. Schwarze Kästen (ungültige Lichtwerte im Leuchteffekt) behoben.
- ElevenLabs nimmt seit 22.12. abends wieder Bestellungen an (Yas-Glas läuft, 82 Credits). Kommt das Bild an, die übrigen aus `tools/texturen/bestellungen.json` nachbestellen.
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
