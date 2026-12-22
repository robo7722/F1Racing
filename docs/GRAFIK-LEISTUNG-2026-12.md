# Grafik und Leistung: Bestandsaufnahme, Einsparungen v3.10, Entwürfe (22.12.2026)

Auftrag: „Schau dir das Spiel an, ich würde gerne Leistung einsparen und gleichzeitig die grafische Qualität deutlich verbessern
(ob durch Texturen oder Effekte/Shader).“ Stand vorher: v3.09.

Diese Notiz hält fest, **was gemessen wurde**, **was gefunden wurde**, **was in v3.10 eingebaut ist** (nur Unsichtbares) und
**welche sichtbaren Verbesserungen als Entwurf zur Abnahme vorliegen** (noch nicht eingebaut – Regel aus `CLAUDE.md`).
Siehe auch [[LEISTUNG-ANLEITUNG]], [[LEISTUNG-IPHONE]], [[LEISTUNG-BELEUCHTUNG-FEST]], [[IDEE-GODOT]].

**Wichtig zur Einordnung:** Gemessen wurde im Testbrowser (Software-Grafik, kein Handy). Verlässlich sind dort Zeichenaufrufe,
Dreiecke, Puffer-/Texturgrößen, Shader-Zahl und Pixelvergleiche. **Millisekunden und Bilder je Sekunde auf dem Handy wurden nicht
gemessen** – dafür gibt es die neuen Schritte im Lasttest des Debug-Menüs (Abschnitt 6).


## 0. Zuerst lesen: Fazit der Sitzung (22.12.2026)

> **Vorgabe des Nutzers: Für diese Aufgabe (Grafik/Leistung am F1-Spiel) nie wieder mit Claude Fable 5.2 arbeiten.**
> Anlass: zwei volle 5-Stunden-Kontingente verbraucht, nichts davon im Spiel angekommen, Entwürfe ohne erkennbaren Unterschied.
> Urteil des Nutzers: „komplette Zeitverschwendung“.

**Stand:** Das Spiel ist unverändert v3.09. Nichts aus dieser Sitzung ist eingebaut.

**Was brauchbar ist:** `docs/grafik/welle1-zwischenstand/zusammen-4-pakete.patch` (Puffer, Speicher, Autos, Strecke; passt auf v3.09:
`git apply <Datei>`). Danach in Monza und Singapur einmal gelaufen, ohne Seiten- oder Shader-Fehler. Gemessen gegen v3.09:

| | v3.09 | mit Patch |
|---|---|---|
| Zeichenaufrufe Monza (6 Ansichten) | 120–226 | 106–203 (je Ansicht −14 bis −26, etwa 8–12 %) |
| Zeichenaufrufe Singapur (3 Ansichten) | 192–260 | 180–249 (−8 bis −12, etwa 4–6 %) |
| Dreiecke gesamt | 324–612 Tsd. | 300–593 Tsd. (−1 bis −8 %) |
| Dreiecke Schattenkarte, Außenansichten | 53–55 Tsd. | 28–31 Tsd. (−44 bis −47 %) |

Kein Unterschied im Aussehen aufgefallen (Sichtvergleich von drei Ansichten). **Nicht** pixelgleich nachgewiesen: Bäume und Häuser
standen in den Vergleichsläufen anders. Bildrate auf dem Handy: nie gemessen, ein spürbarer Gewinn ist nicht belegt.

**Vor einem Einbau noch offen:** Kart (Genk), Regen (Spa) und Streckenwechsel (Freigabe von Texturen, größtes Risiko). Der Kurztest
dazu wurde abgebrochen, es gibt kein Ergebnis. Danach `VERSION` und `CACHE` in `sw.js` erhöhen.

**Nicht verwenden:** `cpu.patch` (überschneidet sich mit den anderen, ungeprüft) und die Entwürfe E1–E4 (dem Nutzer zu unauffällig;
nur auf dem Branch `claude/trusting-heisenberg-y9iua3` hinter `GX`).

**Für den nächsten Anlauf:** einen Punkt nach dem anderen, ohne Agenten-Schwarm, kurze Tests. Bei der Grafik nur große, sofort
sichtbare Dinge: Bäume/Laub, Zuschauer, Fassaden, Lack und Reifen, Asphalt (Kennungen im Anhang).
Abschnitt 4 unten beschreibt den Stand davor; die Umsetzer wurden gestoppt und lieferten keine Abschlussberichte.

---

## 1. Vorgehen

1. Bestandsaufnahme im echten Spiel: 12 + 9 Läufe (Tag, Nacht, Regen, Handy-Nachbildung, „Schnell“/„Schön“/„Ultra“, Kart) mit dem
   neuen Werkzeug `tools/grafik/aufnahme.js` (Bilder und Messwerte in einem Lauf).
2. Code-Analyse: 9 Leser, je ein Teilbereich von `index.html` plus die Notizen. Ergebnis: 92 Befunde zur Leistung, 68 zur Optik,
   jeweils mit Fundstelle. Rohdaten: `docs/grafik/befunde-2026-12-22.json`, Übersicht im Anhang.
   Die geplante Gegenprüfung aller Befunde ist am Nutzungslimit gescheitert; stattdessen wurde jeder **umgesetzte** Befund vom
   Umsetzer am Code nachgeprüft und per Pixelvergleich nachgewiesen. Die übrigen Befunde gelten als **nicht gegengeprüft**.
3. Runde 1 (v3.10): unsichtbare Einsparungen, in fünf getrennten Arbeitskopien umgesetzt, je Änderung Vorher/Nachher-Nachweis.
4. Entwürfe für sichtbare Verbesserungen: im Spiel hinter dem Schalter `GX` (Normalbetrieb: alles aus), Bilder zur Abnahme.

---

## 2. Bestandsaufnahme v3.09 (Messwerte)

Fenster 1280×720, volles Feld, KI fährt. Aufrufe = Zeichenaufrufe je Bild.

| Szene | Zeichenpuffer | Aufrufe Verfolger / Helm / TV / Standbild | Dreiecke (Tsd.) | Schattenkarte (Aufrufe) | Shader | Texturen der Szene (geschätzt) |
|---|---|---|---|---|---|---|
| Monza, „Schön“ | 1280×720, 4× MSAA | 185 / 172 / 228 / 176–204 | 516–578 | 11–14 | 116 | 107 · 197 MB |
| Monza, Handy-Nachbildung | 1562×703 (1,1 MP), 2× MSAA | 188 / 166 / – / 188 | 510–529 | 10–14 | 113 | 107 · 153 MB |
| Monza, „Ultra“ | 1280×720, 4× MSAA + GTAO | 335 / 294 / – / 342 | 1135–1272 | 24–32 | 120 | 107 · 197 MB |
| Monza, „Schnell“ | 1280×720, ohne Composer | 130 / 118 | 327–366 | 0 | 100 | 104 · 196 MB |
| Silverstone | wie Monza | 203 / 182 / – / 176–212 | 499–564 | 12–15 | 113 | 99 · 196 MB |
| Spa trocken | wie Monza | 241 / 207 / – / 210–223 | 689–783 | 10–14 | 114 | 102 · 229 MB |
| Spa, starker Regen | wie Monza | 238 / 204 / – / 229 | 665–727 | 10–13 | 116 | 102 · 229 MB |
| Monaco | wie Monza | 240 / 304 / – / 232–277 | 628–766 | 12–15 | 111 | 120 · 265 MB |
| Singapur (Nacht) | wie Monza | 333 / 219 / – / 254 | 561–621 | 12–21 | 110 | 144 · **462 MB** |
| Las Vegas (Nacht) | wie Monza | 357 / 260 / – / 277 | 490–621 | 14–15 | 118 | 160 · **445 MB** |
| Bahrain | wie Monza | 186 / – / – / 207 | 618–659 | 15 | 100 | 93 · 175 MB |
| Zandvoort | wie Monza | 188 / – / – / 183 | 600–641 | 15–19 | 98 | 102 · 219 MB |
| Genk (Kart) | wie Monza | 194 / 221 | 461–646 | **48–72** | 80 | 73 · 80 MB |

Auffällig:

- **Texturspeicher der Stadtstrecken** (Singapur 462 MB, Las Vegas 445 MB): je Fassadentyp drei 1024²-Leinwände (Farbe, Leuchten,
  Relief) mit Mipmaps = 16 MB; Singapur legt 19 Fassadenmaterialien an.
- **Nicht in der Texturliste, aber im Grafikspeicher:** gebackene Schatten (RGBA8 statt des gewollten RG8 – three.js r160 verwirft
  die Angabe; je Strecke rund 100–290 MB gerechnet), Himmel-Würfel mit zwölf ungenutzten Tiefenpuffern (28 MB Handy / 50 MB Desktop),
  MSAA-Puffer der Baum-Tafeln, die nach dem Backen liegen bleiben (rund 75–195 MB gerechnet), alle 26 Lackierungen beider Klassen
  (Desktop rund 480 MB, Handy rund 136 MB gerechnet).
- **Kart-Schattenkarte** mit 48–72 Aufrufen (Karts haben keine Schattenfigur wie F1/F2).
- **„Ultra“** verdoppelt in Monza Aufrufe und Dreiecke (der GTAO-Vorlauf zeichnet Szene und Schattenkarte ein zweites Mal).
- Der Roadster-Lackbogen `MX5.png` (2048², 21 MB) liegt in jeder F1-Rennszene.

Seheindruck (Standbilder ohne Tempo-Unschärfe, `docs/bilder/grafik/bestand_*.jpg`):

- Tagbilder wirken flach: Sonne und Schatten liegen nah beieinander (die Sonne liefert nur 41–49 % des Lichts auf einer
  waagerechten Fläche, Schatten haben 51–59 % der Sonnenhelligkeit; draußen sind es 25–30 %). Nachtbilder wirken deutlich knackiger.
- In Helm- und TV-Kamera bekommt das eigene Auto **kein** Sonnen- und Himmelslicht (Auto-Durchgang auf Ebene 6, Lichter auf Ebene 0):
  flache weiße Handschuhe, schwarze Wanne, keine Glanzlichter.
- Die Kantenglättung der Laub-, Halm- und Zaunkanten wirkt nicht (`alphaToCoverage` ist gesetzt, in three.js r160 aber wirkungslos).
- Die Autos stehen ohne Kontaktschatten auf der Fahrbahn (der Echtzeitschatten setzt erst ~10 cm über dem Boden an und fehlt im
  Baumschatten, nachts und im Regen).
- Fahrbahn: gleichmäßige dunkle Fläche über 30–45 % des Bildes, kein Glanz zur Sonne.
- Zuschauer als Tapetenmuster, Fassaden als flache Fensterraster, Laubtexturen nur 256².

Hinweis zu den Fahrbildern: Die KI zündet bei Selbstfahrt den Boost; Boost nimmt 40 % Sättigung, legt +0,6 Vignette und starke
Radialunschärfe über das Bild. Das Grundbild deshalb an den Standbildern beurteilen.

---

## 3. Wo die Leistung hingeht (Kurzfassung der Befunde)

- **Auf dem abgestimmten Android-Handy begrenzen CPU und Zeichenaufrufe, nicht die Pixel** (frühere Selbsttests: kaum Unterschied
  zwischen halber und voller Auflösung). Fürs iPhone ist das ungeprüft; dort kosten Aufrufe mehr und der Speicher je Tab ist knapp.
- Zeichenpuffer: zwei RGBA16F-Ziele mit MSAA (Handy zusammen rund 79 MB). In Helm-/TV-Kamera wird das Ziel 2–3-mal je Bild
  aufgelöst; die Tiefe wird immer mit aufgelöst, obwohl sie nur die Regen-Spiegelung liest.
- Nachbearbeitung: nur **ein** echter Vollbild-Durchgang (Finish), der das Bild je Pixel 2- bis 16-mal abtastet.
- Schattenkarte: 17 Abtastungen je empfangendem Pixel (`PCFShadowMap` in three.js r160 – nicht weniger als PCF-Soft, anders als
  der alte Kommentar annahm); das eigene Auto wirft mit vollen Teilen (37–53 Tsd. Dreiecke).
- Rund 420 der 522 Materialien in Monza sind Kopien je Autoteil (Überblenden der Detailstufen); 105 davon Klarlack-Materialien.
- In Helm-/TV-Kamera kippt die Lichterzahl zwischen Auto- und Welt-Durchgang: three.js prüft jedes beleuchtete Material je Bild neu.

---

## 4. Runde 1 – unsichtbare Einsparungen (v3.10)

**Stand 22.12.2026, 11:45 Uhr: in Arbeit – noch NICHT zusammengeführt, auf `main` ist weiterhin v3.09.**
Fünf Umsetzer arbeiten in getrennten Arbeitskopien, jede Änderung mit Testschalter für den alten Weg und Pixelvergleich.
Die Sitzung lief zweimal ins Nutzungslimit; der Zwischenstand jeder Arbeitskopie liegt deshalb als Patch gegen v3.09 in
`docs/grafik/welle1-zwischenstand/` (**ungeprüfter Zwischenstand, nicht einspielen, ohne die Nachweise des jeweiligen Umsetzers zu haben**).

| Paket | Inhalt (Kennungen siehe Anhang) | Testschalter im Patch | Zwischenstand |
|---|---|---|---|
| Zeichenpuffer | pipe-1 (Helm/TV: nur eine MSAA-Auflösung je Bild), pipe-3 (zweiter Composer-Puffer nur bei Regen/Ultra), pipe-5 (Finish-Shader), pipe-9 (Lasttest-Schritte fürs echte Gerät, darunter „Tiefe nicht auflösen“ und „ohne MSAA“) | `__oldRes`, `__oldSwap`, `__oldFin`, `__noMsaa` | `puffer.patch` |
| Grafikspeicher | licht-4 (Himmel-Würfel ohne Tiefenpuffer), sb-6 (MSAA-Puffer der Baum-Tafeln freigeben), fx-1 Schritt 1 (gebackene Schatten wirklich RG8), tex-3/stadt-4 (Freigabe beim Streckenwechsel) | `__oldImp`, `__oldBake`, `__oldDisp` | `speicher.patch`, dazu Messskripte `gpuspeicher.js`, `streckenwechsel.js` |
| Autos | auto-2 (Fahrer/Lenkradkopie werfen keinen Schatten), wis-5 (Schattenfigur für Karts), auto-4 (Regenlichter), auto-9 (Roadster) | `__oldRl`, `__noShp` u. a. | `autos.patch` |
| Strecke | sb-1 (Streifen gleichen Materials zusammenfassen), sb-9 (Startampel), stadt-5 (Wahrzeichen verschmelzen), stadt-8 (Wasserflächen), Baumstämme | `__noStripJoin`, `__oldAmpel`, `__oldLm`, `__oldWater`, `__oldTrunk` | `strecke.patch` |
| CPU/HUD | hud-1/hud-2 (Tacho/DOM nur bei Bedarf), cpu-2 (Ton-Parameter), cpu-3 (Lenkrad-Display), cpu-4 (Partikel), licht-7 | `__oldHalo`, `__oldSnd`, `__oldSW`, `__oldPt` | `cpu.patch` |

Nächste Schritte bis zur Veröffentlichung als v3.10: Berichte der Umsetzer abwarten (Messwerte vorher/nachher, Pixelvergleiche),
Commits der Reihe nach übernehmen, Gesamtstand gegen v3.09 pixelgleich nachweisen (Monza, Singapur, Spa Regen, Genk, Handy,
„Schnell“/„Ultra“, mehrere Rennen nacheinander), `VERSION` und `CACHE` in `sw.js` erhöhen, erst dann auf `main`.
**Messwerte der Einsparung werden hier erst eingetragen, wenn sie am zusammengeführten Stand gemessen sind.**

---

## 5. Entwürfe – sichtbare Verbesserungen (zur Abnahme, **nicht eingebaut**)

Die Entwürfe liegen im Spiel hinter dem Schalter `GX` (Arbeits-Branch, nicht auf `main`). Ohne Schalter ändert sich nichts.
Ansehen: Adresse `?gx=autolicht,kanten` (einzeln) oder `?gx=alle`; in Werkzeugen `--pre "GX.alle = 1"`.
Alle Bilder stammen aus dem echten Spiel (gleiche Szene dank festem Zufall), Stufe „Schön“.

Bilder: `docs/bilder/grafik/entwurf_*.jpg` (links v3.09, rechts Entwurf). Stand der Abnahme: **alle offen**.

> **Rückmeldung des Nutzers (22.12.2026) zu den Blättern E1–E4: „Ich merke keinen Unterschied bei den Bildern.“**
> Einordnung: Die vier Entwürfe sind feine Korrekturen und erfüllen „deutlich besser“ nicht. Sie bleiben als Bausteine hinter dem
> Schalter liegen, werden aber **nicht** als eigene Abnahme weiterverfolgt. Nächste Richtung: die großen, auf den ersten Blick
> sichtbaren Brocken (Bäume/Laub, Zuschauer und Tribünen, Fassaden, Lack und Reifen, Asphalt) – und Entwürfe künftig so zeigen,
> dass man den Unterschied sofort sieht (große Ausschnitte, ein Motiv je Bild, keine Vierer-Blätter mit Kleinigkeiten).

| Entwurf | Schalter | Was sich ändert | Kosten / Nutzen | Bild |
|---|---|---|---|---|
| E1 Licht am eigenen Auto | `autolicht` | In Helm-/TV-Kamera wirken Sonne, Himmelslicht, Flutlicht und Lichtsonde auch auf das eigene Auto. Handschuhe und Arme bekommen Form und Stoffstruktur (Eigenleuchten 32/40 % → 7/9 %, direktes Licht auf 36 % gedämpft, weil es im Auto-Durchgang keinen Selbstschatten gibt), Wanne und Reifen werden plastisch. | je Pixel des eigenen Autos ein Richtungslicht mehr (nachts zwei); dafür **3–5 Shader-Programme weniger** (gemessen Monza 104 → 101, 108 → 103, 109 → 104, 111 → 106), weil die Lichterzahl nicht mehr zwischen Auto- und Welt-Durchgang kippt | `entwurf_monza_helm_tv.jpg` |
| E2 Kanten | `kanten` | Kantenglättung für Laub, Baum-Tafeln, Grasbüschel und Zaunpfosten wirkt wirklich (`alphaToCoverage` war gesetzt, in three.js r160 aber ohne Wirkung). | eine `fwidth`-Rechnung je Kartenpixel, kein Durchgang. Wirkung im Bild **eher klein** (1,6 % der Pixel): die groben 256²-Laubtexturen bleiben der größere Mangel | `entwurf_kanten.jpg` |
| E3 Licht und Farbe | `sonne`, `tiefen`, `fahrbahn`, `umgebung` | Sonne × 1,4 und Himmelslicht 1,5 → 1,2 (Schatten bei ~45 % statt ~59 % der Sonnenhelligkeit); Kontrast als Potenz um Mittelgrau (Tiefen werden nicht mehr auf Schwarz abgeschnitten); Glanz der Fahrbahn zur Sonne; Spiegelumgebung mit hellerem Asphalt, Sonnenseite am Horizont und hellem Bandenstreifen. | keine Mehrkosten je Bild außer wenigen Rechenschritten je Fahrbahnpixel. Erster Versuch (× 1,65 / 0,92) ließ Flächen im Tribünenschatten zu dunkel werden – deshalb abgemildert | `entwurf_licht_farbe.jpg`, `entwurf_silverstone.jpg` |
| E4 Kontaktschatten | `kontakt` | Weicher dunkler Fleck unter jedem Auto (Größe aus dem Trefferkasten, also auch Kart/Klassiker). Die Autos stehen auf der Fahrbahn statt zu schweben. | **ein** Zeichenaufruf für das ganze Feld (Instanzen), keine Textur (gemessen Silverstone 213 → 214 Aufrufe) | `entwurf_kontaktschatten.jpg`, `entwurf_monza_nah.jpg` |

Vor einem Einbau noch zu erledigen (je Entwurf): Nacht (Singapur) und Regen (Spa) ansehen, alle Klassen (Kart, F2, Klassiker),
„Schnell“ und „Ultra“, Vorwärmen der neuen Shader-Varianten (`precompile`/`warmCams`, QC-Kategorie „Nachladen“), mehrere Rennen
nacheinander (`tools/menue/rennfolge_cockpit.js`), bei E1 zusätzlich Red Bull und Mercedes wegen der Fläche vor dem Lenkrad (v2.99).
Bekannte Schwäche E1: Im Auto-Durchgang gibt es keinen Selbstschatten – die linke Cockpitwand wird von der Sonne getroffen, wo in
echt die Wand selbst Schatten würfe; der halbdurchsichtige Geister-Halo (Ebene 7) bleibt bewusst ohne Licht (wurde sonst milchig).

Weitere Kandidaten mit großer Wirkung, noch ohne Entwurf (Kennungen im Anhang): gebackene Schatten linear gefiltert und schärfer
(fx-1 Schritt 2, fx-o2), Laubtexturen 512² und runde Kronen-Normalen (sb-o2, sb-o3), Reifen und Lackglanz (auto-o2, auto-o3),
Fassaden mit Himmelslicht und spiegelnden Fenstern (stadt-o1 bis stadt-o3), Zuschauer (sb-o6), Asphalt mit Schlieren und echter
Gummispur (boden-o1, boden-o2), Wasser (stadt-o5).

---

## 6. Am echten Gerät zu prüfen

Im Testbrowser nicht messbar – bitte am Handy (Einstellungen → Extras → Debug-Menü → Lasttest) ablesen, sobald v3.10 da ist:

- Bildzeit in Helm-/TV-Kamera vorher/nachher (pipe-1 spart dort 1–2 Vollbild-Auflösungen je Bild).
- Die neuen Lasttest-Schritte (aus dem Paket „Zeichenpuffer“): halbe Auflösung, ohne MSAA, Tiefe nicht auflösen, ohne Leuchten/Strahlen –
  zeigen, ob das Gerät an den Pixeln oder an den Zeichenaufrufen hängt. Erst danach lohnt die Entscheidung über MSAA-Stufe,
  schmaleres Pufferformat (pipe-4) oder eine neue dynamische Auflösung (pipe-7).
- iPhone: ob das Spiel nach den Speicher-Einsparungen seltener neu lädt.
- Shader auf dem Handy: Der Testbrowser rechnet per Software und zeigt Fehler wie `pow()` mit Basis 0 nicht (Regel v3.00) –
  die Entwürfe E1–E4 sind dort noch nicht gelaufen.

---

## 7. Werkzeuge (neu in `tools/grafik/`)

| Befehl | Zweck |
|---|---|
| `node tools/grafik/aufnahme.js <Strecke> <dry\|light\|heavy> <Ordner> [Ansichten] --mess` | Bilder **und** Messwerte (Aufrufe/Dreiecke je Durchgang, Schattenkarte, Shader, Puffer, Texturliste) in einem Lauf |
| `… --ab "vorher=<js>\|nachher=<js>"` | dieselbe **eingefrorene** Szene in mehreren Fassungen (pixelgleich vergleichbar; der Spieltakt wird über `REBUILD` angehalten) |
| `… --seed 7` (Standard) | fester Zufall: Bäume, Wolken, Zuschauer sind in getrennten Läufen gleich (Zufall startet unmittelbar vor dem Streckenbau neu) |
| `… --handy` | Touch-Gerät vortäuschen (Pixelbudget 1,1 MP, 2× MSAA, halbe Gegner-Lackierungen) |
| `python3 tools/grafik/vergleich.py blatt aus.jpg "Vorher=a.png" "Nachher=b.png"` | Vergleichsblatt mit Beschriftung |
| `python3 tools/grafik/vergleich.py diff a.png b.png [--aus diff.png]` | Anteil veränderter Pixel (Nachweis „Bild unverändert“) |
| `python3 tools/grafik/vergleich.py ausschnitt aus.jpg x,y,b,h "A=a.png" "B=b.png" --zoom 2` | vergrößerter Ausschnitt |
| `tools/grafik/lauf.sh <Befehl>` | höchstens 2 Spielläufe gleichzeitig (`F1_LAUF_PLAETZE`), sonst reißen die Zeitlimits |

Erfahrungen beim Aufnehmen:

- Nach dem Versetzen der Kamera 1 s Spielzeit warten (Detailstufen schalten alle 0,2 s, das Sichtfeld schwingt nach).
- Baumarten, Wolken und Zuschauer werden ohne festen Startwert gewürfelt – zwei Läufe zeigen sonst verschiedene Wälder.
- Für pixelgleiche Vergleiche reicht „Pause“ nicht (Kamera und Sichtfeld laufen weiter): den Takt über `REBUILD` anhalten.

---

## Anhang: alle Befunde der Bestandsaufnahme (nicht gegengeprüft, soweit nicht in Abschnitt 4 umgesetzt)

Volltext mit Fundstellen, Vorschlag und Risiko je Kennung: `docs/grafik/befunde-2026-12-22.json`.

### Render-Pipeline und Nachbearbeitung

**Leistung**

| Kennung | Maßnahme | Einsparung (laut Befund) | sichtbar | Aufwand |
|---|---|---|---|---|
| pipe-1 | Helm-/TV-Kamera: Zwischen-Auflösungen des MSAA-Ziels vermeiden (2-3 → 1 je Bild) | 1 (meist) bis 2 Vollbild-Auflösungen je Bild in Helm/TV. Gerechnet je Auflösung: Handy 1562×703 mit 2× liest 24 B/Pixel und schreibt 12 B/Pixel, etwa 40 MB Speicherverkehr; 1280×720 mit 4×… | nein | klein |
| pipe-2 | Tiefe nur bei Regen mit auflösen | Je Bild eine Tiefen-Auflösung: Handy mit 2× liest 8 B/Pixel und schreibt 4, etwa 13 MB; 1280×720 mit 4× etwa 18 MB. Eine Kachel-GPU muss die MSAA-Tiefe dann auch nicht mehr in den Speicher… | nein | klein |
| pipe-3 | Zweiten Composer-Puffer nur bei Regen (und Ultra) benutzen | Ein komplettes MSAA-Ziel (12 × Abtastwerte + 12 B/Pixel). Handy 1562×703 mit 2×: 36 B/Pixel, etwa 40 MB. 1280×720 mit 4×: 60 B/Pixel, etwa 55 MB. 1920×1080 mit 4×: etwa 124 MB Grafikspeiche… | nein | klein |
| pipe-4 | HDR-Ziel schmaler: R11F_G11F_B10F (4 B/Pixel) statt RGBA16F (8 B/Pixel) | Farbbytes halbiert. Speicher je Ziel: Handy mit 2× minus 12 B/Pixel (etwa 13 MB), 1280×720 mit 4× minus 20 B/Pixel (etwa 18 MB), 1080p mit 4× etwa 41 MB. Je Bild halb so viele Farbbytes bei… | kaum | klein |
| pipe-5 | Finish-Shader: Schärfen und Farbsaum auslassen, wo sie nichts beitragen | In voll verwischten Bildteilen 16 → 10 Abtastungen je Pixel am Handy (Desktop ohne Schärfen 12 → 10). Bei 300 km/h betrifft das nach den Formeln grob 40 % des Bildes, bei Boost fast das gan… | nein | klein |
| pipe-6 | Pixelbudget auch unter Pixelverhältnis 1 durchsetzen (große Monitore) | 1440p-Monitor: 3,69 → 2,4 MP, das sind 35 % weniger Pixel in allen Durchgängen und etwa 155 MB weniger Puffer. 4K: 8,29 → 3,72 MP, 55 % weniger Pixel und etwa 549 MB weniger Puffer. Handys… | kaum | klein |
| pipe-7 | Dynamische Auflösung robust zurückholen: selten, nur nach unten, nur wenn die Grafikkarte bremst | Je Schritt ×0,85 Pixelverhältnis etwa 28 % weniger Pixel in Szene, Auflösung und Finish. Greift nur auf Geräten, die pixelgebunden sind. Auf dem Adreno 840 laut Kommentar kaum (2785), auf w… | kaum | mittel |
| pipe-8 | Versuch am Gerät: Handy ohne MSAA (Laptop 2× statt 4×), Kantenglättung im Finish | Handy: Ziel 36 → 12 B/Pixel (etwa 26 MB weniger je Ziel bei 1,1 MP), keine Auflösung mehr (etwa 40 MB Speicherverkehr je Auflösung, in Helm/TV 2-3 je Bild), kein Speichern von 2 Abtastwerte… | ja | mittel |
| pipe-9 | Lasttest im Debug-Menü um Auflösung, MSAA und Pufferformat erweitern | Keine direkte. Liefert am Handy und iPhone die Messwerte, mit denen pipe-1, -4, -7 und -8 entschieden werden; heute gibt es dafür nur Rechenwerte. | nein | klein |

**Optik**

| Kennung | Verbesserung | Wirkung | Kosten je Bild | Aufwand |
|---|---|---|---|---|
| pipe-o1 | Eigenes Auto in Helm-/TV-Kamera bekommt kein Licht: Sonne, Himmelslicht und Lichtsonde in den Auto-Durchgang… | gross | Je Pixel des eigenen Autos (Helm etwa die Hälfte, TV etwa ein Drittel des Bildes, 2714) ein Richtungslicht, Himmelslicht und Lichtsonde mehr. Keine z… | mittel |
| pipe-o2 | Kontrast ohne abgeschnittene Tiefen | mittel | 1-3 pow je Pixel, keine Abtastung. Vernachlässigbar. | klein |
| pipe-o3 | Dreifacher Warmstich nimmt Himmel und Lichtern die Farbe: Farbabstimmung hinter die Tonkurve und begrenzen | gross | Keine: gleiche Rechenschritte in anderer Reihenfolge. | mittel |
| pipe-o4 | Vignette und Boost-Bild: Vordergrund nicht abdunkeln | mittel | Keine. | klein |
| pipe-o5 | Tonkurve: ACES vorerst behalten; eigene Kurve nur an einer gemeinsamen Stelle (CustomToneMapping) | mittel | Gleich oder etwas weniger als ACES, weil zwei 3×3-Matrizen entfallen. | klein |
| pipe-o6 | Kantenglättung und kontrastabhängiges Schärfen aus denselben vier Abtastungen | mittel | Handy: keine zusätzliche Abtastung (die 4 gibt es schon), etwa 25 Rechenschritte je Pixel. Desktop bei dpr 1: 4 Abtastungen je Pixel mehr (heute 0).… | mittel |
| pipe-o7 | Tempo-Unschärfe: eigenes Auto aussparen, Fluchtpunkt in Fahrtrichtung, ruhigeres Rauschen | mittel | Spart: 6 statt 8 Abtastungen in verwischten Bereichen und keine Unschärfe mehr über dem eigenen Auto (Helm etwa das halbe Bild). Zwei Uniforms mehr. | klein |
| pipe-o8 | Showroom und Menü: Kantenglättung fehlt in „Schön“ und „Ultra“ | mittel | Nur im Menü: ein MSAA-Ziel in Showroom-Größe und ein Vollbild-Kopierdurchgang; im Rennen nichts. Nach einem Wechsel von „Schnell“ nach „Schön“ entfäl… | mittel |

### Licht, Himmel, Umgebung

**Leistung**

| Kennung | Maßnahme | Einsparung (laut Befund) | sichtbar | Aufwand |
|---|---|---|---|---|
| licht-1 | Autoschatten: 17 Abtastungen je Pixel, 4 reichen | 13 von 17 Texturzugriffen je schattenempfangendem Pixel im 60-m-Kasten (−76 %). In der Verfolgerkamera liegt fast der ganze Boden der unteren Bildhälfte darin: geschätzt 35–45 % der Bildpix… | kaum | klein |
| licht-2 | Regen am Tag: Schattenkarte wird gezeichnet, obwohl man den Schatten nicht sieht | Im Regen 10–15 Zeichenaufrufe (5–7 % von 204–235) und 50–73 Tsd. Dreiecke (7–9 % von 0,68–0,79 Mio.) je Bild, dazu 17 Texturzugriffe je Bodenpixel im 60-m-Kasten und das Löschen der 1024²-K… | kaum | klein |
| licht-3 | Nachtstrecken: zweites Richtungslicht (Mond) abschalten | 1 von 2 Richtungslicht-Auswertungen je beleuchtetem Pixel auf vier Nachtstrecken (bei Klarlack 2 von 4 Glanzkeulen); geschätzt 5–10 % der Pixelarbeit beleuchteter Flächen (Schätzung, nicht… | kaum | klein |
| licht-4 | Himmels-Würfel: 12 ungenutzte Tiefenpuffer | Handy 2 × 6 × 768² × 4 Byte ≈ 28 MB, Desktop 2 × 6 × 1024² × 4 Byte ≈ 50 MB Grafikspeicher (Schätzung mit 4 Byte je Pixel für 24-Bit-Tiefe). Diese Puffer stehen vermutlich nicht in der geme… | nein | klein |
| licht-5 | Grundhimmel-Würfel verkleinern (weicher Verlauf in voller Auflösung) | Handy ≈ 25 MB, Desktop ≈ 47 MB. Zusammen mit licht-4 sinkt der Himmel von ≈ 85 MB auf ≈ 31 MB (Handy) bzw. von ≈ 151 MB auf ≈ 53 MB (Desktop). | kaum | klein |
| licht-6 | Gebackene Schatten: 50–145 MB je Strecke, Auflösung nach Gerät | Bei 512²: −75 %, also Monza ≈ −97 MB, Spa ≈ −108 MB, Singapur ≈ −66 MB (Schätzung); bei 768²: −44 %. Dazu 75 % bzw. 44 % weniger Pixelarbeit beim Backen (Ladezeit, ablesbar über `window.__b… | kaum | klein |
| licht-7 | envMap-Abruf erzeugt je Zeichenaufruf eine Zeichenkette | Etwa 150–300 Zeichenketten-Erzeugungen je Bild weniger; geschätzt unter 0,1 ms je Bild am Handy (Schätzung), dafür weniger Speichermüll. | nein | klein |

**Optik**

| Kennung | Verbesserung | Wirkung | Kosten je Bild | Aufwand |
|---|---|---|---|---|
| licht-o1 | Tonwertkette: dunkle Werte nicht mehr abschneiden, Lackfarben rein halten | gross | Keine Mehrkosten: gleicher Vollbild-Durchgang, die Kurve ist nicht teurer als ACES (zwei Matrizen entfallen); + 3 pow je Pixel für den Kontrast. | mittel |
| licht-o2 | Umgebung (Spiegelung + Lichtsonde) an das echte Bild angleichen | gross | Im Rennen keine (gleiche Textur, gleiche Abrufe). Einmal je Streckenbau/Wetterwechsel 6 kleine Würfelseiten mehr, bei d) 6 Zeichnungen der Strecke hi… | mittel |
| licht-o3 | Verhältnis Sonne zu Himmelslicht: mehr Kontrast zwischen Sonne und Schatten | gross | Keine. | mittel |
| licht-o4 | Eigenes Auto in Helm-/TV-Kamera: gerichtetes Licht fehlt | gross | Etwa 10–15 Rechenschritte je Lackpixel des eigenen Autos (Schätzung), keine Texturzugriffe, keine Schattenabtastung; b) kostet nichts. | mittel |
| licht-o5 | Fahrbahn: heller und mit Glanz zur Sonne statt gleichmäßig dunkel | gross | Ein reflect/dot/pow je Fahrbahnpixel mehr – vernachlässigbar gegen die 13 gesparten Schattenzugriffe aus licht-1. | mittel |
| licht-o6 | Kontaktschatten: weicher Fleck unter jedem Auto | mittel | +1 Aufruf mit rund 44 Dreiecken. Ermöglicht licht-2 (Regen ohne Schattenkarte: −10–15 Aufrufe) und wahlweise einen engeren, schärferen Echtzeitschatt… | mittel |
| licht-o7 | Nacht: Lichtinseln backen statt aufmalen, Flutlicht in der Höhe begrenzen | gross | a) spart: 1 Aufruf und eine additive Schicht über dem größten Teil der Fahrbahn; der Kartenabruf wird ohnehin schon bezahlt. b) ein smoothstep je Geb… | gross |
| licht-o8 | Wolken aufwendiger backen und Wolkenschatten über die Landschaft ziehen lassen | mittel | Besserer Himmel: 0 im Rennen. Wolkenschatten: ein Texturzugriff je Boden-/Autopixel mehr (geschätzt unter 2 % der Pixelarbeit dieser Flächen). | mittel |

### Texturen, Bodenmaterialien, Speicher

**Leistung**

| Kennung | Maßnahme | Einsparung (laut Befund) | sichtbar | Aufwand |
|---|---|---|---|---|
| tex-1 | Lack-Texturen: alle 26 Lackierungen beider Klassen liegen ab dem Start auf der Grafikkarte | F1-Rennen Desktop: ca. 480 MB -> ca. 74 MB (1×21,2 + 10×5,3). Handy: ca. 136 MB -> ca. 74 MB Grafikspeicher und ca. 50–90 MB Leinwandspeicher weniger. Erster Start: 11 statt 26 Dateien (liv… | kaum | mittel |
| tex-2 | Fassaden: drei 1024²-Leinwände je Fassadentyp | Je Typ 16,0 -> 7,3 MB (Farbe 5,3 + Leuchten 1,3 + Relief 0,7), tags ohne Leuchten 6,0 MB. Singapur (≈16 Typen): ca. −139 MB Grafikspeicher und ca. −96 MB Leinwände; Monaco (≥ 6 Typen): ca.… | kaum | mittel |
| tex-3 | Freigabe beim Streckenwechsel greift nur für 'map' – Leucht-, Relief- und Fahrbahn-Texturen bleiben liegen | Nach Singapur -> andere Strecke: bis ca. 170 MB Grafikspeicher und ca. 128 MB Leinwände sofort frei statt irgendwann. Je weiterer Strecke mit eigenem Asphalt 10,7 MB. Dauerhaft 12 MB Leinwä… | nein | klein |
| tex-4 | Baum-Bildtafeln: MSAA- und Tiefenpuffer bleiben nach dem Backen im Speicher | Schätzung mit 36 Byte je Pixel (16 Farbe + 16 Tiefe 4-fach + 4 Tiefe): Monza ca. 92 MB, Silverstone ca. 114 MB, Spa ca. 195 MB. Die sichtbaren Tafel-Texturen (14–39 MB) bleiben. | nein | klein |
| tex-5 | Gebackene Schatten: größter einzelner Texturposten, in der Messung nicht enthalten (Hinweis, gehört zum Berei… | 768: −44 % (Monza ca. −57 MB), 512: −75 % (Monza ca. −98 MB). | kaum | klein |
| tex-6 | Roadster wird bei jedem Start gebaut; Rad-Texturen 1024² je Team | Start: −16 MB Leinwand, −140.000 Zeichenbefehle, −2,2 MB Download vor dem ersten Bild. Sobald der Roadster gezeichnet wurde: −21 MB (Lack 21,3 -> 0,3). Räder Desktop: −44 MB. | kaum | mittel |
| tex-7 | GPU-komprimierte Datei-Texturen (KTX2) – zweite Stufe | 1024²: 5,3 -> 1,3 MB (ASTC 4×4/BC7) bzw. 0,7 MB (ETC2 aus ETC1S). Boden-Satz 43 -> ca. 11 MB. Lackierung 2037×2041: 21 -> ca. 5,3 MB. Start: vier flatTex-Läufe über je 1 Mio. Pixel und zwei… | kaum | gross |
| boden-1 | Gummispur als eigener durchsichtiger Streifen über der Fahrbahn | 1–4 Zeichenaufrufe je Bild (Schätzung: Stücke im Bild) und das Überblenden einer zweiten Schicht auf den Fahrbahnpixeln der Brems- und Kurvenzonen. | ja | klein |
| boden-2 | Bodenstreifen gleichen Materials zu einem Netz zusammenfassen | Ca. 20–24 Zeichenaufrufe je Bild auf einer Strecke mit Gelände und Kiesauslauf (Schätzung aus dem Quelltext; gemessen sind in Monza 131–204 Welt-Aufrufe). Auf der Nordschleife (Streifen in… | nein | klein |
| boden-3 | Texturfilter der Fahrbahn: Anisotropie an den Inhalt anpassen | Bis zur Hälfte der anisotropen Abtastungen auf der größten Fläche im Bild; Schätzung 1–3 % Grafikzeit, nur auf einem echten Handy messbar. | kaum | klein |
| lade-1 | Ladeweg: weggeworfene Ersatztexturen, Ladeschritte nacheinander, Texturen bei jedem Update neu | Start: Schätzung 0,3–1 s auf dem Handy (nicht gemessen). Je Update −14,4 MB Download. Ordner textures/ 33 -> ca. 15 MB (Schätzung). | nein | mittel |

**Optik**

| Kennung | Verbesserung | Wirkung | Kosten je Bild | Aufwand |
|---|---|---|---|---|
| boden-o1 | Fahrbahn: Schlieren, Flickstellen und Körnungs-Glanz im vorhandenen Shader | gross | 0 Texturen, 0 Aufrufe. Etwa 3 zusätzliche Rauschwerte (12 Hash-Rechnungen) je Fahrbahnpixel – Schätzung unter 0,2 ms am Handy; gegenrechenbar mit bod… | mittel |
| boden-o2 | Ideallinie als echter Gummi: zwei Reifenspuren, dunkler und glatter, Glanz zur Sonne | gross | Spart 1–4 Aufrufe und eine Überblend-Schicht (boden-1); dafür ein exp und wenige Multiplikationen je Fahrbahnpixel, kein Texturzugriff. | mittel |
| boden-o3 | Asphalt-Grundhelligkeit und Glanz unter Flutlicht | gross | Keine. | klein |
| boden-o4 | Curbs und Linien mit Oberfläche: Abnutzung, Lackglanz, Rippen | mittel | 0 Texturen, ein zusätzliches Shader-Programm; betrifft wenige Pixel. | mittel |
| boden-o5 | Rasen: richtiger Maßstab, Mähstreifen, Halme in passender Farbe | mittel | Keine je Bild (gleiche Texturzugriffe); ein zusätzlicher flatTex-Lauf beim Start oder offline vorberechnet. | klein |
| boden-o6 | Kies und Asphaltsaum im richtigen Maßstab, Harkenrillen im Kies | mittel | Keine (gleiche Texturen, gleiche Zugriffe). | klein |

### Autos

**Leistung**

| Kennung | Maßnahme | Einsparung (laut Befund) | sichtbar | Aufwand |
|---|---|---|---|---|
| auto-1 | Helm-/TV-Kamera: Lichterzahl kippt zwischen Auto- und Welt-Durchgang, jedes Material wird je Bild neu geprüft | Je Bild in Helm-/TV-Kamera entfallen ≈130–200 getProgram-Aufrufe (einer je beleuchtetem Material im Bild) samt Schlüssel-Text. Schätzung 0,5–3 ms CPU je Bild am Handy, nicht gemessen. Varia… | nein | klein |
| auto-2 | Schattenkarte: Fahrer und Lenkradkopie des eigenen Autos werfen Schatten, das eigene Auto hat keine Schattenf… | Stufe 1: −24,4 Tsd. Dreiecke und −3 Aufrufe je Bild im Schattendurchgang (Monza Verfolger 52,6 → ≈28 Tsd.). Stufe 2: weitere ≈−17 Tsd./−7 Aufrufe (Verfolger) bzw. ≈−48 Tsd. in Cockpit/TV, d… | nein | klein |
| auto-3 | Lack-Texturen: alle 26 beim Start auf der Grafikkarte, in der Messung nicht enthalten | Schätzung (RGBA8 mit Mipmaps): heute ≈506 MB Desktop, ≈143 MB Touch. (a) −262 MB Desktop/−65 MB Touch im F1-Betrieb. (a)+(b) Desktop 506 → ≈78 MB. (c) ≈95 MB Leinwand-Arbeitsspeicher auf To… | nein | mittel |
| auto-4 | Namensschilder und Regenlichter: je Auto ein eigener Aufruf | Startaufstellung: bis −20 Aufrufe (von 186–226 gemessen in Monza); im Regen zusätzlich bis −20 Aufrufe in jedem zweiten Blinktakt. 21 kleine Texturen werden eine. | nein | mittel |
| auto-5 | Mittlere Detailstufe (6–35 m): 11 Aufrufe und ≈45 Tsd. Dreiecke je Auto, Halo und Helm ohne Abstufung | Je Auto in mittlerer Stufe 11 → 8 Aufrufe und ≈45 → ≈39 Tsd. Dreiecke. Bei 3–8 solchen Autos (Start, Pulk): −9 bis −24 Aufrufe, −18 bis −48 Tsd. Dreiecke. Mit der Rad-Erweiterung weitere −2… | kaum | mittel |
| auto-6 | Schwellen der Detailstufen: volle Stufe unbegrenzt oft, gröbste Stufe erst ab 80 m, F2-Fernmodell doppelt so… | (1) Je zusätzlichem Auto unter 6 m −76 Tsd. Dreiecke – wirkt genau an den Spitzen (Start, Zweikampf). (2) Je Auto zwischen 55 und 80 m −10 Tsd., an der Startaufstellung ≈−30 Tsd. (3) F2-Sta… | kaum | klein |
| auto-7 | Eigenes Auto in der Verfolgerkamera: Fahrermodell und Lenkradkopie fast unsichtbar, aber voll gezeichnet | Verfolgerkamera: ≈−9 Tsd. Dreiecke und −1 Aufruf (Lenkrad), ≈−7 Tsd. (Fahrer, Schätzung nach den Klassiker-Werten); eigenes Auto ≈77 → ≈60 Tsd. Helmkamera: ≈−9 Tsd. (Rumpf und Beine). | nein | mittel |
| auto-8 | Ein Lack-Programm für alle Teams statt eines je Team | F1: ≈10 Physical-Programme im Rennen und ≈10 im Schauraum weniger, F2 bis je 14 (von 88–118). Ladezeit: Schätzung 20–80 ms je Programm auf Android, auf iOS mehr – grob 0,5–2 s kürzerer Lade… | nein | mittel |
| auto-9 | Radabdeckungen am Desktop 1024² je Team; Roadster wird bei jedem Start gebaut | (1) Desktop ≈58 → ≈15 MB Texturspeicher, plus ≈33 MB Leinwand-Arbeitsspeicher. (2) Start: 1,5 MB weniger laden und zerlegen, die 140.000 Zeichenbefehle entfallen, ≈32 MB Bildspeicher; auf d… | kaum | klein |
| auto-10 | Beidseitige Auto-Materialien und discard in jedem Auto-Shader | Schätzung: bis ≈30–50 % weniger gefärbte Bildpunkte auf Autoflächen und halbierte Rasterarbeit; Autos bedecken in der Verfolgerkamera aber nur ≈5–10 % des Bildes, also wenige Prozent der Bi… | kaum | gross |

**Optik**

| Kennung | Verbesserung | Wirkung | Kosten je Bild | Aufwand |
|---|---|---|---|---|
| auto-o1 | Helm-/TV-Kamera: das eigene Auto bekommt wieder Sonne und Himmelslicht | gross | Je Bildpunkt des eigenen Autos ein Richtungslicht (nachts zwei) plus Himmelslicht, keine zusätzliche Texturabfrage; Schätzung +5–10 % Farbrechnung in… | klein |
| auto-o2 | Reifen: sichtbares Gummi statt schwarzer Scheibe, Schrift verwischt bei Tempo | gross | (1) nichts. (2) wenige Rechenschritte je Rad-Bildpunkt. (3) keine Kosten je Bild; Speicher 11 × 256² ≈ 3,8 MB (F1) bzw. eine Textur (F2), einmalig ≈3… | klein |
| auto-o3 | Lack: sichtbarer Sonnenglanz, Metallic-Funkeln, hellere Spiegelung von Boden und Horizont | gross | (1) nichts. (2) ≈10 Rechenschritte je Lack-Bildpunkt, im Fernen per fd ausgeblendet. (3) feste Farben: nichts; echte Aufnahme: einmalig 6 kleine Szen… | klein |
| auto-o4 | Bodenhaftung: weicher Kontaktschatten unter jedem Auto und Verdeckung am Auto selbst | gross | (1) 1 Aufruf, 44 Dreiecke, eine 64×128-Textur, je Bild 22 Matrizen; Bildpunkte: kleine Flächen größtenteils unter den Autos. (2) 3–4 Rechenschritte j… | klein |
| auto-o5 | Carbon: feines Köpergewebe mit wechselndem Glanz statt grobem Schachbrett | mittel | Keine zusätzlichen Abfragen (weiter Farb- und Normalenkarte); Speicher 2 × 128² mit Mipmaps ≈0,2 MB statt 2 × 64². | klein |
| auto-o6 | Helm: spiegelndes Visier, Glanz auf der Schale | mittel | Keine – gleiche Abfragen, zwei Zuweisungen mehr. | klein |
| auto-o7 | Kleine Effekte am Heck: Hitzeflimmern am Auspuff, glühende Bremsen bei Autos ohne Radabdeckung | klein | (1) 1 Aufruf, ≈60 × 60 Bildpunkte mit einer Abfrage plus Rauschen. (2) je nahem Auto 1 Aufruf oder ins Radnetz als Eckpunktfarbe mit einem Uniform. | mittel |

### Strecke allgemein, Bäume

**Leistung**

| Kennung | Maßnahme | Einsparung (laut Befund) | sichtbar | Aufwand |
|---|---|---|---|---|
| sb-1 | Streifen mit gleichem Material zu je einem Netz zusammenfassen | Aufrufe je Bild, dauerhaft: Monza 23 → 10 (−13, rund 7 % von 164–204 Welt-Aufrufen); Strecken mit Höhenprofil 41 → 12 (−29, rund 12 % bei Spa mit 213–241). Dreiecke unverändert. Gezählt aus… | nein | mittel |
| sb-2 | Geländebänder: weniger Querstreifen und nach Streckenabschnitt aussortieren | Spa: 112 Tsd. → rund 70 Tsd. Dreiecke durch a), mit b) geschätzt 35–50 Tsd. im Bild; Bahrain entsprechend 87 → 55 → rund 30 Tsd. Der Aussortier-Anteil ist eine Schätzung: der Kommentar 6380… | nein | mittel |
| sb-3 | Bäume: drei kleine Korrekturen an Detailstufe und Kacheln | 1) −100 bis −160 Dreiecke je ferner Kiefer; Monza rund 1.200 ferne Kiefern, im Bild geschätzt −15 bis −25 Tsd. 2) Rechnung: 4,3 statt 5,1 Kacheln im 170-m-Umkreis bei 300-m-Kacheln (−16 %),… | nein | klein |
| sb-4 | Ferne Bäume nur noch als Bildtafel (aus dem Detailmodell gebacken) | Schätzung Monza „Schön“: −60 bis −80 Tsd. Dreiecke und −4 bis −8 Aufrufe je Bild (2 Netze je sichtbarer Baumkachel); 2 Tafel-Texturen samt Rendertargets weniger (je rund 3,6 MB Textur, sieh… | ja | mittel |
| sb-5 | Büsche: Detailstufe und frühere Ausblendgrenze | Schätzung: 20–35 Tsd. Dreiecke je Bild auf Waldstrecken (alle Büsche in Kacheln bis 350 m werden heute mit 180 Dreiecken gezeichnet), dazu 1–2 Aufrufe weniger durch frühes Ausblenden. | kaum | klein |
| sb-6 | MSAA-Puffer der Baum-Tafeln nach dem Backen freigeben | Schätzung Monza: 2,67 Megapixel × 4 Abtastungen × (4 Byte Farbe + 3–4 Byte Tiefe) ≈ 75–85 MB Grafikspeicher; bei hohen Fichten (Spa, Rendertarget-Höhe rund 580 Pixel) entsprechend mehr. Die… | nein | klein |
| sb-7 | Kleinteile mit Detailstufe, aber ohne Ausblendgrenze | Schätzung: −3 bis −8 Aufrufe (Reifenkacheln ferner Auslaufzonen in Blickrichtung) und −10 bis −25 Tsd. Dreiecke je Bild; stark streckenabhängig. Der Kommentar 6700 nennt für Abu Dhabi 260 T… | nein | klein |
| sb-8 | Zaungeflecht mit einfachem Material statt Standard-PBR | Kein Aufruf weniger. Je Zaunpixel entfallen Lichtmodell und Umgebungsabfragen. Nicht bezifferbar ohne Messung auf einem echten Handy. | kaum | klein |
| sb-9 | Startampel: 13 Aufrufe an der oft schwersten Stelle | −7 Aufrufe (einfache Variante) bis −11 (Eckpunktfarben), nur wenn Start/Ziel im Bild ist – laut LEISTUNG-ANLEITUNG Abschnitt 3 oft die schwerste Stelle. | nein | klein |
| sb-10 | Einfarbige Materialien beim Verschmelzen über Eckpunktfarben vereinen (erst messen) | Grobe Schätzung ohne Messung: 10–40 Aufrufe an Stellen mit vielen Bauten (Stadtkurse, Start/Ziel); auf Waldstrecken wenig. | nein | mittel |

**Optik**

| Kennung | Verbesserung | Wirkung | Kosten je Bild | Aufwand |
|---|---|---|---|---|
| sb-o1 | Kantenglättung der Ausstanz-Texturen reparieren (alphaToCoverage wirkt in r160 nicht) | gross | Praktisch null: eine fwidth-Rechnung je Kartenpixel, keine zusätzliche Textur, kein Durchgang. MSAA läuft ohnehin. | klein |
| sb-o2 | Laubtexturen: Blätter sind 4–6× zu groß, Karten nur 256² | gross | Keine je Bild. Speicher +2 MB (zwei 512²-Texturen mit Mipmaps statt zwei 256²). Ladezeit: einige hundert zusätzliche drawImage-Aufrufe einmalig. | mittel |
| sb-o3 | Kronen als Volumen beleuchten: runde Normalen, keine schwarzen Unterseiten | gross | Keine: nur andere Werte in vorhandenen Attributen, ein zusätzliches Farbattribut je Baumgeometrie (wenige Kilobyte). | klein |
| sb-o4 | Stämme: zu dick, zu hell, ohne Verlauf | mittel | Null bis +16 Dreiecke je nahem Stamm (bei 2800 nahen Bäumen im Bild anteilig unter 5 Tsd.). | klein |
| sb-o5 | Grasstreifen im Vordergrund: dunkle Kämme auf matschigem Rasen | mittel | Keine (gleiche Dreiecks- und Texturzahl). Eine zweite Rasen-Abtastung für Nahdetail wäre möglich, kostet aber eine Texturabfrage je Bodenpixel – erst… | klein |
| sb-o6 | Zuschauer und Tribünen: Tapetenmuster auflösen, Tiefe geben | mittel | Keine je Bild; Textur +1,3 MB. | klein |
| sb-o7 | Wind: Laub und Gras leicht bewegen | mittel | Zwei Sinus je Eckpunkt nur der nahen Karten und Büschel (geschätzt unter 100 Tsd. Eckpunkte im Bild), kein zusätzlicher Aufruf, keine Textur. | mittel |
| sb-o8 | Horizont: Waldkante aus den echten Bäumen statt aus Kreisen | klein | Keine je Bild; ein einmaliger kleiner Zeichenvorgang beim Laden, Textur +1 MB. | mittel |
| sb-o9 | Hintergrundwald mit Laubsilhouette statt Polyedern (Gegenstück zu sb-4) | gross | Spart Laufzeit: geschätzt −60 bis −80 Tsd. Dreiecke und −4 bis −8 Aufrufe (Monza, siehe sb-4). Speicher etwa gleich (2 größere statt 4 Tafel-Texturen… | mittel |

### Gebäude und Stadtkulissen

**Leistung**

| Kennung | Maßnahme | Einsparung (laut Befund) | sichtbar | Aufwand |
|---|---|---|---|---|
| stadt-1 | Leucht- und Normalenkarte der Fassaden auf 512², Texturgröße je Material und Grafikstufe wählbar | 8 MB je Fassadenmaterial (16 → 8 MB): Singapur ≈ −152 MB (19 Materialien), Las Vegas ≈ −144 MB (18 genutzte), Monaco ≈ −56 MB (7). Ferne Wahrzeichen mit 512² je weitere −4 MB. Rechnerisch a… | kaum | klein |
| stadt-2 | Ein Textursatz je Fensterraster statt je Farbvariante; ungenutzte Fassaden gar nicht erzeugen | Textursätze: Singapur 19 → etwa 5 (≈ −224 MB bei heutiger Größe), Las Vegas 18 → etwa 6 (≈ −192 MB), Monaco 7 → 4 bis 5 (≈ −32 bis −48 MB). Ladezeit: je vermiedenem Aufruf zwei Leinwandzeic… | kaum | mittel |
| stadt-3 | Leuchtkarte ganz einsparen (Fenstermaske im Alphakanal oder im Shader), Normalenkarten je Raster teilen | Je Fassadenmaterial −5,3 MB (Leuchtkarte) und eine 8-fach anisotrope Texturabtastung je Fassadenpixel; Normalen in Singapur 19 → 5 Karten (≈ −75 MB). Zusammen mit stadt-1 und stadt-2 sinkt… | kaum | mittel |
| stadt-4 | Leucht- und Normalenkarten beim Streckenwechsel wirklich freigeben; Leinwände nach dem Hochladen loslassen | Nach einem Singapur-Rennen bleiben heute bis ≈ 200 MB Grafikspeicher (19 × 2 × 5,3 MB) ohne ausdrückliche Freigabe zurück und überlagern sich beim Laden mit der nächsten Strecke – die Spitz… | nein | klein |
| stadt-5 | Wahrzeichen und Schilder verschmelzen, die heute je Teil einen Zeichenaufruf kosten | Aus dem Code gezählt, im Bild nicht gemessen: Las Vegas am Strip ≈ −30 bis −40 Aufrufe (bei gemessenen 223–335 Welt-Aufrufen), Silverstone Start-Ziel bis −11, Monaco mit Blick auf den Felse… | nein | klein |
| stadt-6 | Lichtkegel der Flutlichter: halbe Überzeichnung | Etwa 50 % der gemischten Kegelpixel; bei 8–12 sichtbaren Kegeln geschätzt 0,3 bis 1 Bildschirmfüllung additive Mischung je Bild weniger (Schätzung, am Gerät nicht gemessen). | kaum | klein |
| stadt-7 | OSM-Fassaden nicht pauschal beidseitig | Rückwände werden verworfen statt gerastert: bei geschlossenen Baukörpern rund die Hälfte der Wanddreiecke; je nach Zeichenreihenfolge bis etwa ein Drittel weniger Pixelarbeit auf diesen Geb… | nein | klein |
| stadt-8 | Wasserflächen nicht aus 5-m-Zellen bauen | Melbourne bis ≈ −30.000, Abu Dhabi bis ≈ −8.000 Dreiecke, sobald Wasser im Bild ist; dazu ≈ 3 MB bzw. 1 MB Eckpunktdaten weniger. | nein | klein |

**Optik**

| Kennung | Verbesserung | Wirkung | Kosten je Bild | Aufwand |
|---|---|---|---|---|
| stadt-o1 | Fassaden bekommen Himmelslicht – Schattenseiten nicht mehr dunkelbraun | gross | Praktisch null: Die Sonden-Auswertung (9 Koeffizienten) steht schon im Programm und wird nur nicht mehr mit 0 multipliziert; eine Programmvariante, k… | klein |
| stadt-o2 | Fenster am Tag als spiegelndes Glas statt gelb leuchtender Rechtecke | gross | Etwa 15–20 Rechenschritte je Fassadenpixel, keine zusätzliche Textur; mit stadt-3 entfällt dafür eine Abtastung. | mittel |
| stadt-o3 | Nachtfenster im Shader würfeln: je Gebäude anderes Muster, Helligkeits- und Farbstreuung, einzelne Fenster üb… | gross | Etwa 25 Rechenschritte je Fassadenpixel statt einer 8-fach anisotropen Texturabtastung; spart die Leuchtkarte (−5,3 MB je Fassade, siehe stadt-3). Ke… | mittel |
| stadt-o4 | Innenraum-Vortäuschung an nahen Fassaden (Interior Mapping light) | mittel | Etwa 25–30 Rechenschritte, nur auf Fensterpixeln naher Fassaden, keine Textur. Erlaubt, die Normalenkarte zu streichen (−5,3 MB je Fassade, eine Abta… | gross |
| stadt-o5 | Wasser mit Wellen, Sonnenglitzern und Spiegelung der Skyline | gross | Tag: etwa 15–20 Rechenschritte je Wasserpixel, keine Textur. Nacht: zusätzlich 1 Farbabtastung je Wasserpixel, kein eigener Durchgang und keine Tiefe… | mittel |
| stadt-o6 | Lichtkegel und Lampen: weicher Dunststrahl statt grauem Keil | mittel | Wenige Rechenschritte je Kegelpixel; zusammen mit stadt-6 unterm Strich weniger Pixelarbeit als heute. | klein |
| stadt-o7 | Skyline mit Silhouette: Turmabschlüsse und Flugwarnlichter ohne zusätzliche Zeichenaufrufe | mittel | Etwa +24 Dreiecke je Turm (einige Tausend je Strecke), +1 Zeichenaufruf für die Warnlichter; keine neuen Texturen. | mittel |

### Effekte, Wetter, Schatten

**Leistung**

| Kennung | Maßnahme | Einsparung (laut Befund) | sichtbar | Aufwand |
|---|---|---|---|---|
| fx-1 | Gebackene Schatten: Textur ist RGBA8 + Nearest statt RG8 + Linear (three r160 verwirft die Optionen) | Schritt 1: Hälfte des Speichers der Schatten-Schichten, geschätzt −50 MB (Monaco) bis −145 MB (Spa), Monza −130 MB. Schritt 2 (512²): insgesamt −87 %, Monza ~260 → ~33 MB. Je Pixel weiter 2… | ja | klein |
| fx-2 | Tagregen: Schattenkarte und Abtastung für einen unsichtbaren Schatten abschalten | Bei Tagregen −13…15 Aufrufe und −50…73 Tsd. Dreiecke je Bild (gemessen; ≈ 6 % der Aufrufe, 7–9 % der Dreiecke), −17 Texturabfragen je Bodenpixel im Kasten, kürzere Shader. | kaum | klein |
| fx-3 | Schattenabtastung: 17 Proben je Pixel durch 4 bilinear gewichtete ersetzen | 17 → 4 Texturabfragen je empfangendem Pixel im Kasten (−76 %). Schätzung Handy 1,1 MP, Verfolgerkamera, ~40 % des Bildes Boden im Kasten: ~7,5 Mio. → ~1,8 Mio. Abfragen je Bild. | kaum | klein |
| fx-4 | Eigenes Auto wirft seinen Schatten über die Schattenfigur statt über die echten Teile | Schattendurchgang je Bild: Verfolger ~52,6 → ~17,5 Tsd. Dreiecke, Cockpit ~58 → ~7,5 Tsd., jeweils ~7 Aufrufe weniger (aus den Messwerten abgeleitet) – 7–9 % aller Dreiecke des Bildes. | kaum | klein |
| fx-5 | Eigene Gischt: sehr viel Überblendung für einen schwachen Schleier | Schätzung: (1)–(3) zusammen −50…65 % der überblendeten Pixel der eigenen Gischt (Obergrenze allein −56 % Fläche je begrenztem Teilchen, Menge −42 %). Zeichenaufrufe unverändert (1). | kaum | klein |
| fx-6 | Staub und Rauch: Größengrenze und Nah-Ausblendung fehlen | Deckelt die Spitze: höchstens ~0,07 MP je Teilchen statt bis zu einem ganzen Bild (Schätzung: im Kiesbett bis zu einige Dutzend Bildschirmfüllungen weniger). Im normalen Rennen 0. | kaum | klein |
| fx-7 | Ultra: GTAO-Vorlauf zeichnet Szene und Schattenkarte doppelt | (1) −16 Aufrufe und −57 Tsd. Dreiecke je Bild auf Ultra (gemessen als Verdopplung). (2) geschätzt −30…40 % des Vorlaufs. (3) −125 Aufrufe, −0,68 Mio. Dreiecke, −6 Vollbild-Aufrufe (gemessen… | kaum | klein |
| fx-8 | Schattenkasten enger ziehen (erst nach dem Kontaktschatten) | Fläche mit Schattenabtastung −64…72 %; im Pulk mehrere Aufrufe weniger in der Karte; bei 512²: Karte 8 → 2 MB und ein Viertel der Füllfläche. | kaum | klein |
| fx-9 | Kleinigkeiten: doppelt gezeichnete Effekte, unsichtbare Regenstriche, Schattenkarte im Stand | (a) je −1 Aufruf und zwei Programmprüfungen je Bild, wenn aktiv. (b) −13.900 Eckpunkte im leichten Regen (nachts je Eckpunkt eine Schleife über 8 Lampen). (c) in der Startaufstellung bis −2… | nein | klein |

**Optik**

| Kennung | Verbesserung | Wirkung | Kosten je Bild | Aufwand |
|---|---|---|---|---|
| fx-o1 | Weicher Kontaktschatten unter jedem Auto (alle Grafikstufen) | gross | 1 Zeichenaufruf, ≤ 22 Quads, keine Textur, Pixel nur unter den Autos (je Auto ~3 × 6,5 m). Im Gegenzug möglich: Schattenkarte bei Regen aus (fx-2), K… | mittel |
| fx-o2 | Gebackene Schatten: glatt, schärfer, Sonnenflecken unter Bäumen | gross | (1)–(3) keine je Bild (nur Backen beim Laden, +25 Farbabfragen je Texel); mit fx-1 sogar −50 % Speicher. (4) 1 Texturabfrage auf Halbschatten-Pixeln… | mittel |
| fx-o3 | Echtzeitschatten: Anschluss am Reifen und saubere Kante | klein | Keine; mit fx-3 zusammen −76 % Schattenabfragen. | klein |
| fx-o4 | Gischt mit Form und Struktur statt gleichmäßigem Schleier | mittel | Spart: das Netz bringt ~3–5 Lagen Überblendung nur im Bereich der Fahne statt geschätzt 5–14 Bildschirmfüllungen (fx-5); +1 Zeichenaufruf, 1 kleine T… | mittel |
| fx-o5 | Mehr Leben mit den vorhandenen Partikeln (neue Auslöser, kein neuer Shader) | mittel | Im Ruhezustand 0 (3343). Aktiv: bestehende Aufrufe; mit der Größengrenze aus fx-6 bleibt die Füllfläche gedeckelt. 500 statt 260 Teilchen: +7,7 KB Ho… | klein |
| fx-o6 | Bremsspuren und Reifenspuren | mittel | 1 Zeichenaufruf und ≤ 1200 Dreiecke, sobald die erste Spur liegt; ohne Spuren unsichtbar. Hochladen nur in Bildern mit neuem Segment (wenige hundert… | mittel |
| fx-o7 | Funken als Leuchtstriche statt Punkte | mittel | Gleicher Zeichenaufruf; doppelte Eckpunktzahl (7200 statt 3600), Hochladen ~0,23 statt ~0,12 MB je Bild, nur solange Funken leben; Füllfläche winzig… | klein |

### Spielschleife, CPU, HUD

**Leistung**

| Kennung | Maßnahme | Einsparung (laut Befund) | sichtbar | Aufwand |
|---|---|---|---|---|
| cpu-1 | Überblend-Kopien: rund 420 von 522 Materialien sind Kopien je Autoteil | Materialien Monza 522 → ca. 150 (Schätzung). Materialwechsel je Gegner in mittlerer Stufe 11 → ca. 3, Programmwechsel im Feld ca. −70 % (Schätzung). 132 Geister-Netze weniger. Beim Laden ca… | nein | mittel |
| warm-1 | TV-Kamera hängt allen Halos das ungeklonte Lackmaterial an: 11 zusätzliche Lack-Programme | 11 Programme (F1; F2 je Lackierung entsprechend) von 147–171 – die größten Shader im Spiel. Dazu möglicherweise 4 von 9 Vorwärm-Vollbildern. Ladezeit: Schätzung 0,3–1,5 s beim ersten Laden… | kaum | klein |
| warm-2 | Vorwärmen zeichnet die ganze Szene doppelt und blockiert in einem Stück | Ca. 3 Voll-Durchgänge ohne Sichtkegel-Prüfung je Streckenladen; in Monza mit 1371 Netzen sind das grob 4.000 Zeichenaufrufe (Schätzung). Zusammen mit warm-1 Schätzung 0,2–0,6 s Ladezeit auf… | nein | mittel |
| warm-3 | Ein Lack-Programm je Team: 11 Teams mit eigenem Shader-Code | Weitere ca. 10 Programme im F1-Rennen, bei F2 je nach Feld bis ca. 14, dazu die Schauraum-Fassungen. Ladezeit: Schätzung noch einmal 0,3–1,5 s beim ersten Laden auf dem Handy. | kaum | gross |
| hud-1 | Tacho-Leinwand: 30×/s komplett neu gezeichnet – auch wenn sie unsichtbar ist | Cockpit/TV: 30 unsichtbare Komplett-Zeichnungen je Sekunde entfallen. Verfolger: etwa die Hälfte der Leinwand-Befehle je Neuzeichnen und ein Unschärfe-Durchgang über ca. 0,35–0,47 MP je Akt… | kaum | klein |
| hud-2 | DOM-Schreibarbeit im Takt: versteckte Elemente, Turm per innerHTML, Tacho-Transform je Bild | Je Bild 1 Stil-Schreibzugriff und ca. 5 Zeichenketten weniger auf Geraden; 8×/s 5 DOM-Schreibzugriffe und ca. 25 Knoten-Neuaufbauten weniger. Im Mittel Schätzung unter 0,2 ms je Bild. Neben… | nein | klein |
| hud-3 | Helmrand im Cockpit: drei bildschirmgroße DOM-Ebenen in Geräteauflösung | Bis ca. 3,4 Bildschirmflächen Überblenden je Bild in Geräteauflösung; beim iPhone 16 (2556×1179) sind das ca. 10 MP je Bild und bis ca. 40 MB Ebenenspeicher (Schätzung – Chrome spart leere… | kaum | mittel |
| cpu-2 | Ton: jedes Bild rund 55 Audio-Parameter und rund 30 Wegwerf-Objekte | Audio-Parameter-Aufrufe ca. 55 → ca. 20 je Bild im Mittel; ca. 30 kurzlebige Objekte je Bild weniger. Zeit: Schätzung 0,2–0,5 ms je Bild auf dem Handy. | nein | klein |
| cpu-3 | Lenkrad-Display: 640×320 komplett neu und 819 KB Hochladen alle 0,1 s | Je Aktualisierung ca. 100 Linien und ca. 15 statische Texte weniger; mit 512×256 Hochladen 819 → 524 KB (−36 %); im Stand keine Aktualisierung. Spitze: Schätzung von 1–3 ms auf unter 1 ms a… | nein | klein |
| takt-1 | Bildtakt im Standard aus: 120-Hz-Handys rechnen bis zu 120 Bilder oder ruckeln ungleichmäßig | Auf 120-Hz-Handys bis −50 % gezeichnete Bilder je Sekunde, also halbe CPU- und GPU-Arbeit und weniger Wärme, wenn das Gerät 120 schaffen würde. Im gemessenen Fall 67 → 60 Bilder/s ca. −10 %… | ja | klein |
| cpu-4 | Funken: 3600 Partikel durchlaufen und 115 KB hochgeladen, solange ein einziger lebt | Hochladen 115 KB → typisch unter 20 KB je Bild; Schleife 3600 → wenige hundert Durchläufe. Zeit: Schätzung 0,05–0,2 ms je Bild. Das Feuerwerk (14.000 Partikel, 448 KB je Bild) betrifft nur… | nein | klein |
| cpu-5 | Ideallinie (nur wenn eingeschaltet): alle Pfeile der ganzen Strecke 12×/s neu geschrieben | Monza: 176 KB je Aktualisierung → ca. 17 KB (2,2 → 0,2 MB/s). Nordschleife: 632 KB → ca. 17 KB (7,9 → 0,2 MB/s). Schleife 1.160–4.160 → ca. 110 Durchläufe. | nein | klein |
| mem-1 | Randbefund außerhalb meines Bereichs: Himmel-Würfel belegen ca. 85 MB (Handy) bzw. 150 MB (Desktop) | Sicher: ca. 28 MB (Handy) bzw. 50 MB (Desktop) Tiefenpuffer. Mit Grundhimmel 512²: weitere ca. 16 MB (Handy) bzw. 38 MB (Desktop). Größen aus dem Code berechnet, nicht am Gerät gemessen. | nein | klein |

**Optik**

| Kennung | Verbesserung | Wirkung | Kosten je Bild | Aufwand |
|---|---|---|---|---|
| takt-o1 | Gleichmäßiger Bildtakt als Standard auf Handys | gross | Spart: bis zur Hälfte der gezeichneten Bilder auf 120-Hz-Geräten, weniger Wärme und damit weniger Drosselung nach einigen Minuten. | klein |
| cam-o1 | Kamerawackeln ist weißes Rauschen je Bild | mittel | Keine. | klein |
| cam-o2 | Vignette wächst mit dem Tempo und dunkelt auch die untere Bildmitte ab | mittel | Keine (eine Multiplikation im vorhandenen Finish-Shader). | klein |
| hud-o1 | HUD-Schrift auf hochauflösenden Handys schärfer | klein | Leinwandfläche ×2,25 beim Tacho; zusammen mit hud-1 unter dem Strich immer noch weniger Arbeit als heute. | klein |
| hud-o2 | Helmrand und Visier im Bild-Shader statt als HTML-Ebenen | mittel | Spart (siehe hud-3): bis ca. 3 Bildschirmflächen Überblenden in Geräteauflösung gegen ca. 15 Rechenschritte je Pixel bei Renderauflösung. | mittel |
| lod-o1 | Halos springen nach einem TV-Kamera-Besuch beim Detailstufenwechsel | klein | Spart 11 Shader-Programme (siehe warm-1). | klein |

