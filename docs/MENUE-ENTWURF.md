# Menü neu: Vorschlag vom 30.12.2026 (P43, noch NICHT gebaut)

Auftrag des Nutzers: „Überarbeite das komplette Design/Menüführung/Menü Logik damit es moderner und sinnvoller ist. Mache zuerst ein Vorschlag bevor du alles umbaust“. Umbau erst nach ausdrücklichem Go.

Bilder: `bilder/menue/entwurf1.jpg`, `entwurf2.jpg`, `heute.jpg`. Quelle der Entwürfe: `tools/menue/entwurf/index.html` (Seiten über `#start`, `#rennen` usw.; Schriften und Auto-Bild lagen nur im Arbeitsordner).

## Was heute stört
- Schnelles Spiel: fünf Pflichtseiten mit je einem „Weiter“, auch wenn man nur dasselbe noch einmal fahren will.
- Teams nur als kleine Zeichen ohne Namen; eigene Seite für nur zwei Fahrer, deren Karten die Autos verdecken.
- Nur sechs Strecken gleichzeitig sichtbar, kein Filter.
- Renneinstellungen auf vier Reiter verteilt, jeder fast leer.
- Fahrhilfen, Steuerung und Ideallinie an mehreren Stellen; Einstellungen mit „Fertig“ und X doppelt.
- Rot steht für Auswahl, Schmuck und Hauptaktion zugleich.
- Nach dem Rennen kein Weg zur nächsten Strecke.

## Vorschlag
1. **Start:** letztes Rennen mit einem Tipp noch einmal; darunter Rennen, Zeitfahren, Karriere, F1 Hub. Einstellungen immer oben rechts.
2. **Rennen:** eine Übersicht statt fünf Seiten. Geändert wird nur, was man ändern will. Das Spiel merkt sich alles.
3. **Auto und Fahrer** auf einer Seite, Klassen oben.
4. **Strecke:** Raster mit Umriss und Filter.
5. **Rennen einstellen:** alles auf einer Seite.
6. **Einstellungen:** Seitenleiste, gelten sofort, nur ein Zurück.
7. **Pause:** große Aktionen links, das Häufigste rechts.
8. **Ergebnis:** Menü, Nochmal, Nächste Strecke.
9. Regeln: Rot nur für die eine Hauptaktion, Weiß für „ausgewählt“, keine Ziffern an den Schritten, alles eckig wie bisher.

Neu als Funktion (gibt es heute nicht): letztes Rennen wiederholen, Streckenfilter (Zuletzt, Favoriten, Stadt, Nacht), Schnell ändern in der Pause, Nächste Strecke.

## Wo jede heutige Option hinkommt (nichts entfällt still)
| Heute | Neu |
|---|---|
| Renndauer, Startplatz, Wetter, Schwierigkeit, Ideallinie, Auto-Gas, Bremsassistent | Rennen einstellen |
| Neigen/Touch, Neigung umkehren, Horizont, Touch-Tasten, Kalibrieren, Tastatur/Controller | Einstellungen, Steuerung (Neigen/Touch zusätzlich in der Pause) |
| Grafikstufe, 60 Bilder, Zeitfilter der Klassiker, Bildrate | Einstellungen, Bild (Grafikstufe zusätzlich in der Pause) |
| Musik, Motor, Effekte, Nächstes Lied, Standard | Einstellungen, Ton (und Pause) |
| Sprache, Mitwirkende, Debug-Menü | Einstellungen, Allgemein |
| Strecken laden, RONE Racing, Nordschleife | Einstellungen, Zusatzinhalte |
| Export, Import, Karriere zurücksetzen | Einstellungen, Spielstand |
| Balken Fahrer-Tempo und Auto, Helm | Auto und Fahrer (im Entwurf noch nicht gezeichnet) |
| Vor/hinter dir am Startplatz | neben dem Startplatz (im Entwurf nur der Vordermann) |

## Noch nicht entworfen (nur erste Fassung; Karriere, Hub und Hochformat sind in der zweiten Fassung unten entworfen)
Karriere (Name, Klassen, Saison), F1 Hub, Hochformat. Sie bekämen dieselben Bausteine; der Hub zuerst kürzer (Tabelle, letztes und nächstes Rennen) mit „Alle anzeigen“, technische Statuszeile weg. Eigenes Bild dazu vor deren Umbau.

## Reihenfolge nach dem Go
Start und Rennübersicht, dann Auto/Strecke/Einstellen, dann Einstellungen/Pause/Ergebnis, zuletzt Karriere und Hub. Je Schritt `tools/menue/pruefen.js`, Deutsch und Englisch.

# Zweite Fassung vom 30.12.2026 (P43b, noch NICHT gebaut)

Rückmeldung des Nutzers zur ersten: „Design geht in die richtige Richtung, Gib dir mehr Mühe und schau dir andere spiele und Designs an“.

Bilder: `bilder/menue/vorschlag2_a.jpg` (Start, Laden, Auto, Legenden), `vorschlag2_b.jpg` (Rennen, Einstellungen, Karriere, Hub), `vorschlag2_c.jpg` (Strecke, Rennen einstellen, Pause, Ergebnis), `vorschlag2_hoch.jpg` (Hochformat). Quelle: `tools/menue/entwurf/entwurf2.html`, `teil.css`, `teil.js`; Aufnahme mit `r2.js`. Die Bilder der Autos und Strecken stammen aus dem Spiel und liegen nicht im Repository.

## Was von Vorbildern übernommen wurde (Ideen, keine Inhalte)
- Forza Motorsport, [Royale](https://weareroyale.com/case-studies/forza-motorsport/): räumliches Streckenband mit START-Schild, große Konturschrift, schräge Schnitte.
- Forza, [Territory Studio](https://territorystudio.com/project/forza/): große Kachel mit dem letzten Rennen, Auto groß, Leiste kleiner Autobilder, Leistungsbalken.
- Gran Turismo 7: umständliche Wege wurden kritisiert ([VGC](https://www.videogameschronicle.com/review/gran-turismo-7-2/)), daher alles in höchstens zwei Tipps vom Start.
- F1 25: als überladen kritisiert ([AltChar](https://www.altchar.com/reviews/f1-25-review-a-stunning-racing-game-with-a-few-missteps-as0HF5l0VD4T)), daher je Seite nur eine Hauptaktion.

## Neu gegenüber der ersten Fassung
- Teamfarbe füllt die Seite, großes Auto aus dem Spiel, Balken Fahrer und Auto, Helm.
- Karriere, Hub, Ladebildschirm, Legenden und Hochformat sind entworfen.
- Neue Funktionen: letztes Rennen wiederholen, Streckenfilter und Favoriten, Schnell ändern in der Pause, Nächste Strecke im Ergebnis, „Diese Strecke fahren“ im Hub.

## Beim Einbau beachten
- Balkenwerte, Ergebniszeiten und Karrierestand in den Bildern sind Platzhalter.
- Startplätze: 22, im Entwurf sind es 20.
- Nicht gezeichnet, bleiben erhalten: Karrierestart (Name, 14 Helmfarben), Saison mit Tabelle, Kalender, Niveau, Rennlänge, Regenrisiko; Kalender 2027 und „Daten neu laden“ im Hub; Touch-Tasten verschieben.
- Mehrere Auto- und Streckenbilder je Seite kosten Download; Größe vor dem Einbau messen.

## Umbau (30.12.2026, Version 3.31)
Eingebaut nach dem zweiten Vorschlag. Die Menülogik steht in `index.html` (Funktionen und Zustände mit `m3`, `M3`), das Aussehen in den Klassen unter `.m3s`. Seiten: Start, Rennen, Zeitfahren, Auto und Fahrer, Strecke, Einstellen, Karriere, Neue Karriere, Saison, F1 Hub, Einstellungen, Pause, Ergebnis.
Geprüft: `pruefen.js` in 740x360, 915x412, 1280x720, 412x915 und 360x740 (30 Bildschirme je Größe, 0 Befunde), Klickwege, Controller, Sprachwechsel, Export und Import, Saisonende.
Unverändert geblieben: die Glückwunschseite am Saisonende und die alte Fahrerseite hinter „Helm ansehen“.

## Dritte Fassung (P47, 30.12.2026): andere Führung, LED-Wand wie in 3.30
Anlass (Nutzer): „Ich mag die neue hybrite Führung nicht, mache es anders. Schaue die wie es andere machen. Die LED Wand fand ich gut mit den Animationen auch beim Fahrerwechsel. Werte diese grafisch weiter auf aber lasse die so wie die war“. Nur Entwurf, nichts eingebaut, 3.31 bleibt unveröffentlicht.

**Was andere machen:** Asphalt 8 hat sein Hauptmenü entrümpelt, dem Auto mehr Platz gegeben und alle Rennen an einer Stelle gesammelt (Gameloft-Blog, gelesen). An F1 25 werden verschachtelte Menüs kritisiert, an Forza Motorsport 7 Kacheln und Umwege zur Garage (nur Suchergebnisse, Seiten nicht selbst gelesen).

**Führung:** eine Entscheidung je Seite, immer derselbe Weg.
1. Start: eine Liste (Schnelles Rennen, Karriere, Zeitfahren, F1 Hub, Einstellungen) und „Sofort starten“ mit den letzten Einstellungen.
2. Auto: Teamlogos unten; die Klasse (Formel 1, Formel 2, Kart, Legenden) oben rechts statt auf einer eigenen Seite.
3. Fahrer: Kamerafahrt und Fahrerwechsel wie in 3.30, je Fahrer eine Tafel am Rand, die Autos bleiben frei.
4. Strecke: Band zum Wischen, Umriss und Eckdaten.
5. Rennen: alle Einstellungen auf einer Seite statt in vier Reitern.
Die Schritte oben (Auto, Fahrer, Strecke, Rennen) sind antippbar.

**Fällt gegenüber 3.30 weg:** die eigene Seite für die Klasse, die vier Reiter auf der Rennseite, die Brotkrumen unten.

**LED-Wand (`tools/menue/entwurf3/wand.py`, wendet sich auf die `index.html` von 3.30 an):** doppelte Auflösung, sichtbare Module, Struktur in den Farbflächen, gefüllter Name mit dunklem Saum, Lichtleiste am Fuß, Licht hinter dem gewählten Auto, Randlicht in Teamfarbe. Ablauf, Kamerafahrten und Fahrerwechsel unverändert. Neu sind nur die Kamerablicke für Start und Rennen, im Entwurf auf beiden Seiten mit Auto.

**Offen:** Last der größeren Leinwand am Handy, Anordnung mit Kart und Legenden, Karriere und Zeitfahren im neuen Ablauf, Überlaufprüfung. Werkzeuge im selben Ordner erwarten die Arbeitskopie im Scratchpad.

Bilder zur dritten Fassung: `bilder/menue/entwurf3_seiten.jpg`, `entwurf3_wand_alt_neu.jpg` (links 3.30, rechts neu), Video `entwurf3.mp4`. Beim Einbau noch zu tun: Klassenwahl und graue Schritte brauchen mehr Kontrast vor dem Schriftzug der Wand; Kart, Legenden, Karriere und Zeitfahren in dieser Führung ausarbeiten; Last der größeren Wandzeichnung messen; Überlauf und Klickwege prüfen.

## LED-Wand und spiegelnder Boden (P48, Nutzer 30.12.2026: „grafik bei LED aufwerten, evt effekte oder schönere spiegelung auf dem Boden? SSR“)
Entwurf, nicht im Spiel eingebaut. Bild `bilder/menue/led_spiegelung_alt_neu.jpg` (links 3.30, rechts neu), Video `bilder/menue/led_spiegelung.mp4`.
- **Boden:** Bühne wird mit am Boden gespiegelter Kamera in halber Auflösung gezeichnet und im Bodenshader gelesen; Unschärfe wächst mit dem Abstand zum Boden, dazu wechselnder Glanz, Fugen, Wandlicht und Kontaktschatten. Kein SSR: Das kennt nur, was schon im Bild ist; Unterseiten der Autos und die obere Wand würden fehlen oder flimmern.
- **Wand:** einzelne Leuchtpunkte, Lichtschein, Dunst am Wandfuß, treibende Staubteilchen. Ablauf, Kamerafahrten und Fahrerwechsel wie 3.30.
- **Last je Bild:** Teamwahl 47 auf 44 Aufrufe, Fahrerwahl 81 auf 78, Dreiecke gleich (418.000 und 836.000), weil die doppelte Autokopie entfällt. Dazu kommen das halb aufgelöste Spiegelbild und ein aufwendigerer Bodenshader; Zeit und Wärme sind nur am Handy messbar.
- **Geprüft:** Ferrari, McLaren, F2, Kart, Legenden, Teamwechsel, Fahrerwechsel, Strecken- und Rennseite. **Offen:** Titelbild, Handy.
- **Reihenfolge:** Kopie von 3.30, dann `wand.py`, dann `ssr.py`; Vergleich und Last mit `drei.js`, Video mit `vid.js`.

### Stand Einbau P47 und P48 (30.12.2026)
Eingebaut auf `grafik-modelle`, geprüft bei 915 x 412 (Deutsch und Englisch, je 30 Bildschirme, 0 Befunde), dazu Rennstart (Monza, Kart Wackersdorf), Zeitfahren, Legenden, Fahrerwechsel und Controller. Gegenüber 3.30 entfallen: eigene Klassenseite (Klassen stehen auf der Autoseite), vier Reiter der Rennseite, Brotkrumen unten; Rundenzahl über Pfeile; der Helmtext ist ein Farbpunkt.

## P49: Kategorien und Karriere (Entwurf 30.12.2026, wartet auf Go)
- Kategorien „Womit fährst du?“: vier schräge Felder (Kart, Formel 2, Formel 1, Legenden) mit Spielaufnahmen vor der LED-Wand; das gewählte Feld ist breit und trägt den Knopf „Weiter“.
- Karriere: Name und 14 Helmfarben links, großer Helm in der gewählten Farbe, rechts Rookie (Kart, F2, F1) und Pro.
- Fällt weg: Serienlogos auf den Klassenkacheln, langer Erklärtext (Qualifying, Punkte, Ersetzen eines Fahrers). Neu: Legenden als vierte Kategorie.
- Aufnehmen: `tools/menue/entwurf4/p49.html?s=klasse&an=f1` (kart, f2, leg) oder `?s=karriere&an=rookie&f=rot`.

## Kategorien und Karriere eingebaut (P49, 30.12.2026)
- Go „Beide Seiten einbauen“. Seiten `klasse` und `neu` in `M3P`, Felder aus `m3feld`, Bilder `textures/menue/kl_*.webp` und `helm_<farbe>.webp`.
- Weg: Schnelles Rennen oder Zeitfahren, Kategorie, Auto, Fahrer, Strecke, Rennen. Die Klassenreiter auf der Autoseite entfallen, Legenden sind die vierte Kategorie.
- Prüfen: `tools/menue/pruefen.js` enthält beide Seiten. Bilder: `docs/bilder/menue/p49_eingebaut_*.jpg`.

## Durchsicht aller Seiten (P55, 31.12.2026)
Angesehen: alle Menüseiten quer, 915 × 412. Reihenfolge nach Wirkung.
1. **Kategorien, Karriere-Übersicht:** Standbilder in schrägen Feldern. Neu: ein Film aus dem Spiel über die ganze Seite, die Auswahl wechselt ihn; die Übersicht entfällt.
2. **Streckenauswahl:** kleine Kacheln, Auto ohne Bezug zur Strecke. Neu: Film der Strecke, der Umriss zeichnet sich.
3. **Neue Karriere:** Farbtafel statt Helm. Neu: großer Helm, der die Farbe sofort annimmt.
4. **Saison (Rennen, Tabelle, Kalender):** halbleere Listen auf dunklem Foto. Neu: nächste Strecke groß, Tabelle mit Punktebalken, Kalender als Band.
5. **F1 Hub, Kalender:** Kalenderseite noch im alten Aussehen, sehr kleine Schrift, technische Statuszeilen sichtbar.
6. **Einstellungen:** ordentlich, aber nur graue Balken; Vorschau zeigt nicht, was sich ändert.
7. **Pause, Ergebnis:** tragen schon, brauchen nur den geplanten Ablauf (Platzziffer, dann Liste).

### Regeln für Bewegung
- Antworten auf eine Berührung unter 300 ms, schnell los und weich aus; nur Lage und Deckkraft bewegen; jederzeit unterbrechbar.
- Ein geplanter Ablauf je Seite. Kein Hochschieben und Einblenden auf jedem Teil.
- Bewegung zeigt, was sich geändert hat (Umriss, Punkte, Platz), und wird bei „Bewegung verringern“ abgeschaltet.
- Häufige Aktionen reagieren sofort, ohne Übergang.

## Entwurf 6: zwei neue Richtungen (31.12.2026, wartet auf Entscheidung, nichts eingebaut)
Nutzer: „LERNE NEUE SKILLS UND ANLEITUNGEN WIE MAN GESTALTET. MACHE MIR DANN ANNEHMBARE VORSCHLÄGE STATT DEIN AI SLOP MENÜ“. Quelle in `tools/menue/entwurf6/`, Bilder `docs/bilder/menue/v6_*.jpg`.
- **Plakat:** jede Strecke eine eigene Farbfläche, sehr großer Name, freigestelltes Auto, Fahrbahn mit Randsteinen, Nachbarstrecken als Farbstreifen am Rand. Dazu Übersicht aller Strecken und Seite Fahrzeugklasse.
- **Streckenmodell:** Architekturmodell der Strecke aus den Spieldaten (Gelände, Häuser, Boote, Wald). Je Strecke ein eigenes Modell als fertiges Bild; Häuser aus OpenStreetMap (ODbL, Quelle bei Einbau nennen).
- **Fiele weg:** LED-Wand und sichtbare Filterleiste nur auf der Streckenauswahl (bleiben bei Auto, Fahrer, Rennen), Karriere-Übersicht. Offen: Platz für Upgrades, Nordschleife und Kartstrecken in der Übersicht.
- **Gestaltungsregeln** (Skill `frontend-design`, Vorbilder auf interfaceingame.com): eine mutige Idee, Rest ruhig; helle oder satte Fläche statt dunklem Schleier über einem Screenshot; ein Hauptknopf; Normalschreibung; nichts unter 13 px; keine Etiketten in Großbuchstaben, Pfeile, gleichförmigen Schattenkarten, Neonakzente auf Schwarz. Probe: Passt die Seite zu jedem beliebigen Spiel, ist sie durchgefallen.

## Stand nach Entwurf 6 (31.12.2026)
Plakat verworfen („hässlich“), Streckenmodell gestoppt (Nutzer: „Such anderes Design“). Entwurf 7 geht von der LED-Wand aus, Quelle `tools/menue/entwurf7/`.

## Entwurf 7 „Studio“ (31.12.2026, zu „Such anderes Design“), Go „Ja, Menü so einbauen“, eingebaut am 01.01.2027
- Alle Seiten spielen im vorhandenen 3D-Studio: Die LED-Wand zeigt die gewählte Strecke, das eigene Auto steht davor, beides spiegelt sich im Boden. Bilder: `docs/bilder/menue/e7_strecke.jpg`, `e7_start_klasse.jpg`, Quelle `tools/menue/entwurf7/`.
- Streckenauswahl: Name, eine Datenzeile, Leiste aus Streckenumrissen, ein Knopf in Teamfarbe. Start und Fahrzeugklasse: große Wörterliste, das Auto wechselt mit.
- Fällt weg: Kacheln und schräge Felder, die Karriere-Übersicht (Karriere führt direkt zum nächsten Rennen). Bleibt: LED-Wand mit Animationen, Kamerafahrten, Fahrerwechsel, Teamlogos.
- Bewegung per Code, keine Videos. Bestzeiten im Entwurf sind Platzhalter. Team- und Fahrerwahl, Karriere, Kalender, Einstellungen sind noch nicht im neuen Stil gezeichnet; Last am Handy noch nicht gemessen.

### Entwurf 7, übrige Seiten (31.12.2026)
Nutzer: „Ja, übrige Menüseiten in diesem Stil ausarbeiten“. Fünfzehn Seiten als Bild: `docs/bilder/menue/e7_rennen.jpg`, `e7_karriere.jpg`, `e7_einstellungen.jpg`, Quelle `tools/menue/entwurf7/seiten2.html?<name>`. Nichts eingebaut; Einbau erst nach Go.
- Entfällt: Karriere-Übersicht Kart/F2/F1, Flaggen im Kalender (Streckenumrisse stattdessen).
- Nicht gezeichnet, beim Einbau im selben Aufbau übernehmen: Zusatzinhalte, Spielstand, Allgemein, Fahrer, Ergebnisse und News im Hub, Hub-Kalender mit Filter und „Daten neu laden“, Helmansicht, F2-, Kart- und Legenden-Auswahl.
- Lesbarkeit: Schrift links braucht einen Verlauf von links UND oben; Werte enden vor dem Auto (x unter 500), Einstellungszeilen vor x 650.

### Entwurf 7, eingebaut auf `grafik-modelle` (01.01.2027)
- Alle Menüseiten im neuen Stil, Code: Helfer `s7…`, Stil `.s7`, Seiten `m3…`. Vergleich 3.31 und neu: `docs/bilder/menue/e7_eingebaut_alt_neu.jpg`.
- Entfallen gegenüber 3.31: schräge Felder und Kacheln, Karriere-Übersicht, Flaggen, Kurvenzahl und Umriss groß auf der Streckenseite, Erklärzeilen unter den Schaltern, drei Vorschaubilder der Grafikstufen (das Studio rechts zeigt die Stufe sofort).
- Karriere merkt sich die Auswahl des freien Rennens (`S.frei`) und stellt sie auf der Startseite wieder her.
- Geprüft bei 915 × 412: `pruefen.js` Deutsch und Englisch je 30 Bildschirme, 0 Befunde; `weg.js` a bis e; `mehrfinger.js`; Startseite bis ins laufende Rennen geklickt. Zeichenaufrufe im Menü gleich oder weniger als 3.31 (44 auf 38, Autoseite 44).
- Offen: Test am Handy, Go für `main`.

### Menülogik hinterfragt, 3.33 (Nutzer 01.01.2027: „Die Logik macht kein Sinn“, „Menüs sind komplett random grade“)
Ein Weg, jede Entscheidung genau einmal: **Start → Klasse → Auto und Fahrer → Strecke → Rennen → los.** Zurück geht immer genau einen Schritt zurück.

| Seite | Vorher (3.32) | Jetzt |
|---|---|---|
| Klasse | danach auf der Autoseite noch einmal wählbar | nur hier |
| Auto und Fahrer | Teams teils erst nach Scrollen sichtbar, Fahrer unklar | alle Teams auf einmal, beide Fahrer als zwei Felder nebeneinander, der gewählte ist markiert |
| Strecke | Leiste zum Scrollen | alle Strecken auf einmal als Raster |
| Rennen | mehrere Wege zurück zu Strecke und Auto | „Strecke wechseln“ und „Auto wechseln“ führen hin, „Übernehmen“ und Zurück wieder zur Rennseite |
| Zurück aus der Autoseite | landete nach einem Karrierebesuch in der Karriere | führt zur Klasse, in der Karriere zur Saison |

- **LED-Wand:** eine einzige Wandgrafik (`wallDraw`) für alle Seiten, auch hinter Einstellungen und F1 Hub (läuft dort live weiter) sowie Laden, Pause und Ergebnis (Standbild des Studios, `s7schuss`). Das Streckenbild liegt als schräge Fläche darin, mit denselben Modulen, Leuchtpunkten und demselben Glitch wie beim Teamwechsel (`wallWechsel`, `wallFoto`).
- **Bewegung:** ein Ablauf für jeden Seitenwechsel (`m3rein`): alte Seite geht in 190 ms hinaus, neue kommt gestaffelt herein. Fahrerwechsel immer gleich: Glitch, Helm wechselt in der Mitte, 0,7 s (`WAND_T`).
- **Hänger:** Der Klassenwechsel baute alle Autos der neuen Klasse sofort. Jetzt entsteht das Feld erst beim Aufstellen zum Rennen (`FELD_OFFEN`, `feldBauen`). In der Cloud gemessen: Formel 1 auf Formel 2 1180 auf 256 ms, nur beim ersten Mal.
- **Streckenbilder:** `textures/menue/st_<k>.webp`, 1280 × 518 oder 1280 × 458, aus dem Spiel, ohne fremde Autos, an der markantesten Stelle der Strecke (Kamerablicke in `tools/menue/streckenbilder.md`). Auswahl immer als Kontaktblatt aller Strecken nebeneinander.

## Entwurf 8: Unterbau 3.30, neues Aussehen (01.01.2027, wartet auf Abnahme)
Nutzer: „Die Menülogik und Animationen von da sollen bleiben“, „Kombinierte beides“. Bild: `docs/bilder/menue/e8_neu_auf_3.30.jpg`, Quelle `tools/menue/entwurf8/` (auf eine Kopie von `e6464b9` anwenden: `skin.py`, `fix1.py` bis `fix3.py`, `inl.py`).
- Unverändert aus 3.30: Seitenfolge, Kamerafahrten, Teamschwenk, Fahrerfahrt, Auswahl durch Antippen und weiter nur per Knopf.
- Neu: Schrift Archivo, Schritte als Wörter, ein heller Knopf rechts unten, Start als Wörterliste, gewählte Strecke auf der LED-Wand (Start, Strecke, Rennen), Wand mit doppelter Auflösung und feineren Leuchtpunkten, Auto auch auf der Rennseite.
- Noch nicht gestaltet: Karriere, F1 Hub, Einstellungen, Pause, Ergebnis, Legenden. Nicht geprüft: Englisch, Überlauf, Handy.

### Entwurf 8b (01.01.2027, wartet auf Abnahme)
Nutzer: Strecken auf der ganzen LED-Wand, „Rennen“ umbauen, neue Klassenauswahl mit Legenden als eigener Kategorie, stärkere Spiegelung. Bild: `docs/bilder/menue/e8b_neu_auf_3.30.jpg`; nach `skin.py`, `fix1` bis `fix3` noch `fix4.py` bis `fix6.py` anwenden.
- Start, Klasse, Strecke, Rennen: das Streckenbild füllt die ganze Wand, die Seitenwand ist dort aus. Team und Fahrer behalten die Teamwand.
- Klasse: Wörterliste Kart, Formel 2, Formel 1, Legenden; der Saison/Legenden-Umschalter auf der Teamseite entfällt.
- Rennen: acht Einstellungen als Felder mit Pfeilen, bedient die vorhandenen Knöpfe aus 3.30.
- Boden: weniger deckend, Wand und Auto spiegeln stärker.
- Beim Einbau beachten: `roadSpiegel` braucht `(TH || {}).night`, sonst fehlen die Legenden vor dem ersten Streckenbau.

### Entwurf 8c (01.01.2027)
Rennseite: Auto startbereit mit dem Heck zum Betrachter, dreht beim Öffnen weich hinein, frei neben den Feldern. Danach `fix7.py`, `fix8.py`. Bild: `docs/bilder/menue/e8c_rennen.jpg`.

### Einbau als 3.34 (01.01.2027, nur `grafik-modelle`)
Go des Nutzers („Ja“) für Entwurf 8c. Menü-Code von 3.30 plus die Spielkorrekturen seitdem (Boden unter den Autos, mehrere Finger, leeres Tempo, Fahrerfeld erst beim Rennstart), Entwurf 8c und neuer Streckenladebildschirm. Bild: `docs/bilder/menue/einbau_3.34.jpg`. Klickwege: `tools/menue/entwurf8/weg.js`, `weg3.js`. Die älteren Skripte in `tools/menue/` (pruefen.js, weg.js) passen nur zum 3.33-Menü.

### 3.35 nach dem Handytest (01.01.2027, mit Go auf `main`)
Bild: `docs/bilder/menue/p58_3.35.jpg`. Rennseite vor dem Laden, Ladebildschirm mit großem Streckenlayout, Streckenbilder Melbourne und Barcelona ohne fremde Autos, Wand je Klasse im Stil der Legenden (`wallKlasse`), Auto auf der Streckenseite frei neben dem Text, leichter Dunst im Studio (`SHOW.dunst`), Klassenwechsel ohne langen Hänger. Weiter geht es überall nur über den Knopf. Noch im Aussehen von 3.30: Einstellungen, Pause, Ergebnis, F1 Hub.

### 3.36 (01.01.2027, wartet auf Go für `main`)
- Klassenwahl: Filmstreifen auf der LED-Wand nur noch bei den Legenden (`wallKlasse`), Kart, Formel 2 und Formel 1 ohne. Prüfen: `node tools/menue/klassenwand.js <ordner>`.

### 3.37 (01.01.2027, P60, wartet auf Go für `main`)
Bilder: `docs/bilder/menue/p60_intro.jpg` (Erklärbildschirme), `p60_seiten.jpg` (Seiten und Ladebild).
- Einstellungen, Pause, Ergebnis, Pokal, F1 Hub und Karriereseiten im Aussehen des neuen Menüs (CSS-Block „Übrige Seiten (P60)“).
- Ladebild (`LD3`): Strecke als 3D-Modell mit echten Höhen, dreht langsam (`tempo` .24 rad/s), gezeichnet in einem eigenen Worker. Nach dem Laden wartet `ldWarten` auf einen Tipp, Hinweis unten in der Mitte. Prüfläufe starten ohne Tippen (`?qc`, `?nopre`), mit `&tipp` wie beim Spieler.
- Erklärbildschirme (`INTRO`, `showTierIntro`): je zwei Spielszenen mit einem kurzen Text statt Zeichnungen. Bilder `textures/menue/intro_*.webp`, aufgenommen in Monza (F2) und Barcelona (F1). ERS: Rennansicht mit leuchtender ERS-Taste, Upgrades: die echte Upgrade-Seite, beide auch englisch (`_en`), Aufnahme mit `tools/menue/introbilder.js`. Windschatten: echte Luftschlieren des Spiels, für das Standbild heller gestellt (`tools/menue/windschattenbild.js`).
- Prüfen: `node tools/menue/ladebild.js <ordner>`, `node tools/menue/seiten.js <ordner> [--en] [--nur=set,hub,kar,race]`.
