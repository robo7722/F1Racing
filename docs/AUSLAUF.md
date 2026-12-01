# Auslaufzonen und Absperrungen nach echtem Vorbild (v3.07)

Auftrag (01.12.2026): „Layout passt, die Auslaufzonen nicht. Bei Schikanen ist teilweise Geländer. Mit den echten Strecken vergleichen und Auslaufzonen und Geländer anpassen.“

## Befund (Analyse)

- **Geländer in Schikanen:** Ursache ist die Regel „Kurveninnenseite: Innenplanke folgt dem Randstein“ (Block `@mex:edge` in `buildTrack`).
  Sie gilt für **alle** Strecken außer Nordschleife, Monaco und Kartbahnen und zieht die innere Absperrung in Kurven mit weniger als 55 m Radius auf
  `HW + 2,2 m` an die Fahrbahn. In einer Schikane wechselt die Innenseite von Kurve zu Kurve, deshalb stehen dort auf **beiden** Seiten Planken direkt hinter dem Randstein.
  Die Regel war gegen durchscheinenden Rasen in Haarnadeln gedacht. Sie hob außerdem die Sehnen-Absperrung (`chordWall`, `CHORD_X`) wieder auf.
- **Auslaufzonen:** Sie entstanden nur aus einer Faustregel (`TH.runoff` × Krümmung, eine Belagsart je Strecke: `gravel`, `paved` oder `asphalt`).
  Echte Strecken mischen Asphalt-Auslauf und Kiesbett je Kurve. Breite und Lage stimmten oft nicht.
- `TRK.refFull` (Absperrungen aus Messdaten) ist im Code vorhanden, wird aber von keiner Strecke gesetzt. Melbourne und Monza liefen also ebenfalls über die Faustregel.

## Lösung

Für die permanenten Rennstrecken gibt es jetzt **gemessene Randdaten** `AUSLAUF.<schlüssel>` (in `index.html` zwischen `/*@auslauf:data{*/ … /*}@auslauf:data*/`).
Sie enthalten je 5 m Streckenlänge und Seite:

| Feld | Bedeutung (Meter ab Fahrbahnrand) |
|---|---|
| `al` / `ar` | Ende des Asphalt-Auslaufs (0 = nur Randstein bzw. 1,2-m-Saum) |
| `kl0`, `kl1` / `kr0`, `kr1` | Kiesbett von … bis (0 = kein Kies) |
| `wl` / `wr` | Absperrung (0 = Wert der Faustregel behalten) |

Kodierung: ein Zeichen je Wert, Meter = Zeichencode − 40 (ab `]` − 41, der Backslash ist ausgelassen).

So wirkt das im Spiel (`buildTrack`):
1. **Absperrung** (nach allen streckeneigenen `@…:edge`-Blöcken): `WL/WR = HW + wl/wr`, danach dieselben Schutzschritte wie bisher.
   Kein Hineinragen in andere Streckenäste, schräger Übergang (höchstens 0,5 m je Abschnitt), Glättung, gefaltete Innenplanken weglassen.
   Handgebaute Schikanen-Ausläufe (`PAVEZ`/`POCK`: Monzas Rettifilo, Spas Bus-Stop) bleiben unverändert.
2. **Flächen** (`AUS.aL/aR`, `AUS.k0L/k1L`, `AUS.k0R/k1R`): eigener Zeichenzweig vor den `runoffKind`-Zweigen.
   Gezeichnet werden Asphalt-Auslauf (bzw. Theme-Farbe `runoffCol`), Kiesbett und eine blaue Linie nur auf großen Asphaltflächen. Dazwischen liegt der Füllstreifen: Gras, auf Wüstenstrecken (`ground: 'sand'`) Sand.
3. **Fahrphysik** `surface()`: Asphalt-Auslauf → `runoff`, Kiesbett → `gravel`, sonst `grass`.

Strecken ohne Daten (Stadtkurse, Nordschleife, Monaco, Kartbahnen) laufen unverändert über die alten Regeln.

## Glättung (Rückmeldung 01.12.2026: „keine harten Kanten bei den Absperrungen, flüssige Übergänge, aber abgehackt zwischen Kies/Gras“)

- **Absperrung:** keine Sprünge und Knicke. In `profil.py` Gauß-Glättung (σ ≈ 12 m) und höchstens 1 m Abstandsänderung je 5 m, danach noch einmal weich gerundet.
  Im Spiel wird die Neigung auf 0,35 m je Abschnitt (≈ 10°) begrenzt, dann dreifach gemittelt (≈ Gauß). Die Planke läuft so in ruhigen Bögen.
  Erst danach kommt der Abstand zu anderen Streckenästen, damit die Glättung nie in einen Nachbarast schiebt.
  Wo keine Messung vorliegt, wird der Rückfallwert (Faustregel) in die Glättung einbezogen. Daten und Faustregel gehen so ohne Sprung ineinander über.
- **Flächen:** Kies, Asphalt und Gras sind getrennte Flächen mit **harter** Grenze, ohne Überblendung. Nur ihre Umrisse sind geglättet (Gauß σ ≈ 7–8 m).
  Kiesbetten laufen an den Enden schräg aus, statt in 5-m-Treppen abzubrechen.

## Korrekturen aus der Bildprüfung

`tools/auslauf/korrekturen/<k>.json`: Liste von Korrekturen, die `profil.py` vor dem Glätten anwendet.
Felder: `seite` (`L`, `R`, `LR`), `von`/`bis` (Streckenmeter), `asphalt_bis`, `kies_von`, `kies_bis`, `wand` (Meter ab Fahrbahnrand; `null` = unverändert, `0` = keine Fläche).
Entstanden sind sie aus einer Bildprüfung: `pruefbilder.py` erzeugt je 400 m ein Bildpaar (links das echte Luftbild, rechts das Ergebnis).
Ein Prüfer je Strecke schlug Korrekturen vor, ein unabhängiger Gegenprüfer musste jede bestätigen. Übernommen wurden nur bestätigte Korrekturen.

## Werkzeuge (`tools/auslauf/`)

| Skript | Zweck |
|---|---|
| `osm_holen.py` | OSM-Daten je Strecke holen (Rennstrecke, Absperrungen, Kiesflächen). Server `maps.mail.ru` (overpass-api.de ist aus der Cloud nicht erreichbar). → `osm/<k>.json` |
| `export.js` | Spiel im Headless-Chromium bauen und den Streckenrand exportieren (`window.__edge()`): Mittellinie, `HW`, `WL/WR`, Kies … |
| `abgleich.py` | Spiel-Mittellinie per ICP auf die OSM-Rennstrecke legen (Passung Median ≈ 1 m). Dazu Absperrungen und Kies aus OSM je Station messen. → `mess/<k>.json`, `--bild` zeichnet einen Vergleich |
| `luftbild.py` | Luftbild (Esri World Imagery, Kachel-Zwischenspeicher außerhalb des Repos) mit Spielrand überlagern. Rot = Absperrung im Spiel, gelb = Kies im Spiel |
| `erkennen.py` | Luftbild-Querschnitte je 5 m klassifizieren: Asphalt, Kies/Erde, Gras, Bäume, Sonstiges. → `mess/<k>_lb.json`, `--bild` zeigt die Klassen |
| `profil.py` | Auslaufprofil ableiten: zusammenhängende Asphalt-/Kieszone ab Randstein, OSM-Kies hat Vorrang, Absperrung am Zonenende, sonst Faustregel (aber nie in Bäume, in engen Kurven nicht dicht am Randstein). Ausgabe als JS, `--bild` zeigt neu (grün) gegen alt (rot) mit blauen Asphalt- und gelben Kiesflächen |
| `pruefbilder.py` | Bildpaare je 400 m für die Prüfung (echt / Ergebnis, Metermarken alle 50 m, L/R) |
| `einbauen.py` | JS-Daten in `index.html` eintragen |
| `sonde.js` | Draufsichten aus dem Spiel (Headless-Chromium, Linux) |

Ablauf für eine Strecke `k` (Zwischenstände im Scratchpad, nicht im Repo):

```bash
python3 tools/auslauf/osm_holen.py k
node tools/auslauf/export.js /tmp/vorher k
python3 tools/auslauf/abgleich.py /tmp/vorher k
python3 tools/auslauf/erkennen.py /tmp/vorher k
python3 tools/auslauf/profil.py /tmp/vorher k --js /tmp/auslauf.js --bild /tmp/bilder
python3 tools/auslauf/einbauen.py /tmp/auslauf.js
```

**Wichtig:** `export.js` muss den Stand **ohne** `AUSLAUF`-Daten exportieren, denn die Faustregel-Werte sind die Rückfallwerte (`w = 0`).
Dafür vorher `AUSLAUF` leeren oder einen älteren Stand verwenden.

## Grenzen

- Die Farberkennung kennt keine Jahreszeiten: trockenes Gras (Monza im Sommer) kann als Kies/Erde durchgehen. Sie wirkt nur auf Flächen, die zusammenhängend am Randstein beginnen.
- Absperrungen sind im Luftbild kaum zu sehen. Sie stehen dort, wo der Auslauf endet (Gras, Bäume, Bauten). Ohne klare Grenze (Gras bis weit hinaus) gilt der Wert der Faustregel.
- Wüstenstrecken: Wüstensand sieht aus wie Kies. Die Fläche hinter dem Asphalt-Auslauf wird dort als Kies gezeichnet und gefahren.
