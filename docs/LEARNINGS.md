# Learnings: Fehler, die sich wiederholt haben (Stand 23.12.2026)

Zuerst lesen, nach jedem Komprimieren und vor jeder neuen Strecke. Neue Fehler hier ergänzen, nicht nur im Arbeitsstand.

## Pflicht nach jedem Komprimieren und vor jeder neuen Strecke (Nutzer 23.12.2026)
1. Diese Datei ganz lesen, dazu das Ende von `STRECKEN-ANLEITUNG.md` (ab „Hintergrund nicht kahl“) und `AUFGABEN.md`.
2. Vor jeder Änderung am Boden, an Farben, Bäumen, Tribünen oder Schatten hier nach dem Stichwort suchen (`grep -i`): Gibt es die Lösung oder den Baustein schon?
3. Farb- und Materialwerte aus einer fertigen Strecke übernehmen (Spielberg `rbr`, Barcelona, Monza), nicht neu probieren.
4. Eine Korrektur an einem gemeinsamen Baustein gilt sofort für alle Strecken und kommt im selben Schritt hier hinein, danach in den Vault.

| Was schiefging | Warum | Was ich ab jetzt tue |
|---|---|---|
| Stellen als fertig gemeldet, die der Nutzer oder der Kritiker sofort bemängelt hat (grober Schotter, schwarzer Fleck, blauer Block) | Nur ein verkleinertes Übersichtsbild angesehen | Jedes Bild auch vergrößert ansehen, unten links/rechts und an Rändern, neben dem Originalfoto. Selbstprüfliste in `STRECKEN-ANLEITUNG.md` komplett abhaken |
| Am Aussehen gedreht (Farbe, Helligkeit), statt die Ursache zu finden | Vermutet statt gemessen | Erst messen, was an der Stelle liegt (Netz, Material, Normale, Textur), dann ändern. Beispiele: Schotter = Grasrelief unter Asphalt; Fleck = Dreiecke mit Normale nach unten; helle Baumsäume = Hintergrund in der Maske |
| Neues verschlechterte etwas anderes (neuer Randbelag zu hell, Kiesel riesig, Büschel weg) | Nach dem Austausch nur die eine Stelle geprüft | Vorher Mittelwert und Korngröße der alten Textur messen und treffen; danach feste Prüfblicke der Strecke rendern und eine zweite Strecke auf Ladefehler |
| Derselbe Fehler auf jeder Strecke neu | Je Strecke Sonderlösungen gebaut | Fehler im gemeinsamen Baustein beheben, Sonderlösungen entfernen |
| Muster über die ganze Fläche gelegt (Bremsspuren quer über die Bahn, Randbelag, Rauschen) | Nicht gefragt, wo es in echt vorkommt | Vor dem Bauen einen Satz notieren: wo, wie groß, warum dort. Dann erst bauen |
| Zu früh zum Kritiker, dadurch viele Runden | Bekannte Funde waren noch offen | Kritiker erst, wenn die eigene Prüfliste ohne offene Punkte ist |
| Zeitangaben („2 bis 4 Stunden“) nicht gehalten | Prüfrunden und neue Wünsche nicht eingerechnet | Restpunkte zählen und nennen; Zeit nur als grobe Schätzung mit dem größten Risiko dazu |
| Viele Baustellen gleichzeitig | Neues begonnen, bevor Altes fertig war | Eine Strecke fertig machen. Neue Wünsche sofort notieren, dann der Reihe nach |

## Technische Fallen
- Netze mit eigener Höhe brauchen `userData.fixed = true`; Lambert ohne Umgebungslicht wirkt fast schwarz, `lam()` nehmen.
- Enden von Streifen immer weich auslaufen lassen; Masken schalten hart.
- Freigestellte Texturen: Lücken gehören in die Maske, unter der Maske muss die Farbe weiterlaufen.
- Schattenvergleiche nie auf Texel runden, sonst Treppen.
- Zwei Spielläufe gleichzeitig: Millisekunden nicht vergleichbar, Leistung immer allein messen.
- **Farbe ändert sich nicht oder springt (23.12.):** erst nachsehen, welcher Shader die Farbe setzt, dann verstellen. Randasphalt: `lam()` entfärbt `TEX.runoff` automatisch (`asphGrau`), wenn die Materialfarbe höchstens 10 % Buntheit hat; der Farbton steht dann in `asphGrau` und muss gleich `fac` in `groundVar` sein. Fünf Probeläufe umsonst, weil nur an der Materialfarbe gedreht wurde.
- **Messfeld prüfen:** vor dem Messen das Feld im Bild ansehen; einmal lag es auf der Nachbarfläche und ergab „neutral“.
- **Messskripte: Kamera selbst setzen (23.12.):** `window.__view` setzt nur `__camFix`; ohne gerendertes Bild steht die Kamera falsch und der Strahl trifft irgendetwas. Vor dem Raycast `camera.position.set(...__camFix.p); lookAt(...__camFix.t); updateMatrixWorld(true)`.
- **Schattenkacheln (`bakeShadows`) enden 100 m neben der Strecke:** der Rand läuft jetzt über 60 m aus; vorher abgeschnittene Baumschatten an Hängen.
- **Sandfarbene Wiese:** zuerst `dryGrass` der Strecke prüfen (Strohanteil), nicht die Tönung.

- **Fotostreifen von der Flanke = Teppich:** Tribünen, die man seitlich sieht, bekommen `crowdEinzeln` (ein Viereck je Person, dreht sich zur Kamera), keine Längs- und Querstreifen übereinander.
- **Welches Objekt färbt diesen Bildpunkt?** Objekte halbierend ausblenden (Messskript x1.js) findet auch Netze, die der Shader verschiebt; ein Raycast tut das nicht.
- **Senkrechte Schürzen mit Bodenmaterial** brauchen Normalen nach oben, sonst erscheinen sie im Gegenlicht als schwarze Schlitze.
- **Neue Konstanten vor ihre erste Verwendung setzen:** `node --check` meldet eine zu späte `const` nicht, das Spiel lädt dann einfach nicht.
- **Gemeinsame Shader geändert = alle Strecken laden (23.12.):** Der Fix gegen schwarze Artefakte zerlegte die Fassaden aller Wahrzeichen, in Spielberg unsichtbar. Nach jeder solchen Änderung `shf.js` auf allen Strecken.
- **Ladezeit = Warten auf Shader:** erst profilen. Alle Varianten vorab mit `renderer.compile` in Auftrag geben (`shaderAnstossen`), dann übersetzt der Treiber gleichzeitig. Neue Kamera- oder Autovarianten müssen dort mit hinein.
- **Dateispeicher:** Dateien liegen mit Prüfsumme in `sw.js`. Nach jeder Änderung an Texturen, Tönen oder Modellen `python tools/dateiliste.py`, sonst bekommen Spieler die alte Fassung.
- **Weiche Übergänge zum Boden an Steigungen prüfen:** Gischt, Rauch und Staub brauchen die Straßenhöhe unter dem Teilchen, nicht die des Autos. Regenbilder immer auch bergauf, bergab und auf Kuppen ansehen.
- **Zu helle Halme, Linien oder Säume im Schatten (23.12.2026):** nicht an Farben drehen. Der Schatten von Gebäuden ist eingebacken (`bakeShadows`); neue Bodenteile (Instanzen, durchsichtige Streifen) brauchen `bakeMat`, sonst stehen sie dort in der Sonne. Gegenprobe: `castShadow` der Sonne aus, ändert sich nichts, ist es der eingebackene Schatten.
- **Heller Bogen oder Geisterlinie in Prüfbildern (23.12.2026):** dieselbe Ansicht mehrmals aufnehmen; verblasst die Linie, ist es ein Nachbild der vorigen Kamera (Lichtschein), kein Baufehler. `probe.py` setzt das jetzt vor jeder Aufnahme zurück.
- **Randsteine orange statt rot, wurmartiges Gras (23.12.2026):** Spiegelung in flacher Sonne bzw. zu starkes Relief (`normalScale` 1,4). Randsteine sind matt (alle Strecken); Gras in Barcelona 0,5 (`GRF`), auf den übrigen Strecken beim Umbau prüfen.
- **Merge nie mit `;` verketten (23.12.2026):** Die Kette lief trotz Konflikt weiter und Konfliktmarken landeten im gepushten Stand. `&&` benutzen und vor jedem Commit `grep -c '^<<<<<<<' index.html` (muss 0 sein) und `node --check`.
- **Nach dem Neubau antwortet die alte Instanz:** beim Neuöffnen einer Strecke auf das Ende des alten Prozesses warten, sonst prüft man den alten Stand.
- **Gemalte Linien im Zickzack (23.12.2026):** `hStrip` nahm am Ende jedes Stücks die Querlage des Anfangs. Bei Streifen mit wechselnder Breite `uGenau: true` setzen und die Textur in Metern auslegen, nicht als Anteil der Breite.
- **Lackflächen und Banden:** farbige Ausläufe im Luftbild bis zur echten Reifenmauer führen; dahinter darf keine Farbe mehr liegen.
- **Kahl trotz Bewuchs:** Bevor mehr gepflanzt wird, Höhe der Pflanzen gegen den gezeichneten Boden messen (Strahl von oben). In Zandvoort waren 90 Sträucher am Hang, alle unter der Erde; drei Läufe mit mehr Dichte halfen deshalb nicht.
- **Automatische Tribünen aus den Laserdaten stecken in eigenen Modellen (Monza 23.12.2026):** Nach jedem eigenen Bauwerk `window.__standGroups` im Umkreis abfragen; fremde Dachstücke im Modell kommen fast immer daher.
- **Asphaltstreifen neben der Strecke:** meist malt die Bodenkarte über `lam` auf den Grasstreifen. `SAFTIG = 2` setzen, dann erst am Belag suchen.
- **Schrift auf Tafeln mit zwei Seiten:** nie eine Fläche mit `DoubleSide`, sondern zwei gedrehte; sonst Spiegelschrift von hinten.
- **Zwischen zwei Strecken angehalten, um nach dem Wochenverbrauch zu fragen (23.12.2026):** falsch. Der Nutzer will, dass ohne Stopp weitergearbeitet wird. Ist der Verbrauch nicht ablesbar: nebenbei fragen, sparsam weiterarbeiten. Halt nur bei 50 %, bei neuer Gestaltung (nur dieser Punkt wartet, der Rest läuft weiter) und vor `main`.
- **Helle Querstreifen auf der Fahrbahn in Kurven am Gefälle (Nutzerfund 23.12.2026, Ungarn Kurve 1):** keine Reifenspur und keine Textur, sondern harte Dreiecksnormalen von `hStrip` (gemessen 3° und 5,5° im Wechsel). Die Glättung gab es seit Zandvoort, sie griff aber nur bei Strecken mit `TRK.bank` (Zandvoort, Madrid) und stand nicht in dieser Liste. Jetzt gilt sie für alle Strecken. Lehre: Jede Korrektur an einem gemeinsamen Baustein sofort für alle Strecken freischalten und hier eintragen.
- **Learnings nach dem Komprimieren nicht gelesen (Nutzer 23.12.2026):** Beim Ungarn-Auslauf lief ich in die oben beschriebene Farbfalle (über 10 % Buntheit wird Sand statt Asphalt), obwohl sie schon hier stand. Darum gibt es jetzt die Pflichtliste oben.
- **Fehlende Texturdatei fällt nicht auf (23.12.2026):** `ROADTEX` von 14 Strecken zeigte auf gelöschte Gratis-Dateien, das Spiel nahm still den Standardbelag. Nach jedem Texturtausch alle Verweise gegen `textures/` prüfen. Vor dem Kritiker `tex.js` je Strecke laufen lassen und `docs/REGELN.md` ganz durchgehen; der Nutzer musste an Bremsspuren- und Texturregel erinnern.
- **Kies: es gibt eine fertige Lösung (Nutzer 24.12.2026):** `KM` 7 (Kachel 7 m) und `kiesHarke` (Harkrillen, Staub, Fahrspuren), gebaut für Zandvoort und dort liegen geblieben. Gilt jetzt für alle Strecken außer dem abgenommenen Spielberg.
- **Kiesbetten sind selten Bänder:** erst das Luftbild ansehen. Dreiecke und Keile als Vielecke bauen (Muster `HUN_BETT`, Umriss muss konvex sein, sonst verschwindet die Fläche fast ganz), Zaun dahinter mit `freierZug(run)`.
- **Fläche liegt im Gelände und Grün sticht durch:** zuerst mit einem Strahl von oben messen, welches Netz höher liegt. Das grobe Geländeband weicht bis 15 cm ab; die Fläche zur Mitte hin um 17 cm anheben, am Rand bündig lassen.
- **Buckel zwischen zwei Streckenteilen einer Schikane:** Höhe kommt vom jeweils nächsten Streckenpunkt. Dort eine eigene glatte Fläche in `surfH` vorgeben (`hunEben`).
- **Kiesflecken hinter den Banden:** kommen aus dem Rotkanal der Bodenkarte (Feldwege). Je Strecke mit `F.kies` außerhalb von WL/WR zählen und auf null setzen.
- **`ZELTE` aus dem Luftbild enthält Fehlerkennungen:** jedes Zelt an einem Foto gegenprüfen.
- **Graubraune Flächen neben hellem Rand:** `fac`/`staub` in `groundVar` sind dunkler als `TEX.runoff` (Spa: Faktor 1,22).
- **Boden prüfen:** Draufsicht des Spiels direkt neben das Luftbild legen (gleicher Ausschnitt). Zeigt zu schmale Ausläufe, falsche Wände und graue Kartenflecken sofort; danach aus Fahrersicht bestätigen.
- **Graue Flecken hinter den Banden:** kommen aus dem Asphaltkanal der Bodenkarte. Außerhalb des Fahrerlagers nullen (Muster `hun` in `flaechenLaden`). Mähstreifen nur, wo das Luftbild sie zeigt (`wild` in `groundVar`).
- **Häuser doppelt:** `umfeld.json` und die `OSM_…`-Listen der Strecke enthalten dieselben Häuser; Einträge unter 6 m Abstand filtern.
- **Hecken und Waldränder:** Merkmal `.he` am Baumplatz (breit, versenkt), sonst Kugeln auf Stielen.
- **Tribünen im Gegenlicht schwarz:** gemeinsamer Werkstoff `standSolidM` war Lambert ohne Umgebungslicht, seit 24.12. `lam` mit `envMapIntensity` .6, gilt für alle Strecken. Prüfblicke immer in beide Fahrtrichtungen zur Sonne aufnehmen.
- **Gebäude fehlt still:** `window.__wzWeg` nach jedem Bau abfragen. **Farbstich:** zuerst im `look` der Strecke suchen. **„steckt in“** ist bei offenen Netzen oft falsch, Abstand zu senkrechten Wänden messen.
- **Relief aus `dFdx`** nur mit stetigen Höhen, sonst Kacheln. **`new THREE.Mesh(null)`** bricht das Laden ab, `undefined` nehmen. **Fahnen im Publikum** werden mitgefärbt, eigene Farbe setzen.
- **Saum oder Aufkleber am Boden unsichtbar (24.12.):** `polygonOffsetFactor` vergleichen; liegt der Belag bei −3, verliert ein Saum mit −2 still. Probe: Werkstoff magenta färben.
- **Tribünenlücken und Sockel (24.12.):** Lücken unter 9 m schließt jetzt `standSchief` mit einer Erdböschung (alle Strecken außer Spielberg). Gebäude an fallendem Boden bis unter das Gelände ziehen, sonst schwarzer Spalt.
- **`TRK.hun`, `TRK.bull`, `TRK.nos` sind Datenobjekte der Strecke (24.12.):** nie blind durch `TRK === TRACKS.x` ersetzen (`const H = TRK.hun` bricht dann den Aufbau ab, Meldung nur mit `probe.py` ohne `--bleib`).
- **Schrift auf dem Boden in flacher Sicht angeschnitten:** Wellen von wenigen Zentimetern verdecken sie; Höhen des Malnetzes glätten und rund 10 cm anheben.
- **`KERBL` und `KERBR` können dieselbe Liste sein:** vor einseitigen Änderungen `slice()`.
- **Gras nur an Grenzen zu Wiese oder Mauer,** zwischen zwei Asphaltsorten nur grauer Staub.
- **Randasphalt wird durch nachträgliche Farbe nicht dunkler (Shanghai 24.12.):** Die Farbe muss schon beim Erzeugen an `lam()` gehen, sonst greift `asphGrau` mit seinem Sockel.
- **Harte Naht im Rasen:** Füllstreifen (`gfm`, Kachel 14 m) und Schmalstreifen (`wM`, 5 m) hatten verschiedenes Korn. Beide gleich einstellen (Muster `gU`), auf anderen Strecken beim Umbau darauf achten.
- **Versenkte Bäume stehen wieder auf Stielen (Ungarn 24.12.):** `snapTreesToGround` hebt jeden Baum auf den Boden. Tiefe in `SENK` eintragen (macht `.he` jetzt selbst). Vor dem Verändern von Breite und Höhe die wirkliche Lage messen.
- **Häuser an unmöglicher Stelle:** Kartenrechtecke unter 45 m² sind Schuppen, keine Wohnhäuser; in den `OSM_…`-Listen ausfiltern.
- **Bauteile an der Boxenmauer** brauchen die Bodenhöhe dort, nicht die am Gebäude (`bo(s)`).
- **Einer Kritik an „falschen“ Asphaltflächen erst das Luftbild gegenüberstellen:** dunkle Flickstücke gibt es wirklich (Ungarn m 2490).
- **Büsche haben zwei Quellen:** `bu` hinter den Banden und `U` neben den Bäumen. Sperrflächen immer in beiden eintragen.
- **Streckenlinie zuerst gegen Luftbild und Karte legen (Montréal 24.12.):** Die alte Linie lag bis 40 m neben der Fahrbahn und die Boxen auf der falschen Seite. Alles andere richtet sich danach, also vor jedem Bau prüfen. Meter je Breitengrad überall gleich ansetzen (110574).
- **Absperrungen aus der Karte:** OpenStreetMap enthält oft Mauern und Zäune (`barrier`); daraus folgen `WL` und `WR` direkt. Antwortet Overpass leer, liefert die OSM-API denselben Ausschnitt.
- **Luftbild richtig lesen:** Ein roter Saum um rote Teile ist Bildschärfung, keine Farbfläche. Weiße Flächen mit Reihen dunkler Löcher sind offene Tribünen. Wasser wird leicht als Wald erkannt.
- **Baumbestand:** als 6-m-Raster aus dem Luftbild (`MTL_WALD`), nicht nach Zufall streuen.
- **Fehlende Seiten im Bausatz:** in `box(...)` von `wzCBau` heißen sie v V u U y Y, nicht x X z Z; sonst fehlt still die falsche Wand.
- **Prüfskripte in einer offenen Strecke:** `window.__K` setzen und `__build` leer überschreiben, sonst bauen sie die Strecke kaputt.
- **Ports beim Prüfen:** Jede Instanz belegt mehrere Ports hintereinander; für die nächste Strecke mindestens vier weitergehen.
- **Rasennaht auf ebenen Strecken (`FLAT`):** Dort gibt es keinen Füllstreifen. Ist der Asphaltauslauf schmaler als der Abstand zur Mauer, liegt die grobe Grundebene frei. Mit Strahlen von oben rundum abtasten (`userData.tile` darf zwischen Fahrbahn und Mauer nie oben liegen).
- **Ist Spielberg unverändert?** Bilder allein täuschen, Bäume und Büsche sind je Bau zufällig. Summe der Eckpunkte aller festen Netze vergleichen.
- **Ausläufe, Kies und Absperrungen messen, nie der Automatik überlassen (24.12.):** Luftbild mit `tools/gelaende/abrollen.py` entlang der Strecke abrollen, Werte in eine Tabelle wie `SPA_RAND` eintragen und in `RAND` anmelden, danach Kies- und Asphaltkanal der Bodenkarte zwischen den Banden abschalten.
- **Schikanen: keine `PAVEZ`-Zone mehr:** Die zweite Bodenfläche lag bis 1 m neben dem Gelände (schwarze Löcher). Stattdessen `RAND`, gemalte Vielecke (`MALFL`) und eine glatte Höhe zwischen den Streckenteilen (`hunEben`, `spaBus`).
- **Fernstufen gleich lang bauen wie die Nahstufe:** ein kürzerer Reifenstapel ließ die Stirnplatte in der Ferne lose schweben.
- **Nebengebäude am Hang:** Sockel bis zum Boden (`zweck` in `bau`), und am Luftbild prüfen, ob der Kartenumriss überhaupt ein Haus ist.
- **`klippf` meldet bei verschmolzenen Netzen oft nur Stoßflächen:** erst aus der Nähe ansehen, dann umbauen.
- **Absperrungen jeder Strecke gegen das abgerollte Luftbild legen (Ungarn 24.12.):** Trotz Draufsicht-Vergleich standen sieben Wände bis zu 18 m zu nah. `abroll.js` + `abrollen.py` zeigt es in einem Bild; Werte in eine Tabelle (`HUN_WAND`, `SPA_RAND`). Nach dem Versetzen Baumabstand zur schrägen Wandlinie prüfen (Filter vor `TAFELN`).
- **Bodenschrift:** Leserichtung am gedrehten Luftbild prüfen; am Hungaroring zeigt die Oberkante zur Fahrbahn.
- **Senkrechte Streifen im Gras steiler Böschungen:** Textur war von oben projiziert; am Hang abwickeln (`hangNetz`, alle Strecken außer Spielberg).
- **Heller Schlitz oder weißer Streifen an Bauten:** meist fehlt ein Stück Rückwand oder Untersicht, der Himmel scheint durch. Glas ohne UV zeigt das ganze Kachelraster.
- **Lücke oder Stufe am Beginn eines freien Zauns (24.12.):** `vStrip` zieht das letzte Wandstück bis zum Punkt i + 1. Dieser Punkt darf für den Aufprall nicht versetzt werden (Schleife ab `a + 1`) und muss auf dem Anfang des freien Zugs liegen. `freierZug` hat dieselbe Zaunhöhe (3,2 m) und Maschenweite wie der Zaun an der Strecke.
- **Gelände neben der Strecke zuerst gegen das amtliche Höhenmodell legen (Suzuka 24.12.):** Steht eine Tribüne auf einem Sockel, ist oft der Hang falsch, nicht die Tribüne. Der Rückhang einer Tribüne kann die dahinterliegende begraben.
- **Gefaltete Grasstreifen in engen Kurven:** Der Streifen überschlägt sich und liegt dann als Wiese über dem Asphalt. Mit einem Strahl von oben suchen und die Dreiecke entfernen (Zähler `__suzFalten`).
- **Boxenende in der Draufsicht ansehen, beide Enden:** Der gemeinsame Boxengenerator baut sonst erfundene Boxen weiter. Bereich je Strecke mit `pit0` und `pitE` begrenzen.
- **Keine zweite Asphaltplatte über die Bodenkarte legen:** Sie sticht in Flecken durch und hat eine andere Helligkeit.
- **Werbetafeln zwischen zwei Streckenteilen** zeigen dem anderen Teil ihre leere Rückseite: dort weglassen.
- **Schmale Bänder vor Schaumblöcken** verschwinden stellenweise dahinter: Versatz aus der Tiefe der Blöcke nehmen.
- **Dunkle oder helle Keile auf Asphalt (Spa 24.12.):** kein Schatten, sondern zwei Flächen auf genau gleicher Höhe. Mit einem Strahl von oben alle Lagen samt Höhe auflisten, die doppelte entfernen.
- **Tribüne aus `STAND_KARTE` fehlt:** eigene Sperrkreise in `KART_X` verdrängen sie; `st:true` setzen und `window.__standWeg` abfragen.
- **Felsnetze:** mindestens 0,65 m vor die Tribünenwand (der Sockel steht 0,3 m vor), Gelände dahinter 1,8 m zurücksetzen, am freien Ende um die Ecke führen und auslaufen lassen. In `standSchief` ist das Kennzeichen für Spa `erdig`, nicht `fels`.
- **Kurze Hänge mit `hangNetz`:** die Glättung schiebt den Fuß über die Leitplanke.
- **Häuser aus `umfeld.json`** können 8 m daneben liegen: Luftbild prüfen, am Hang eine ebene Hoffläche geben (Muster `spaHof`).
- **Gras über den vorderen Sitzreihen:** zwei Nachbartribünen mit je einer freien Böschung; `standSchief` schließt Lücken nur unter 9 m (Spa jetzt 12 m).
- **Ist eine andere Strecke unverändert?** Zufall fest vorgeben (`Math.random` ersetzen), Strecke bauen, Summe aller Eckpunkte mit dem alten Stand vergleichen.
- **Eigene Hilfsskripte mit Vorsilbe** (`spa_…`) ablegen, sonst überschreiben sich Bot und Hauptsitzung.

- **Prüft man wirklich den neuen Stand? (24.12.)** Nach jedem Neubau `S/auf.log` ansehen: Steht dort nichts, antwortet noch die alte Instanz. Gegenprobe: `curl` auf den Port und nach einem neuen Kommentar suchen.
- **Ränge am Hang:** Gras läuft in gleichem Abstand knapp unter den Sitzreihen mit (0,7 m), Seitenneigung flach (0,22). Anteilige Höhe schneidet die Stirnwand schräg an und ergibt lose Dreiecke. Sitze der Randreihen enden innerhalb der Wange.
- **Kartenumrisse (`umfeld.json`, `OSM_…`) am Luftbild prüfen:** in Ungarn waren drei „Häuser“ Tribünen und acht gar nicht vorhanden.
- **`sink().q`:** die ersten beiden Punkte dürfen nicht gleich sein, sonst Loch oder falsche Seite. Metall mit Umgebungslicht wirkt viel greller als der Farbwert, dunkler ansetzen.
- **Weiß auf `TEX.runoff`** braucht über 10 % Buntheit, sonst wird es grau. Reifenmatten bis in den Boden ziehen. Stamm unter der Krone dunkel auslaufen lassen, sonst wirkt er wie ein Stumpf.

- **Gemeinsamer Scratchpad (24.12.):** Bot und Hauptsitzung nie gleiche Skriptnamen; ein Bot-Skript hatte `auf.sh` ersetzt, danach prüfte ich den alten Stand und schloss die Instanz des Bots.
- **Tore und Türen am Hang** auf die Bodenhöhe davor setzen, sonst schweben sie über dem Sockel.

- **Grashügel vor Fels oder Mauer (Spa 24.12.):** Das Bodenraster hat 17-m-Zellen und überspannt Geländeschnitte (bis 4 m zu hoch). Dort `feinBoden` mit einem feinen Rechteck einsetzen, nicht am Fels drehen.
- **Kieskante in Stufen:** Asphalt und Kies überlappen 40 cm; bei gleichem `polygonOffset` liegt je Stück ein anderer oben. Der Asphalt hat jetzt −1,5 (Strecken mit gemessenen Rändern).
- **`MALFL` legt Lackabrieb auf jede Fläche:** auf Asphalt (`d`) sieht das schuppig aus, dort weglassen.
- **Asphaltfläche plötzlich schwarz:** Bodenflächen mit eigener Höhe brauchen `userData.flat = true`, sonst werfen sie beim Einbacken (`bakeShadows`) den Schatten auf das tiefere Raster darunter.
- **Gefaltete Streifen auch in Spa (Bus-Stop):** Wiese und Asphalt lagen bis 20 cm über der gemeinsamen Fläche; Dreiecke im Vieleck entfernen (Zähler `__spaFalten`).
- **Randsteinenden:** flache graue Rampe statt hart endendem Farbfeld; bisher nur Spa, Muster steht vor den Kiesbetten.

- **Zuschauer (24.12.):** Figuren kommen aus `tools/texturen/leute.py`, Gäste auf Balkonen aus `gaesteNetz(L,d)`. Wirkt die Menge orange, sind es Haut und Strohhüte: nur in großer Ferne per `fwidth` entsättigen, nah nie, sonst werden die Hemden grau.
- **„Leere“ graue Tribünen** waren Rückseiten: dunkle Untersicht geben, nicht mehr Publikum.
- **Lange Striche in Kiefern:** Bildkarten von der Kante gesehen; Ausschnitt der Textur ändern, nicht die Dichte.
- **Schwarzer Schlitz an einem Bodensaum:** falsche Dreiecksreihenfolge bei `DoubleSide` (Normale nach unten). Reihenfolge drehen, `DoubleSide` weg.
- **Säume mit `polygonOffset` −6 scheinen durch Reifenmatten:** an deren Vorderkante enden lassen (`BANDFUSS`).
- **Wiese zwischen Rängen** als gleichmäßiger Hang, nicht den Reihen nachführen (Grasstufen, dunkler Keil).
- **Gehölze in der Form mischen** (schlank, breit, niedrig), sonst Reihen gleicher Kuppeln. Gefräste Asphaltfelder haben saubere Kanten.
- **Boxeninneres am Tag** kaum selbst leuchten lassen, Personen davor stellen.
- **Himmel scheint am Ende eines Baus durch:** Boden oder Umgang hinter der letzten Reihe fehlt (Haupttribüne Ungarn).
- **Prüfwerkzeuge:** Raycast über die Szene braucht `r.camera = camera` (Sprites); `trackAt` hat kein `y`, Höhe mit `surfH`; volle Klippliste in `qc-reports/lauf/<strecke>/res.json`. Luftbildursprung je Strecke prüfen (Zandvoort 52.3884, 4.5405). Neue Texturen vor dem Commit einzeln mit `git add` aufnehmen.
- **„Brücken“ aus den Laserdaten unter 5 m Breite sind Kabel oder Werbeportale (Monza 24.12.):** `TRK.ref.bridges` am Luftbild prüfen. Zerstückelte Tribünen aus `TRK.ref.stands` durch eine gemessene ersetzen; `st.u` legt die Blickrichtung fest.
- **Luftbildursprung ist nicht der Wetterort (Monza):** über zwei bekannte Bauten aus OpenStreetMap bestimmen. Monza 45.6234474580131, 9.28658262409052 mit `GRAD=111194.93`.
- **Lackfeld neben Randstein oder Asphalt ausgefranst:** Flächen genau an den Randsteinen enden lassen (1,45 bis 1,5 m), zwei gleich hohe Flächen nie überlappen.
- **`splitter.js`** zählte bis 24.12. auch Flächen ab der Fahrbahnkante (Suzuka 626, Shanghai 609 Fehlalarme); jetzt nur, was wirklich auf die Fahrbahn reicht.
- **Grasrelief 0,5 (`GRF`)** gilt seit 24.12. für alle Strecken außer Spielberg und Ungarn.
- **Bauwerke über breiten Ausläufen:** Fußpunkte von Brücken und Zelten gegen `WL`/`WR` am selben Meter prüfen. Eine feste Zahl aus dem Foto stand in Melbourne vor der Bande im Kies (Brücke m 4525, Zelt m 395). `trackFree` meldet das nicht, `klippf` auch nicht.
- **Werbebanden mit wechselnder Marke:** `vStrip` hat jetzt `opt.zeile(i)`; die Marke wechselt nur an Tafelgrenzen, sonst wird Schrift angeschnitten. Gilt auch, wenn die Maske rundum gesetzt ist.
- **Schwarze oder gespiegelte Tafeln in `wzCBau` (u rechts, v Fahrtrichtung):** Reihenfolge `[u0,y0],[u1,y0],[u1,y1],[u0,y1]` für die Seite, die man in Fahrtrichtung sieht.
- **Zwei Kästen übereinander nie bündig:** 3 bis 5 cm überlappen lassen und an den Stirnseiten einige Zentimeter zurücksetzen, sonst bleibt dort ein flimmernder Streifen.
- **Grüne Baumstämme:** kommen von der Instanzfarbe (Farbton .26 bis .42), nicht von der Stammtextur. Für Eukalypten Tönung fast neutral halten.
- **Dreiecke vorher und nachher nur mit derselben Messung vergleichen:** Die 22 Autos machen im Mittel rund 240.000 bis 320.000 Dreiecke aus und kommen je nach Ferndarstellung verschieden dazu; derselbe Stand ergab einmal 567.000, einmal 627.000. Deshalb zusätzlich ohne Autos messen und den alten Stand noch einmal laufen lassen.
- **Prüfsumme der ausgelieferten Seite** weicht immer von der Datei ab (der Prüfserver ergänzt etwas). Stattdessen nach einem neuen Textstück suchen.
- **`splitter.js` in einer offenen Strecke** braucht sehr lange (über zwei Minuten): im Hintergrund starten.
- **Umfeld ohne Gebäudeliste:** `umfeld.json` hatte für Melbourne keinen Eintrag; Häuser aus OpenStreetMap im Umkreis von 230 m reichen für die Sicht beim Fahren.
- **`RAND.G` zählt ab der Streckenmitte (Monza 24.12.),** solange die Strecke kein `RAND.kante` hat; sonst liegt das Farbband auf der Fahrbahn.
- **Boxenseite komplett am Luftbild abgehen:** In Monza fehlten hinter dem Boxentrakt zwei große Gebäude, die erst dem Kritiker auffielen. Einträge aus `umfeld.json` ohne gebautes Gegenstück prüfen.
- **Heller Himmel zwischen den Stämmen:** Sträucher (`.he`) 24 bis 44 m hinter dem Zaun setzen, nur wo schon Bäume stehen (Muster `__mzHolz`).
- **Aufbauten auf Lackflächen:** Lack liegt bis 20 cm über `placeY`; niedrige Teile sonst unsichtbar.
- **Kies neben Randsteinrampen** erst hinter der Rampe an die Fahrbahn führen, sonst liegt er stückweise darüber.

- **Aufnahmedatum des Luftbilds prüfen (Silverstone 24.12.):** Ein Wayback-Stand „April 2025“ zeigte ein Bild vom 29.06.2018. Datum über die Metadatenabfrage holen, bevor nach dem Bild gebaut wird.
- **Neue Streckenlinie in den alten Spielrahmen drehen,** sonst liegen Wahrzeichen und Kartendaten daneben. OSM-Mittellinie kann bis 2 m neben der Fahrbahnmitte liegen, Start und Ziel sind oft versetzt.
- **Bodenflächen aus Farbsegmentierung:** als Vielecke, gegenseitig ausschneiden (shapely), Gras zwischen Asphalt und Kies schließen (Puffer 3 m, nicht näher als 12 m an der Fahrbahnmitte). Schatten von Tribünen und Dächern werden als Wiese erkannt: Start und Ziel von Hand nachmessen.
- **Draufsicht-Mosaik neben das Luftbild** (`silverstone_mos.py`, `silverstone_paar.py`): findet in Minuten, was 24 Fahrerblicke nicht zeigten.
- **Lücken (`null`) in Wandtabellen** ziehen den Nachbarwert schräg durch Kies und Wiese: über die Lücke hinweg verbinden, den freien Zug danach setzen.
- **Werbetafeln auf Stelzen** stehen alle 120 m, auch in Boxengassen eigener Bauten: dort ausnehmen.

- **Brasilien, São Paulo:** GeoSampa (WMS/WFS der Stadt) liefert Orthofoto, Höhenpunkte, Bäume und Gebäude mit Höhe. Große Ebenen mit `CQL_FILTER` auf Umkreis und Höhe einschränken; so kamen 332 echte Hochhäuser für die Skyline zusammen.
- **Höhenprofil immer gegen das Höhenmodell legen:** Interlagos lag bis 10,6 m daneben. Danach sitzt alles andere von selbst besser.
- **`RAND` greift nur bei `runoffKind: 'gravel'`,** auch wenn es keinen Kies gibt; Kies dann über die Tabelle auf null setzen.
- **Breite Randsteine:** Breite je Streckenpunkt in `KBR` statt fester 1,5 m.
- **Reifenschleife im Montréal-Zweig setzt die Höhe 0:** auf Strecken mit Gefälle nicht übernehmen.
- **Fotoplanen überschreiben die Bandenfarbe:** erst nachsehen, welche Schicht vorn liegt.
- **Höhenraster verschmiert Stützmauern:** ebene Fläche vorgeben, `feinBoden` dazu, das Raster darunter absenken.
- **„… is not a function“ beim Prüfen:** Der Aufbau wurde vorher abgebrochen. Ohne `--bleib` laufen lassen, dann steht die wirkliche Meldung da.
- **Zwei nahe Streckenteile:** Ihre Wiesenstreifen überlagern sich, Lack- und Asphaltflächen sinken darunter. Fläche an den Dreiecken darüber ausrichten, Normalen dabei nicht neu rechnen (sonst Facetten), Bodenschrift auf den höchsten Wert legen. Das Bodenraster unter den Streifen absenken.
- **Lochsuche von oben:** Strahlen im Raster nach unten; kein Treffer = Loch. Eine „Tribüne im Hang“ und helle Dreiecke waren in Wahrheit ein Loch im Boden.
- **Braune Hügel in grüner Gegend:** `LAND_ART` 3 ist trockenes Buschland; 0 nehmen und die Strecke in `FERN_WALD` eintragen.
- **Stadtboden-Kacheln nur dort, wo Häuser stehen,** sonst liegt eine graue Platte am See.
- **Auffälliges erst am Foto prüfen, dann entfernen:** Gittermast und eckiges grünes Lackfeld sahen falsch aus und sind echt.
- **Büsche unter Tribünen:** beide Quellen sperren, `bu` hinter den Banden und `zuBau` im Unterholz neben den Bäumen (Muster Shanghai, Interlagos).
- **Vor dem Vergleich nach einem Merge die Commit-Nummer festhalten:** `origin/grafik-modelle` war inzwischen weitergewandert, eine „verlorene“ Zeile war nur neuer.
- **Merge-Konflikte, bei denen beide Seiten nur eine Strecke ergänzen,** lassen sich wortweise zusammenführen; danach zählen, wie oft `TRACKS.<strecke>` vorher und nachher vorkommt.
- **Hallen eigener Bauten stehen nicht in `inBld`** (Silverstone 24.12.): Büsche aus `bu` steckten in den National-Boxen. Gepflasterte Flächen vor Bauten beim Setzen sperren.
- **`splitter.js` prüft nur echte Vierecke:** Vielecknetze (freie Flächen) ergaben 16 Fehlalarme.
- **Lichte Baumreihen:** ohne Hecke wirken die Kronen wie Kugeln auf Stielen; Muster `__silHolz`.
- **Mappe vor dem Kritiker prüfen (Silverstone 24.12.):** Spielbild und Foto müssen denselben Standort zeigen; zwei A-Funde entstanden nur, weil das Foto der National-Tribüne neben Woodcote lag.
- **Grüne Linien hinter Randsteinen, wo keine hingehören:** `TH.gruen` malt automatisch Grünstreifen samt Halmsaum. Weglassen, sobald das Grün aus gemessenen Flächen (`ct`) kommt. Grasschlitz zwischen Randstein und Fläche: schmales Asphaltband darunter (Muster nach `__mzSaum`).
- **Flächen aus Farberkennung** erst zusammenfassen und glätten (Silverstone: 113 Asphaltstücke wurden 27); bei Wolken eine ältere Aufnahme daneben abrollen.
- **Tabellen per Skript umschreiben:** Ende genau bestimmen, danach `git diff` auf Nachbartabellen prüfen; ein falsches Endzeichen löschte drei Strecken.
- **„mx is not a function“** ist nur die Folge: der Aufbau brach vorher ab (hier ein Index mit Komma).

- **Strahl von oben zur Höhenbestimmung (Interlagos 24.12.):** nur Treffer nahe der erwarteten Höhe (`placeY` ± 0,5 m) gelten lassen; ein fremder Streifen zog eine Böschung 12 m hoch. Flächen auf Tabellen immer am Ende (letzte Zeile) nachmessen.
- **Farbnaht im Infield:** Der schmale Rasenstreifen in Zeile „Grasstreifen `wM`“ hat eigene Farbe und Kachel; je Strecke `TH.groundTint`, `GRF`, Kachel 14 setzen (Muster Interlagos).
- **Blaustich im Asphalt (Montréal 24.12.):** nicht am Belag drehen, sondern `look` der Strecke messen (`sh`, `tint`, `warm`); Asphalt im Bild soll fast neutral sein (Blau höchstens rund 10 über Rot).
- **Seite von Blöcken oder Stapeln an freien Wänden** nach der Auslauffläche bestimmen (`innenP`), nicht nach dem nächsten Streckenpunkt.
- **Kunststoffblöcke waren hohl:** Reihenenden brauchen Stirnflächen (`stirn`, gilt für alle Strecken mit diesen Blöcken).

### Monaco und Montréal (24.12.)
- **`wzCBau(F, at, y0)`: `y0` ist die Grundhöhe.** In Monaco fehlte sie, Startportal und Brücke hatten nur rund 1 m lichte Höhe. Auf Strecken mit Gefälle `ELEV[i]` oder `placeY` übergeben.
- **`surfH` ist zwischen zwei Streckenteilen auf verschiedener Höhe unbrauchbar** (Haarnadelinsel: 10 m zu tief). Dort `ELEV` des nächsten Streckenpunkts nehmen.
- **Uferstreifen mit fester Stützstellenweite (10 m) schneiden Kurven als Sehne ab.** Bei Seitenwechsel des Hafens lag Pflaster quer über der Fahrbahn (m 2292, 2362, 2898), in der Schikane ragte es unter der Bande hervor. Prüfung: alle Dreiecke eigener Bauten gegen die Fahrbahnbreite halten; Zugabe zum Abstand rund 14 × Krümmung.
- **Nachträgliche Mittellinien-Logik löscht `NOWALL`:** eigene Ausnahmen erst danach setzen, sonst bleiben Wandstücke im Scheitel stehen.
- **Schikane mit Notausgang:** Der gemeinsame Baustein (`MC_CHIC`) baut zwei Bögen mit einem Knick dazwischen, dort steht die Wand als Zacke im Auslauf. Eine durchgehende Bande als `…_FREI` setzen und den Zwickel 3 cm unter den Streifen mit deren eigenem Werkstoff füllen; ein zweiter Werkstoff auf gleicher Höhe ergibt Flecken.
- **Pflastertextur an steilen Böschungen wird gezogen:** `stadtStein()` schaltet nach Steigung auf Mauerwerk um und legt beides in Weltmetern aus.
- **Farbe von `TEX.mauer`:** Die Textur ist ockergelb; für grauen Kalkstein die Farbe leicht bläulich ansetzen (`0xa9bcd8`).
- **Kugelbüsche in der Stadt:** durch Baumtafeln ersetzen (`busch()` und `buschNetz()`, drei Netze für alle).
- **Strahltest durch ein Bildpixel:** `__view` braucht alle sechs Werte, sonst ist das Kameraziel `null` und jeder Strahl geht ins Leere.
- **`TypedArray` mit NaN aus halben Aufrufen:** Eine Tafel mit nur einer Seite (`[-.26]`) erzeugte sechs Punkte ohne Zahl; das meldet nur `page_errors` der Prüfläufe, nicht `FEHLER_SEITE`. Beide lesen.
- **Farbe einer Wand ändern:** erst mit einem Strahl Netz und Schicht bestimmen. Die Quaderschicht (`quader`) trägt in Monaco die hellen Hausfassaden; ihr Umfärben machte Kasino und Hôtel de Paris lila, die Kaimauer (`n:mauer`) blieb ocker.
- **`__wzWeg` hat zwei Bedeutungen:** bei `wzABau` die Zahl der entfernten Bäume, bei `wzCNah` eine Liste fehlender Häuser.
- **`sicht.js`:** Mittelpunkte aus den Kartendaten nehmen, nicht schätzen.
- **Fotos vom Zuschauerplatz:** Tribünenseiten der Veranstalter (z. B. gpcanada.ca, „grandstand“) liefern viele Bilder aus jeder Kurve.
- **`fillGroundHoles`** legt auf ebenen, gemessenen Strecken eckige Asphaltflicken in die Wiese; je Strecke abschaltbar (Muster `mtl`).
- **Bemalte Lackfläche schwarz gesprenkelt:** Die Zeichnung füllt nicht das ganze Vieleck; Hintergrund deutlich größer malen.
- **Aufbauten zwischen zwei Streckenteilen** erst gegen den Abstand beider Wände prüfen (Großbildschirm stand in der Bande).

### Shanghai (24.12.)
- **Boxengenerator baut ab `PIT0` (m −300),** auch wenn die echten Boxen kürzer sind: grauer Klotz. Anfang je Strecke aus dem Kartenumriss begrenzen.
- **Abgerolltes Luftbild ist in Haarnadeln gefaltet und führt in die Irre:** dort die Draufsicht mit eingezeichneten Wänden nehmen.
- **Leitplanke oder Beton je Abschnitt:** `wallKind` setzt die ganze Strecke; Ausnahmen über eine Maske wie `chnMauer`.
- **Offene Tribünenstirn:** `userData.stirn = [Seiten]`, Quergang `userData.gang`; beides nur auf Anforderung, andere Strecken unverändert.
- **Dunkle Dachunterseite:** `envMapIntensity` anheben (2,6), nicht selbst leuchten lassen.

### Interlagos und Montréal, Selbstprüfung (24.12.)
- **Boxenfront flimmert am Sockel:** Pfeiler und Sockel hatten deckungsgleiche Seiten; Pfeiler beginnen jetzt auf dem Sockel (alle Strecken außer Spielberg).
- **Werbetafel hinter einer Bremstafel:** jetzt automatisch über `bremsZonen()`, alle Strecken außer Spielberg; im Zweifel gegen `window.__brakeBoards` prüfen.
- **Gelber Lack wirkt ocker:** `TEX.runoff` ist bräunlich; für Gelb rund (5,2 / 4,75 / 0,06), für Marineblau (0,03 / 0,24 / 1,05) mit Rauheit 1, sonst grauer Schleier.
- **Banden vor Reifenstapeln:** Baustein aus Zandvoort, je Strecke nur eine Tabelle (`ZAN_WERB`, `BRA_WERB`).

### Monaco, Kritikerfunde (24.12.)
- **Berge wie Kugelhügel:** Das Fernraster hatte 200-m-Felder und glättete Grate weg. Feineres Raster aus dem Höhenmodell, Fels nach Steigung, sonst Buschwald; danach neben dem Foto prüfen.
- **Fernhäuser am Hang ohne Fenster:** Fotofassade im Shader, nicht einfarbige Kästen. Am Hang talseitig ganze Untergeschosse statt einer hohen Sockelwand (`wzHaus`).
- **Helle Fläche vor einer Hauswand (La Rascasse):** Ein Umriss mit wenigen Ecken ergibt Riesendreiecke, deren Höhe von einer anderen Straße kommt. Fläche in kleine Felder teilen und die Höhe auf die nahe Fahrbahn begrenzen, auch dort, wo die obere Straße näher liegt (sonst Steinpyramiden vor den Häusern der Hafengeraden).
- **Schirmkiefern:** `pinie()` und `pinienNetz()` (gebogener Stamm, Gabelung, Krone aus Nadelballen), alle zusammen zwei Zeichenaufrufe. Bildkarten von der Kante im Shader ausblenden, sonst stehen dunkle Klingen in der Krone.
- **Palmenkronen neben oder unter dem Stamm:** `applyElevation` senkt breite Instanzen auf ihren tiefsten Eckpunkt; die Krone lag am Hang bis 9 m unter dem Stamm. Behoben nur für Monaco (`ch.geometry.userData.tree`). Andere Strecken mit Palmen und Gefälle prüfen (Baku, Jeddah, Miami, Abu Dhabi).
- **Schwarzes Gerät in der Baumkrone:** war der glatte Kern der Platane, der bei schlank skalierten Kronen herausragt; Kern mit Laubbild belegen.
- **Dunkle Blattfetzen am Felsen:** war der Boden zwischen den Kronen, nicht das Laub. Unterwuchs dichter, und vor allem die Normale der bewachsenen Wand nach oben drehen (`Qn`): Im Gegenlicht ist die senkrechte Nordwand schwarz, Farbe allein half nicht aus jedem Blick.
- **Gestrichelte schwarze Linie an jeder Geschossgrenze:** `reliefN` im Fassaden-Shader sieht dort einen Farbsprung und kippt die Normale. Für Monaco läuft das Relief an den Feldgrenzen aus (`FAC_SAUM`); andere Strecken mit `facadeMat` nah an der Bande könnten es ebenso gebrauchen.
- **Gesims endet als Spitze im Leeren:** kleine Rücksprünge (unter 1 m) im Kartenumriss. Punkte aus dem Umriss nehmen, nicht am Gesims drehen.
- **Ladenfotos mit eigener Markise** nicht hinter gebaute Markisen setzen.
- **`muldeNetze()`** läuft nicht für jede Strecke von selbst; nach einem neuen Eintrag in `MULDE` das Höhenprofil quer über den Auslauf messen (hier 21 cm Sprung).
- **Randsteinrampe dunkler als der Auslauf:** denselben Werkstoff wie der Auslaufstreifen verwenden (Klon samt `onBeforeCompile` und `customProgramCacheKey`), nicht an der Farbe drehen.
- **Randlinie, die an eine Fläche geklemmt wird,** ergibt Punkte statt einer Linie; Bereich vorher enden lassen.
- **Ersetzungen per Skript** immer auf genau eine Fundstelle prüfen; eine traf drei fremde Strecken und musste zurückgenommen werden.
- **Skript antwortet nicht nach dem Neuladen:** `ps` nach `probe.py mc` ansehen; fehlt der Prozess, ist der Aufbau abgebrochen (hier eine nicht deklarierte Variable, `node --check` meldet das nicht).

### Mauern, Relief und Bauteile in Wänden (Nutzerfunde Monaco, 24.12.: „Achte auf solche Fehler“)
- **Keile auf Mauern und Hängen (Monaco m 1400, Nutzer: „KEINE DREIECKE“, alle Strecken):** kein Schattenwurf, sondern jedes Dreieck eines leicht verdrehten Wandstücks hatte seine eigene Lichtrichtung (Sprung rund 20°). `wandGlatt()` mittelt sie jetzt an gemeinsamen Eckpunkten, echte Ecken über 48° bleiben scharf; gilt für alle Bodenstreifen und Wände (`userData.strip`) aller Strecken. Eigene Netze mit `computeVertexNormals()` ohne gemeinsame Eckpunkte haben denselben Fehler: geglättete Normalen mitgeben. Messen mit `tools/pruefen/dreiecke.js`; ein sichtbarer Keil heißt: Strecke nicht fertig.
- **Steine wirken auf dem Kopf oder von unten beleuchtet:** Das Relief war auf allen Flächen umgekehrt, die man von ihrer Rückseite sieht (`DoubleSide`); three.js dreht die Tangenten dort doppelt. Gemeinsam behoben in `normal_fragment_begin`, gilt für alle Strecken. Prüfen: Lichtkante muss oben am Stein liegen, Schatten unten; `flipY` und UV zuerst messen (`v` steigt mit der Höhe).
- **Steinart wechselt hart in einer Mauer:** Drei Bausteine (Schürze der Bande `skirtM`, Hangstreifen, `mcTerraceWalls`) lagen abwechselnd vorn, jeder mit eigener Textur und Kachelgröße. Teile, die zusammen eine Mauer bilden, bekommen denselben Werkstoff in Weltmetern (`stadtStein`).
- **Gesims, Pfeiler oder Büsche stecken stückweise in einer Wand:** Beide folgen verschiedenen Stützstellen. Vorsprung größer als die Sehnenabweichung (0,3 m statt 0,12 m), Enden an Pfeilern schließen, keine Büsche ohne Beet an die Wand hängen.
- **Vor dem Zeigen** jedes Bild vergrößert auf Mauern, Übergänge und Hintergrund ansehen und je Strecke einen Rundgang alle 40 m in beide Richtungen machen; drei Fehler standen in Bildern, die ich als gut gemeldet hatte.

### Nachtlicht, Lampen, Bewegtes (24.12.)
- **Flutlicht ist ein Richtungslicht und trifft sonst alles gleich hell:** Abnahme mit Abstand und Höhe über `nachtLicht()`, gilt für alle Strecken mit `night: true`; danach mit `nachthell.py` messen.
- **Beim Umbau gehen bewegte Teile leicht verloren** (Riesenrad Singapur stand still): nach jedem Umbau `BW`, `FLYER`, `WHEEL_ROT` prüfen, zwei Bilder zu verschiedenen Zeiten vergleichen.
- **Koordinaten in Bereichen mit `B.ort` sind lokal,** eigene Netze (Strahlen, Ballons) brauchen Weltkoordinaten; die Lichtstrahlen standen deshalb 900 m falsch.
- **Lampen:** `strahlerMat` und `lampenFeld` statt gemalter Tafel, nach unten geneigt; Lichthof fast neutral und mit begrenzter Reichweite, sonst wird er in der Ferne zur Wolke.
- **Helle Hauswand direkt an der Bande:** Abnahme mit Abstand reicht dort nicht. Bauten aus `wzABau` (`nlBau`) bekommen in `nachtMat` nur gut ein Drittel des Flutlichts, weil die Strahler auf die Fahrbahn zielen; gilt für alle Nachtstrecken. `B.flut` bleibt davon unberührt.
- **Keil auf angestrahlten Bauteilen:** `B.flut` mit einer Funktion je Eckpunkt statt einem Wert je Stück.
- **Lichthof ohne Lampe:** `raeume` entfernte Lampen neben Gebäuden; `userData.bleibt` schützt sie. Lichthöfe brauchen eine Abstrahlrichtung.
- **Skyline eintönig:** `krone(...)` setzt Lichtkanten, Kronenbänder oder Leuchtschilder; Türme kommen aus `W.T` und `B.ferne`, beide bedenken. Angestrahlte Vollflächen als Krone wirkten wie goldene Klötze.
- **Textersetzung per Skript kann still fehlschlagen:** Fundstellen zählen und danach `git diff` ansehen.

- **Fahrbahn nachts fleckig (Las Vegas, Jeddah, Katar 25.12.):** Starke additive Lichtflecken bei schwachem Flutlicht. Flecken fast abschalten, `flood` 7 bis 9, danach den Weißabgleich neu messen (die Flecken hatten eine eigene Farbe).
- **Farbstich kommt nach einem Lichtumbau zurück (Singapur 25.12.):** Der Belag war blau angelegt und wurde nur von starken Lichtflecken neutral überdeckt. Nach jeder Änderung an Lichtflecken oder Flutlicht alle Nachtstrecken neu messen (`weiss.js`), auch den Randstreifen neben der weißen Linie ansehen, nicht nur die Fahrbahn.
- **Nachthimmel blau nach dem Weißabgleich:** `TH.abend = [1, .9]` setzen und `look.lift` neutral stellen.
- **Banden und Mauern auf der lichtabgewandten Seite schwarz:** schwaches Eigenleuchten mit derselben Textur, gilt für alle Nachtstrecken. Masten brauchen leichte Eigenhelligkeit, sonst schweben die Lampen.
- **Dachkasten ragt frei in die Luft (Baku m 1780, 25.12.):** `flach` prüfte nur den Mittelpunkt. Dachaufbau schrumpft jetzt, bis er ganz auf dem Dach liegt, sonst entfällt er (alle Strecken).

### Gemeinsame Bausteine und Spielberg (25.12.)
- **Dunkel gesprenkelter Hang in Spielberg nach `wandGlatt()`:** Bodenschürzen und Wiesenstreifen tragen absichtlich eine nach oben zeigende Lichtrichtung; das Glätten hatte sie überschrieben. Es fasst jetzt nur noch rohe, flache Normalen an (`window.__wandBewusst` zählt die ausgelassenen).
- **Nach jeder Änderung an einem gemeinsamen Baustein Spielberg gegen die abgenommene Fassung legen:** eigener Arbeitsordner mit `origin/main`, dieselben Blicke, links alt, rechts neu. Ein Blick nur auf den neuen Stand hatte den Fehler nicht gezeigt.
- **Weißabgleich in zwei Schritten:** heller Stich über `look.tint`, Reststich der Fahrbahn über `t` in `ASPH_X`; danach neu messen, nie nach Gefühl.
- **Schleifen mit `while read`:** Unterbefehle immer mit `</dev/null`, sonst endet die Schleife nach dem ersten Eintrag.

### Cockpit und Halo (Nutzerfund 25.12.)
- **Nichts still entfernen, was der Nutzer kennt:** Das halbdurchsichtige Halo wurde am 23.12. wegen weißer Bögen auf Deckkraft 0 gestellt; der Nutzer hat es sofort vermisst. Bildfehler an der Ursache beheben (hier: Lack spiegelte den Himmel), jetzt feste dunkle Farbe ohne Spiegelung (`haloGhostMat`).
- **Deckkraft wirkt vor hellem Himmel viel schwächer als erwartet,** weil vor der Bildabstimmung gemischt wird; vor dunklem Wald dagegen stark. Immer vor Himmel, Wald und bei Nacht ansehen.
- **Prüfen je Team:** Halofarben der Lackierung (Alpine pink) leuchten nachts, deshalb zu Schwarz gemischt.
- **Cockpit prüfen:** `F1DRV=LEC F1SER=f1` vor dem Öffnen der Strecke setzen, dann `tools/pruefen/cockpit.js`; im laufenden Rennen den Fahrer nicht wechseln.

- **Kein Stoff im Cockpit (Nutzer 25.12.):** Der Kopfschutz links und rechts war mit Handschuhgewebe und Naht bezogen. In echt ist es Schaum unter einer glatten Hülle: matt, ohne Gewebe, ohne Naht. Material eines Bauteils vor dem Bauen klären, nicht die nächstliegende Textur nehmen.

### Bewegte Umgebung (25.12.)
- **Bewegtes steht still, obwohl der Code läuft:** `mergeGroups` verschmilzt Teile aus `wzCBau` und wirft die bewegten Netze weg (Jollen in Melbourne). Nach jedem Einbau `BW[i][0].parent` prüfen; besser Bewegung im Shader (`fahnenNetz`, `gleiter`/`gleitNetz`, `wehMat`, `schaukelMat`), ein Zeichenaufruf für alle.
- **Fahnen wirken steif,** wenn nur die Form wellt: Licht und Schatten der Falten wandern jetzt in `wehMat` mit.
- **Prüfen:** zwei Bilder im Abstand; `WELLE_T` läuft nach der echten Uhr, `bewegtTick` lässt sich vorspulen.
- **Nur Bewegtes, das es dort gibt:** In Miami stehen die Boote in echt auf gemaltem Wasser, also still.

### Abu Dhabi (25.12.)
- **„Ebene“ Strecke vor dem Bauen gegen echte Höhen halten:** Abu Dhabi galt als `FLAT`. Die Höhen aus den Positionsdaten (OpenF1) zeigen an Kurve 2 bis 4 eine Kuppe von rund 10 m. Satellitenhöhenmodelle helfen dort nicht, sie enthalten Bauten.
- **Nach dem Einschalten von Höhen (`ELEV`) auf einer bisher ebenen Strecke:** Alle gemalten Flächen mit fester Höhe verschwinden unter der Kuppe (Zeichnungen, Schriften, Betonkanten). Sie brauchen ein Raster von 2,5 m auf `surfH`. Außerdem baut das Spiel dann den Grasstreifen `gfm`, der über Lackflächen liegt.
- **Dunkle Dreiecke auf der Fahrbahn:** Auslauffläche und Fahrbahn lagen auf gleicher Höhe. Auslauf 8 mm bis 28 mm darunter, dazu `polygonOffset` 1.
- **Klötze am Horizont:** Die gezeichnete Horizontlinie ergab bei grober Stützweite rotbraune Kästen. Fein stützen (3000 Punkte), Bauten gestuft, Wipfel unregelmäßig, kleine Fensterlichter.
- **Weiße Wände nachts:** Die Flächen am Hotel waren heller als die Fahrbahn. Weiß (f1f1ee) erscheint im Flutlicht mit 164 bis 182, bei 0xbcbcb8 liegt es deutlich darunter; mit `nachthell.py` nachmessen.
- **`nachthell.py` bei Dämmerung:** Der Himmel ist dort in echt heller als die Bahn und wird rot markiert; nur Bauten und Boden werten.
- **`klippf` und `klippd` melden am Hotel 266 Mal „flimmern“ (m 4450): Fehlalarm.** Geschossbänder und geschlossene Fassade (`wandfeld`) liegen in einer Ebene und im selben Material, `ohneBruecke` zeichnet je Stelle nur eines davon. Vor einer Änderung erst nachsehen, ob beide Flächen dort überhaupt gezeichnet werden; ein Versatz von 3 cm an der falschen Stelle änderte nichts und wurde zurückgenommen.
- **Freier Zug statt Wandtabelle an spitzen Auslaufecken:** Wo der Auslauf im Luftbild eine Ecke hat, macht `WR` je Streckenpunkt eine gezackte Bande. Bereich in `YAS_OFFEN` öffnen und die Bande als `YAS_ZUG` mit Koordinaten führen.
- **Kartenhäuser ohne Gegenstück im Luftbild** (`umfeld.json`): in Abu Dhabi mehrere; vor dem Bauen löschen, echte Bauten mit eigener Liste setzen.
- **Fotos aus Zuschauersicht je Block** (gpdestinations.com, Tribünenseiten) zeigen fast jede Kurve des Kurses; Zustand und Aufnahmejahr prüfen.
- **Skripte für `dauer.sh js`:** Spielvariablen sind nur in `window.__stkEval('…')` sichtbar, sonst ReferenceError.
- **Feines Bodenraster verdoppelt die Dreiecke:** Ein Raster mit fester Kantenlänge über alle großen Flächen kostete 430.000 Dreiecke. Jetzt wird eine Kante nur geteilt, wenn die Gerade mehr als 3 mm vom Gelände abweicht; der Rest bleibt grob. Entscheidung immer je Kante treffen, dann gibt es keine Risse zum Nachbarn. Nach jedem Netzumbau Dreiecke je Werkstoff zählen, nicht erst am Ende.
- **Lochsuche trifft die Wandlinie:** Strahlen genau auf der Bande melden Löcher, die keine sind; die Stelle aus Fahrersicht ansehen.
- **Graben hinter den Banden und vor der Boxengasse, sobald eine ebene Strecke Höhen bekommt:** `groundY` senkt das Bodenraster neben der Strecke um 4 m (`LOWER`), weil dort sonst ein Geländeband darüber liegt. Auf Strecken ohne dieses Band entsteht ein offener Graben. In Abu Dhabi beträgt die Absenkung jetzt 6 cm (an der Kuppe gut 1 m). Prüfen: Boxengasse von innen ansehen und den Boden bis 75 m neben der Strecke flächig mit Strahlen von oben abtasten, nicht nur zwischen den Banden.
- **Zerfranste Randstein- oder Lackflicken in der Wiese:** kommen von `fillGroundHoles` (`userData.holeFill`), das eine schmale Lücke mit dem Werkstoff des nächsten Nachbarn füllt, hier dem Randstein. Bei gemessenen Flächen je Strecke abschalten (Montréal, Abu Dhabi) und danach mit Strahlen nachmessen, dass wirklich kein Loch bleibt. `ecken.js`, `klippf` und der Rundgang hatten es nicht gemeldet, erst die Draufsicht zeigte es deutlich.

### Monaco-Rundgang (25.12.)
- **Glasfront wird schwarz oder zeigt ein enges Gitter:** `zimmerGlas` erwartet eigene UV-Werte. In `wzCBau` liegen sie in Metern, deshalb `g.userData.uvF = e => [(e[0] + 400) / 18, (e[1] + 7.4) / 14.4]` setzen.
- **Meldungsliste vergleichen ersetzt nicht das Ansehen:** „dieselben Stellen wie zuvor“ hätte die offenen Türnischen im Tunnel (Sturzunterseite fehlte, Himmel schien durch) verdeckt. Jede Meldung aus Fahrersicht ansehen, Nischen immer mit fünf Flächen bauen.
- **Schwebender dunkler Kasten in der Ferne** kann eine Werbetafel von der Kante sein: erst aus einem zweiten Blick ansehen, dann ändern. Fehlende Buchstaben auf Tafeln sind in Übersichtsblättern oft nur Bildkanten oder Zaunpfosten.

- **Eingeschnürte Stämme oder Rohre:** Der Hilfsvektor für den Querschnitt sprang bei steiler Richtung um. Querschnitt von Ring zu Ring mitführen (`rohr` in `pinienNetz`).
- **Portal oder Brücke neben einer Stützmauer:** Füße unter die Straßenhöhe verlängern (`ab` in `fuss`), auch von der unteren Straße ansehen.

### Ungarn-Rundgang (25.12.)
- **Böschung wie Kunstrasen:** Relief der gemeinsamen Böschungen (`BOESCH`) stand auf 1,8, jetzt 0,55 (alle außer Spielberg). Bei grellem Gras zuerst `normalScale` ansehen, nicht die Farbe.
- **Graues Rechteck am Ende eines Kiesbetts:** Der Sperrbereich für den Rasenstreifen war 7 m länger als das Bett. Nach jedem Kiesbett beide Enden von oben ansehen. Dieselbe Bedingung steht für Streifen und Saum getrennt, beide ändern.

### Barcelona-Rundgang (25.12.)
- **Braune Striche in Lackflächen:** halb versunkene Grasbüschel, kein Loch im Netz. Büschel meiden jetzt alle Vielecke aus `MALFL` (alle Strecken außer Spielberg, Zähler `__lackBueschel`; Barcelona 8.166 weniger). Eingrenzen: Instanznetze im Umkreis ausblenden und dieselbe Ansicht noch einmal aufnehmen.

### Abu Dhabi, Kritikerfunde (25.12.)
- **Auslauf wirkt wie Holzbretter:** Beton-Kachel, flach gesehen. `TEX.runoff` mit über 10 % Buntheit nehmen.
- **Glatte graue Fläche hinter dem Zaun:** kommt aus dem Asphaltkanal der Bodenkarte (`fac` in `groundVar`), nicht vom Belag. In Abu Dhabi dort sandig gemischt; bei einer Änderung je Strecke den `customProgramCacheKey` mit ändern.
- **Lücke vor dem Randsteinanfang:** Lackband unter das spitz auslaufende Ende führen, nicht davor enden lassen.
- **Brücken und Stege** an beiden Enden mit Turm oder Stütze abschließen, Stirnseiten langer Gebäude immer eigens gestalten: Man fährt darauf zu.
- **Fangzaun in der Ferne milchig:** Farbe dunkler und Deckkraft rund 0,7, bei Monaco 0,6.
- **Bauten ohne `wzABau`** bekommen das gedämpfte Nachtlicht (`nlBau`) nicht von selbst; weiße Planendächer nachts abdunkeln, dabei nicht überkorrigieren.

### Las Vegas (25.12.)
- **Nachtlicht von der Seite macht Fassaden heller als die Bahn:** Das Flutlicht kam schräg. `TH.fluDir` stellt die Richtung je Strecke ein (Las Vegas fast senkrecht). Danach werden senkrechte Teile an der Strecke (Zaun, Masten, Publikum) zu dunkel und brauchen ein schwaches Eigenleuchten mit derselben Textur.
- **Erst die Bahn heller, dann die Fassaden dunkler:** Fassaden nur abzudunkeln machte den ganzen Strip stumpf. `flood` 9 und danach nur die wenigen Bauten, die `nachthell.py` noch rot zeigt.
- **Leuchtschriften in der Umgebungskarte färben Metall:** Zäune und Masten wurden rosa. Neon aus der Spiegelung nehmen, nicht an der Metallfarbe drehen.
- **Lichtsäule (Luxor):** sehr geringe Kraft und nach oben auslaufend, sonst steht ein weißer Balken am Himmel.
- **Boxengasse mit Gehwegplatten:** Pflaster kam aus zwei Quellen, dem Gehwegstreifen und der Bodenkarte. Beide aussparen; nach dem ersten Eingriff lag das zweite noch darunter.
- **Tribünen auf Straßen sind Gerüste:** `luft` in `buildStand` samt Stützen und dunkler Untersicht; die geschlossene Wange schwebte als Platte.
- **Lampen auf langen Traversen:** Standorte mit `hinterBande` prüfen, nicht mit `trackFree`; sonst fehlen ganze Abschnitte oder Masten stehen vor der Bande.
- **`inBld` gibt es im Hotelblock nicht:** Punkt-in-Umriss gegen `OSM_VEGAS` rechnen.
- **Felsen aus gestapelten Blöcken** zeigten 1362 Keile: Normalen an gemeinsamen Punkten mitteln (jetzt 3 Meldungen).
- **Lackfeld neben der weißen Randlinie:** 1,6 m breiten Streifen im Malbild freihalten, sonst übermalt das Feld die Linie.
- **Schmale Verkleidungen an Brücken:** Folie, Pfosten und Handlauf hatten dieselbe Außenebene, `klippf` meldete 75 Mal „flimmern“. Jede Lage um 1 bis 3 cm versetzen und in die Platte einlassen.
- **Vorgabe „heutiger Stand“ bei Hotels:** Luftbild und Pressefotos nennen Abriss und Neubau (Mirage, Hard Rock); erst Datum klären, dann bauen.
- **Blicke mit `vgs_v.sh`/`dauer.sh`:** nach einem Containerneustart zuerst `git status` und die Ergebnisdateien ansehen, Teilergebnisse waren noch da.
- **Seite der Lichttraverse je Abschnitt am Foto ablesen:** An der Sphere-Kurve stand sie zuerst auf der falschen Seite; danach passte der Blick sofort zum Foto.
- **Boxenausfahrt immer aus der Boxengasse ansehen:** Eine freie Bande (`FREI`) schloss die Ausfahrt mit einer Querwand, von der Strecke aus fiel nur die verzerrte Schrift auf. `ecken`, `klippf` und Lochsuche melden so etwas nicht.
- **Farbe von Wasserspielen am Nachtfoto prüfen:** Die Fontänen waren kaltweiß, in echt sind sie goldweiß angestrahlt.
- **Boxenfront unter einer Vorkragung nachts schwarz:** `boxLicht(m)` gibt Pfeilern und Kommandoständen schwaches Eigenlicht.
- **Ferne Glasfassaden** brauchen Gruppen erleuchteter Fenster statt einer grauen Fläche.
- **Weiße Bodenmarkierungen** bei `TH.flood > 5` dunkler ansetzen, sonst überstrahlen sie.
- **Tafelreihen** immer auf einer ganzen Tafel enden lassen.
- **Palmenkronen** brauchen 5 bis 7 m Abstand zu Tribünen.

- **Fenster rauschen in der Ferne:** Zufallszahl im Shader nie aus einem interpolierten Wert ohne Runden bilden (`floor(vI + .5)`).
- **Weiße Randlinie eckig in engen Kurven:** `hStrip` zieht 2-m-Sehnen; Option `fein` teilt sie als Bogen, gilt für die Randlinien aller Strecken außer Spielberg.
- **Tribünen nachts von hinten schwarz:** Gerüst und Publikum mit `boxLicht(…, .1)` schwach sichtbar machen, sonst schneiden sie Gebäude dahinter ab.
- **Unsichtbaren Verdecker finden:** Objekte halbierend ausblenden, nicht nur Raycast.

- **„Boxengasse ist zu“ falsch gemeldet (Nutzerfund 25.12.):** Messstrahlen quer zur Strecke übersehen eine Ausfahrt, die sich schräg nach hinten öffnet. `boxendicht.js` flutet jetzt vom Asphalt aus und wurde mit entfernter Bande gegengeprüft. Jedes Prüfskript zuerst an einem bekannten Fehler testen und Ein- und Ausfahrt immer selbst ansehen.
- **Dunkler Boden nachts vor einem Gebäude** ist meist die Abnahme des Flutlichts, kein Bauschatten: Gegenprobe `BAKE.u.bakeOn.value = 0`.
- **Vor neuem Bewegtem prüfen, ob es das schon gibt** (Bellagio hatte zwei Fontänen übereinander). Lackierte Bleche: `bauStruktur(m, 4)`.
- **Bilder für ein Blatt neu benennen oder vorher löschen;** gleiche Namen zeigten alte Aufnahmen.

### Hänge, Brücken und Tafeln, gemeinsam (25.12.)
- **Büsche am Hang schweben talseitig:** Die Höhe galt nur für die Mitte. Jetzt nach dem tiefsten Boden unter dem Rand (`userData.busch`, Zähler `__buschHang`), alle Strecken außer Spielberg.
- **Laub ragt durch Werbetafeln:** Der Abstand muss den Kronenradius decken (jetzt 8,5 m).
- **Brücke von unten:** Werkstoff mit einem Strahl nach oben von der Streckenmitte bestimmen, nicht raten. `unterLicht` am Tag: .3 bei hellem Stahl, .38 bei glattem Grau, .5 mit Plattentextur; .55 wirkt weiß. Bündig stoßende Trägerflächen fransen aus, 20 cm überlappen.
- **Harte Asphaltkante erst am Luftbild prüfen:** Shanghai m 2660 ist echt.
- **`userData.tree` tragen auch Laubbäume, `raeum` dazu nur Palmen:** Ausnahmen für Palmen an beide Merkmale binden, sonst ändert sich Spielberg. Palmenkronen bleiben jetzt auf allen Strecken am Stamm.
- **Leuchten scheinen nachts frei am Himmel zu hängen:** Die Decke darüber ist völlig schwarz (Singapur m 1385). Decke mit `B.flut` knapp sichtbar machen.

### Nordschleife (25.12.)
- **Senkrechte Graswand mit Falten zwischen zwei Streckenteilen:** Beide Äste liegen nah und verschieden hoch, die Höhe springt in der Mitte (`mulde` hilft nur in einer Kurve). Muster `nosZwischen()`: Höhe von Zaun zu Zaun nach Abstand mischen, an den Enden über 60 m auslaufen. Suchen: Höhenunterschied benachbarter Bodenpunkte dort, wo der nächste Streckenpunkt wechselt.
- **Spielinstanz stirbt still beim Aufbau:** `log.txt` bleibt leer, der Zeichenprozess fehlt in `ps`: Speicher war voll. Vor dem Öffnen mindestens 5 GB frei abwarten; danach alte `probe.py` prüfen.
- **Prüfskripte in offener Strecke:** `splitter.js`, `tex.js` und `klippf.js` bauen sonst neu; `__K`, `__build` und `__race` leer vorgeben.
- **Lange Strecke, viel Wald:** Baumart und Höhe als Lauflängen im 6-m-Band ablegen (72 KB für 20 km), nicht als Liste.
- **Grasbüschel auf großen ebenen Wiesen** (Karussell innen) liegen als dunkle Bögen: dort weglassen.
- **Zuschauer an der Strecke:** Abstand zu Streckenposten halten (`trackGroup.userData.posten`).
- **Klipp-Prüfung meldet 0, prüft aber fast nichts:** Auf der langen Strecke sind ferne Netze ausgeblendet. Vor dem Lauf alles sichtbar machen und immer auf die Zahl der geprüften Punkte sehen.
- **`splitter.js` ohne leeres `__build` in der offenen Strecke beendet die Instanz.** Danach erst neu starten, vorhandene Bilder sind weg.
- **Längsstreifen auf der Fahrbahn, parallel zur Fahrtrichtung:** eingebackener Schatten mit groben Bildpunkten. Gegenprobe `BAKE.u.bakeOn.value = 0`; Lösung `BAKE_WEICH` (kubisch gelesen), nicht die Schattenkarte vergrößern.
- **Büsche haben eine dritte Quelle:** neben `bu` und den Laserscan-Bäumen das Unterholz `wzWald.U`. Sperrflächen in allen dreien eintragen.
- **Kahler Hang trotz Wald:** Bäume standen auf dem um 4 m abgesenkten Raster. Höhe gegen den gezeichneten Boden messen; dasselbe gilt für ferne Tafeln.
- **Straßen und Feldwege in der Ferne** flimmern als dunkle Striche: weglassen.
- **Harte Kante zwischen Streifen und Raster:** der Streifen hatte keine Eckpunktfarbe, das Raster schon.
- **Türen und Kellerfenster** vor den Sockel setzen, nicht in die Wandebene dahinter.
- **Baumfilter für Werbetafeln** auch auf Bäume aus dem Laserscan anwenden.
- **Randsteine im Baumschatten falsch gelegt:** Die Suche nach Rot versagt im Schatten. Der Wechsel hell/dunkel bleibt messbar: Rhythmus (hier 3,7 m) entlang der Fahrbahnkante im abgerollten Luftbild suchen (`tools/gelaende/nordschleife/nos_k7.py`), Enden am Kontrast abschneiden. Breite und Feldlänge gleich mitmessen (Nordschleife 0,85 m und 1,85 m statt 1,5 m und 1,4 m).
- **Dunkle Büschel auf gemähter Wiese:** dort keine Grasbüschel; hohes Gras an Hängen als Flecken im Shader (`groundVar`).
- **Brücke steht mit freien Enden in der Wiese (Postbrücke):** Die Straße darüber kommt in echt auf Böschungen an. Gelände in `surfH` anheben (Muster `nosPost`), dann folgen Boden, Bäume und Büsche von selbst. Jede Brücke auch schräg von der Seite ansehen.
- **`demH` liefert auf anderen Strecken als Monaco keine echten Höhen,** sondern Unsinn; `placeY` nehmen.
- **Brückenhöhe aus dem Foto:** lichte Weite zwischen den Leitplanken als Maßstab nehmen, daraus alle Höhen und Flügelbreiten rechnen; die Postbrücke passte so beim ersten Bau.
- **Wandschrift:** feste Felder je Schriftzug, Zeichenfläche im Seitenverhältnis der Wand.
- **Linie in der Steilkurve zackt:** Streifen und Fahrbahn werden an verschiedenen Knickstellen geteilt; Linie dort 3,5 cm höher legen (`yL`, `yR`).

### Boxengasse schließen (25.12.)
- **Freier Zug legt quer eine dunkle Fläche über die Fahrbahn (Abu Dhabi m 200 bis 370):** Die Schleife über `MTL_AUS` baut hinter jedem Zug eine Asphalt- oder Rasenfläche. Strecken mit gemessenem Boden gehören dort in die Ausnahmeliste (`TRK === TRACKS.vegas || … yas || … spa`). Bei jedem neuen `…_FREI` für eine neue Strecke zuerst daran denken und danach auch weiter entfernt ansehen, nicht nur die Lücke.
- **Schwarzer Boden, aber helle Banden:** nicht am Licht suchen, sondern Objekte halbierend ausblenden; der Fund kam sofort, vier Lichtproben vorher waren umsonst.
- **Nummern und Reihenfolge in Tabellen:** falsche Stücknummer (`YAS_ZU`) oder ein neuer Eintrag am Anfang von `BRA_FREI` brechen den Aufbau still ab. Beim Warten auf BEREIT immer auch auf „rror“ prüfen, sonst beurteilt man alte Bilder.

### Bahrain (25.12.)
- **Zwei Dächer übereinander:** Auf Strecken mit `TH.tents` setzt `buildStand` ab 8 m Höhe von selbst ein weißes Zeltdach und beachtet `ohneDach` dabei nicht. In Bahrain lag es über dem eigenen Blechdach der Tribünen Kurve 1, University und Victory und war heller als die Fahrbahn. Behoben nur für Bahrain; bei eigenen Dächern in Abu Dhabi, Katar und Jeddah darauf achten.
- **Ändert eine neue Farbe am Bild nichts, ist es das falsche Bauteil:** Zweimal war das Tribünendach dunkler gestellt, gemessen blieb es bei 187. Erst der Blick auf die Form (Zeltspitzen statt flaches Blech) zeigte das zweite Dach. Vor jeder Farbänderung das Netz bestimmen.
- **Blasse Scheibe am Nachthimmel (Lichthof ohne Lampe):** `TH.abend` malt auch nachts eine Sonnenscheibe in Richtung `sunDir`. Der dritte Wert schaltet sie ab (`abend: [1, .9, 0]`), Vorgabe 1. Zwei Änderungen an `sunCos` und `sunExp` waren umsonst, weil beide beim gebackenen Himmel mit `abend` nichts bewirken. Gefunden durch halbierendes Ausblenden mit `renderPlain()` und Auslesen des Bildpunkts, dann Lesen des ganzen Himmels-Shaders. Seit 25.12. auch in Las Vegas, Singapur und Katar abgeschaltet.
- **Boxengasse und freie Leitplanken:** Freie Züge aus dem Luftbild enden selten genau auf der gemessenen Bande. `bhrZuege()` verlängert jedes Ende bis an die nächste Bande (Zähler `__bhrZu`). Vorher meldete `boxendicht.js` 28 offene Stellen, danach keine.
- **Splitter und Stufe zwischen zwei Streckenteilen:** Die Höhe sprang in Kurve 10 um 16 cm, weil jeder Punkt die Höhe des nächsten Streckenpunkts bekam. Ein nach Abstand gewichtetes Mittel (`bhrH`) macht den Boden überall stetig.
- **Sand schimmert an den Farbwechseln eines gemalten Randsteins durch:** Der Randstein liegt 12 cm hoch, darunter war Sand. Einen grauen Grund unter den ganzen Randstein legen, nicht nur in die Fuge davor.
- **Große gemalte Bodenflächen in Felder teilen:** Ein einziges Netz über alle Flächen kostete das Doppelte an Dreiecken und wurde nie ausgeblendet.
- **Linien aus wenigen Punkten** vor dem Zeichnen über einen Spline führen; die Linie der Boxenausfahrt hatte sonst sichtbare Ecken.
- **`splitter.js` meldet echte Querlinien** (Bahrain m 4950 und 5034): Draufsicht neben das Luftbild legen, bevor etwas entfernt wird.
- **`klippf` prüft nur sichtbare Netze:** In Bahrain 102 von 379 Objekten. Vor dem Lauf alles sichtbar schalten und die Zahl der geprüften Objekte ansehen.

- **Dunkler Block vor der Boxenfront, halbe Teamschilder (Bahrain m 14 bis 65):** Front und Baukörper folgten verschiedenen Linien, sobald die Boxenmauer schräg zur Strecke läuft (wie Baku). Front, Terrasse und Baukörper auf die Sehne zwischen den Feldenden legen. Bei jedem Boxenbau alle Felder einzeln schräg ansehen; ein abgeschnittenes Teamschild ist der Hinweis.
- **Bild fehlt still (Großbildschirme Bahrain):** Der Name muss in der Ladeliste der Strecke stehen.
- **Bodenflächen aus Farberkennung sehen aus wie Nieren und Amöben (Kritiker 25.12.):** Umrisse samt Banden über das Luftbild legen und die Zonen durch Handvielecke ersetzen (`tools/gelaende/bhr_hand.py`). Beim Ausschneiden immer den Belag darunter nachfüllen, danach Wiese und Asphalt an den Absperrungen abschneiden (`bhr_rand.py`, prüft auch, ob die Banden rundum dicht sind).
- **Fachwerk sticht durch ein gewölbtes Dach:** Der Obergurt lag nur an den Knoten unter der Haut, dazwischen nicht. Auch die Stabmitten prüfen und 0,7 m Abstand halten.
- **Einzelne Schalensitze statt Bänke:** `grp.userData.schale` (Farben) und `grp.userData.stufe` (Stufenfarbe) in `buildStand`, für jede Strecke nutzbar. Hexfarben wirken auf der Stufentextur viel satter: für braunen Beton eher 0x93806a als 0xb08a4e.
- **`grp` gibt es nur innerhalb von `buildStand`,** `nearestDist` noch nicht beim Laden der Bodenkarte; beides bricht den Aufbau ab.
- **Offene Tribünendächer nachts schwarz:** Untersicht warm und schwach leuchten lassen, Träger hellbeige mit `boxLicht(…, .3)`.
- **Lampenlinsen:** mindestens 5 cm vor dem Gehäuse (`lampenFeld` jetzt 7 cm) und am Gehäuse, nicht frei darunter; `klippf` sank erst danach.

### Kleine Sammlung (25.12.)
- **Anbauten sauber abschließen:** Boxentürme stehen vor Balkon und Band der Nachbarfelder, freie Mauerenden und Stirnseiten sind geschlossen, Pylone haben einen gestalteten Fuß, Schriftzüge gibt es für beide Fahrtrichtungen.
- **Bilder erst nach „FERTIG“ auswerten:** Messordner enthalten vorher halbe oder alte Ergebnisse.
- **`klippf` meldet Laternen gegen Bodenkacheln als „steckt in“:** Fehlalarm, trotzdem ansehen.
- **Bewuchs-Textur auf Stützen flimmert nachts;** hochformatige Atlasfelder nicht in die Breite ziehen.
- **Kühle Bildabstimmung nicht mit warmem Belag überdecken,** sondern im `look` neutral stellen.
- **Farbe von Reifenstapeln** kommt aus `TH.belt`, nicht vom Baustein.

### Jeddah (25.12.)
- **Eigene Bauten rechnerisch gegen die Wandlinie prüfen:** Beide Hospitality-Bauten und die Rampe der violetten Brücke ragten 0,2 bis 0,5 m vor die Bande. Vom Luftbild abgelesene Umrisse als Punkte gegen `WL`/`WR` halten, nicht nur ansehen.
- **Weiße Stirnwand einer Tribüne** war eine zweite Tribüne aus `STAND_KARTE` am selben Ort. Nach jedem Eigenbau den Karteneintrag abschalten.
- **Planen an freien Zügen:** Grau statt farbig heißt UV-Richtung gespiegelt. Abstand zur Mauer 9 cm, bei 5 cm stechen die Zaunpfosten durch. Der Zug muss genau am Anfang der festen Bande enden, sonst bleiben halbe Tafeln. An Ecken über 35 Grad eine neue Tafel beginnen (`jedPlane`), sonst läuft die Schrift um die Ecke.
- **Dunkle Flecken im Sand zwischen zwei nahen Streckenteilen (nachts):** Die Karte in `nachtLicht()` nimmt je Feld den nächsten Streckenpunkt samt dessen Bandenabstand und springt dort. Für Jeddah feiner (512) und viermal geglättet; andere Nachtstrecken mit nahen Teilen (Singapur, Bahrain, Katar) darauf ansehen.
- **NaN im Netz:** Ein Stab der Länge 0 (`K.stab`) ergibt Punkte ohne Zahl; das ganze zusammengefasste Netz ist dann beim Strahltest kaputt. Länge vorher prüfen.
- **Kegel oder Trommel aus Einzelvierecken** zeigt Keile; `CylinderGeometry` mit 48 Teilen nehmen.
- **Umrisse aus der Farberkennung (Lack)** fein teilen, glätten und wieder ausdünnen (`weich` in `jedLack`), sonst Ecken in den Lackformen.
- **Streckenposten rauschen in der Ferne:** `bauStruktur` Art 0 ist Beton; für Blech Art 4.
- **Brücken nachts:** Die Unterseite mit `unterLicht` knapp sichtbar machen, sonst schwebt nur eine farbige Linie am Himmel.
- **Scheinbare Splitter am Himmel** waren dunkle Zaunpfosten vor schwarzem Himmel: leichte Eigenhelligkeit.
- **Eigene Texturen einsetzen:** Der Austausch von `TEX.grass` gegen `TEX.grassP` ändert die Helligkeit; Farbe als Verhältnis der Mittelwerte umrechnen (linear), nicht probieren.
- **Zählung ohne Autos:** `leistung` mit Autos schwankt je nach Ferndarstellung; für „ohne Autos“ alle Gruppen außer `trackGroup` ausblenden, nicht nur Autos mit Kohlefasertextur.
- **`probe.py` beendet, Chromium läuft weiter:** nach jedem `kill` mit `ps` nach dem eigenen Port suchen und nur diesen Prozess beenden.

- **Weiße Flächen an den Boxen nachts (25.12.):** Das geschlossene Rolltor steckt im selben Bild wie die beleuchteten Garagen und leuchtete deshalb wie eine Lampe; `garagenTiefe` dämpft jetzt nur dieses Feld (alle Nachtstrecken). Weiße Planendächer der Kommandostände begrenzt `hellD` in `boxStand`. Pfeiler und Kanten aus `boxMats()` je Strecke am Bild gegen die Fahrbahn halten.
- **Publikum scheint nachts zu schweben:** Stufen und Gerüst waren schwarz. Eigenlicht von `standSolidM` anheben (Jeddah .4), nicht das Publikum.

### Katar (25.12.)
- **Eigene Bodenflächen unsichtbar oder falsch gefärbt:** Der allgemeine Randbelag (`rm`) lag über dem Kies. Lagen mit einem Strahl von oben auflisten, den Randbelag je Strecke abschalten.
- **Kiesfarbe an Rennfotos ablesen, nicht am Luftbild:** Wolkenschatten und Dunst verfälschen das Luftbild.
- **Quer stehende Tafeln leuchten nachts heraus:** Richtung des Flutlichts (`TH.fluDir`) fast senkrecht stellen, nicht die Tafel umfärben; danach brauchen Banden, Masten und Kommandostände schwaches Eigenlicht.
- **Flutlichtmasten mit festem Abstand zur Wand** standen mitten in der Boxenfahrspur. Aufgefallen erst am Blick aus der Boxengasse; in keinem Prüflauf und nicht beim Rundgang.
- **Spitze Ecken an Kies und Asphalt:** alle Umrisse gemeinsam runden (shapely), sonst entstehen Lücken zwischen Nachbarflächen.
- **`klippf` mit eingeschalteter Sichtbarkeit aller Netze** meldet auch absichtlich ausgeblendete Teile (`beam` am Startportal). Danach die Leistung nur nach Neuladen messen: Beide Fernstufen bleiben sonst sichtbar (322 statt 296 Aufrufe).
- **Violettes oder blaues Eigenlicht:** Bei kleiner Helligkeit kippt es zu reinem Blau, weil linear gerechnet wird; helleren, weniger satten Grundton nehmen und dann abdunkeln.

### Nordschleife und Katar, Abschluss (25.12.)
- **Hang, auf den man von vorn schaut, wirkt trotz Wald kahl:** Die Ausdünnung im Waldband nach hinten greift dort falsch. Solche Hänge brauchen volle Dichte. Rasen unter Bäumen über die Eckpunktfarbe des Bodens abdunkeln, das kostet nichts.
- **Asphaltflicken wirken wie lose Platten:** Rahmen quer zur Fahrt werden aus Fahrersicht gestreckt; Kante schmal und schwach halten.
- **Prüfläufe aus einer eigenen Arbeitskopie starten** (`git worktree add --detach`), dann darf `index.html` nebenher geändert werden.
- **Dach mit Lichtlinien (Lusail Club):** nicht die Stäbe leuchten lassen, sondern dunkle geschlossene Fläche und davor dünne Linien (Radius 7 cm). `unterLicht` für dunkle Dachunterseiten nachts um .3; bei 1,1 leuchtet das ganze Dach.
- **Grauer Sand in der Wüste:** Farbe des Sandes und des Kieses an Rennfotos bei Flutlicht ablesen; danach Weißabgleich neu messen.
- **Gleich lautende Hilfsfunktionen in mehreren Streckenblöcken** (`rechts`, `links`): Ersetzung auf den Block der Strecke begrenzen.

### Miami (25.12.)
- **Bauteile gegen die wirkliche Absperrung prüfen, nicht gegen `WL`/`WR`:** Wo die Bande als freier Zug (`ZWALL`) hinter einem breiten Auslauf steht, lagen Brückenfüße, Kameraturm und Kommandostände auf der befahrbaren Seite. `tools/pruefen/innen_bande.js` flutet von der Fahrbahn aus und listet alles, was innen steht.
- **`boxendicht.js` meldet bei offenen Ausläufen Fehlalarme:** dort `tools/pruefen/boxen_flutung.js` nehmen, danach Ein- und Ausfahrt ansehen.
- **Lackfelder aus dem Luftbild** enden selten genau an der Fahrbahn: Punkte nahe am Rand auf die Fahrbahnkante schieben (`anRand` in `miaLack`), sonst liegt Türkis über der weißen Linie oder es bleibt ein grauer Streifen.
- **Gras auf eigenen Asphaltflächen:** Der gemeinsame Wiesenstreifen lag stellenweise höher. Eckpunkte innerhalb der Fläche um 25 cm senken. `userData.part` wird erst später gesetzt und taugt beim Bauen nicht als Kennzeichen. Suche: `gras_im_auslauf.js` (vorher 69 Treffer, danach 1).
- **Schwarzblauer Asphalt unter breiten Hochstraßen:** eingebackener Schatten ohne Streulicht. `bakeMin` im `BAKE`-Baustein hebt ihn je Strecke an (Miami .8, sonst 0).
- **Bläulicher Beton am Tag:** Farbe der Hemisphäre und `look.sh`/`lift` neutral stellen, nicht den Beton umfärben.
- **Felder zwischen Schildern** an einem Gebäude in der Farbe der Schilder halten, sonst wirken sie wie fehlende Tafeln.
- **Metall ohne passende Textur wird fast schwarz** (Tennistribüne): Trapezblech mit eigener Farbe statt des dunklen Brückenwerkstoffs.
- **Holzhaus nach Foto statt aus dem Klub-Baustein:** Ein gemeinsamer Baustein für alle Terrassenhäuser traf Farbe, Pfosten und Dach des Hauses an der Ziellinie nicht. Fotos vor dem Kritiker noch einmal Bau für Bau daneben legen.
- **Lackfarbe an mehreren Rennfotos messen, nicht am Luftbild:** Das Türkis war nach dem Luftbild deutlich zu matt. Dazu das Aufnahmejahr beachten, Kurve 1 war 2026 blau statt dunkel.
- **Lackband entlang einer engen Kurve:** Zwischen den 2-m-Punkten auf einem Bogen verfeinern (`rund` in `miaLack`), Außenkante mit dem Abstand zur wirklichen Bande begrenzen (auch `ZWALL`), sonst liegt Farbe hinter der Bande auf der Wiese.
- **`klippall` schaltet alle Netze sichtbar:** Leistung erst nach einem Neuladen messen (442 statt 260 Aufrufe).
- **Waagerechtes Bauteil auf schräger Dachhaut** (Dachzeichen Stadion) ragt an einer Seite unten heraus und wird von der Strecke als bunter Strich sichtbar: Höhe an der höchsten Stelle der Haut ausrichten.
- **Prüfbilder mit gleicher Nummer, aber neuem Namen** bleiben neben den alten liegen; vor dem Paarblatt löschen.

### Jeddah, Katar und Miami, Abschluss (25.12.)
- **Gäste schweben neben dem Bau (Jeddah):** `K.W([u,y,v])` zählt ab dem Bauursprung `at`, `gaesteNetz` braucht Weltkoordinaten. Ursprung `K.W([0,0,0])` abziehen und die Weltlage addieren. Danach Fußhöhe gleich Deckhöhe setzen und die Terrasse dahinter dunkel halten, sonst wirkt sie wie eine Wand mit Figuren davor.
- **`klippf`-Stellen ansehen lohnt:** Die schwebenden Gäste und das halb versunkene Schild am Medienzentrum fielen nur dabei auf.
- **Prüfbild ganz leer:** Das Ausblenden der QC-Einblendung traf die ganze Seite; nur die Schleife aus den Mappen-Skripten nehmen.
- **Randsteinende verschwindet unter Lack,** wenn es zu tief ausläuft. Alte Lackstücke aus dem Luftbild stechen durch neue Flächen: herausfiltern (`malDa`).
- **Grauer Keil im Lack:** Fläche liegt 1 bis 2 cm unter dem Belag; Höhe aller Lagen mit einem Strahl messen.
- **Bunte Innenräume:** eine Zufallszahl für alle drei Farbkanäle, stark entsättigen.
- **Bemalung und Lichtschein nachts** an Rennfotos ablesen: Lack deutlich dunkler, Lichtschein in Katar blau.
- **Lackblau kippt flach gesehen ins Lila:** mehr Grünanteil. **Bildschirmwand wiederholt das Bild:** eigene UV von 0 bis 1. **Segel zu dunkel:** heller Werkstoff mit `unterLicht` (Miami).
- **Gebogene Vorderkante eines Baus** aus dem Luftbild als Kurve führen, nicht als geraden Kasten.
- **Gras oder Asphalt der Bodenkarte über eigenem Sand (Katar):** Das Geländeband lag deckungsgleich auf der eigenen Fläche. In Wüsten Rasen- und Asphaltkanal in `groundVar` je Strecke auf null setzen und den `customProgramCacheKey` mit ändern.
- **Schwarzer Keil hinter der Bande** ist nicht immer ein Loch: hier die Planenrückseite (`rueckGrau`) und die dunkle Schürze (`skirtM`). Mit einem Strahl prüfen, welches Netz dort liegt.
- **Ferne Masten als runde Kugeln:** `lampHalos` mit großer Reichweite (480) zeichnet den Lichthof in der Ferne größer als den Lampenrahmen. Rund 130 nehmen, den Dunst über Lichtkegel (`beamUV`, `softBeamMat`) zeigen.
- **Farbige Deckenbeleuchtung:** eine halbdurchsichtige, addierte Fläche auf Beton bleibt fast unsichtbar oder zeigt harte Kanten. Eine deckende Fläche mit gemaltem Verlauf (violett zu grau) wirkt wie auf dem Foto.
- **Lampenflächen (`kw`) unter Dachkanten** waren von unten unsichtbar, weil sie nach oben zeigten: beidseitig zeichnen oder die Reihenfolge der Ecken drehen.
- **Teamnamen an Boxen:** `TEAMS` enthält auch die Klassiker; `F1_TEAMS` nehmen und auf elf Teams begrenzen.
- **Kritik an der Feldlänge von Randsteinen** erst am Luftbild messen: Telefotos stauchen die Felder.
- **Kamera bei Strahltests:** `__view` setzt die Kamera erst beim nächsten Bild; vorher selbst aus `__camFix` setzen.

### Miami, Kritikerfunde (26.12.)
- **`TEX.runoff.clone()` für Lack** nimmt den Himmelsglanz weg, macht die Farbe aber dunkler: Farbfaktoren anheben (Türkis 5, Blau 4,2, Weiß 3,4) und am Bild gegen das Rennfoto messen. Weiß ohne Faktor sieht aus wie Asphalt.
- **Grauer Streifen am Randsteinanfang:** Den Farbstreifen unter dem Randsteinende durchlaufen lassen und die Lackfläche bis an die weiße Linie führen.
- **Karierte Ziellinie:** nur weiße Felder auf den Asphalt malen, dazu vorn und hinten eine weiße Linie; keine schwarzen Felder.
- **Palmen wie Schirme:** Wedel schmaler (Breite .27 der Länge), stärker gebogen und Fiedern hängend (`koe` in `palmFoto`, bisher nur Miami).
- **Bau wirkt verloren auf der Wiese:** in echt stehen Terrasse, Schirme, Planendach und Zelte dicht daneben; nicht nur den Hauptbau nach Foto bauen.
- **Stoffplane am Zaun:** Falten als Geometrie alle 25 cm auf dunklem Gewebe, kein Trapezblech.

### Austin (25.12.)
- **Bemalung fehlt still:** `node --check` meldet eine Variable nicht, die nur in einer anderen Funktion deklariert ist; der Fehler verschwand im `try` und die ganze Bemalung war weg. Nach jedem Neubau die Fehlerzähler abfragen (`__cotaLackF`, `__cotaBauF` müssen leer sein, `__cotaLack` ungefähr gleich groß).
- **Rot wirkt flach gesehen rosa:** `lam()` legt über jedes Material mit `map === TEX.runoff` einen Himmelsglanz (`sheenMat`). Für Lack `TEX.runoff.clone()` nehmen.
- **Klipp-Prüfung nimmt je Netz nur 60 Stichproben:** Bei großen zusammengefassten Netzen fallen Funde durch. Mit 1500 Stichproben kamen 108 statt 4 Stellen heraus, nach dem Beheben 17.
- **`DoubleSide`-Werkstoffe melden bündige Rückseiten als Flimmern:** Bauteil 5 cm in den Nachbarn hineinführen.
- **Höhenraster USGS 3DEP über `exportImage` in EPSG:4326 ist verzerrt,** weil Länge und Breite nicht gleich viele Meter haben. EPSG:3857 abfragen und umrechnen (`mia_3dep.py` daraufhin prüfen).
- **Lackbänder mit Sternen:** im Streckenrahmen (Meter, Querlage) als Klassenbild einlesen, Sterne ausmaskieren, längs mitteln, Lücken mit größerer Glättung füllen; Sterne danach als eigene Liste setzen.
- **Flaggen und gerade Streifen nie aus der Farberkennung übernehmen:** Reifenspuren reißen Buchten und weiße Splitter hinein. Eckpunkte am Luftbild ablesen und als Vielecke bauen (Texas-Flagge Kurve 12).
- **Farberkennung hält Brückenschatten für dunkelblauen Lack und Betonwege für weißen Lack.** Alles unter Brücken von Hand prüfen.
- **Wiesenfarbe ändert sich trotz `groundTint` kaum:** `groundVar` mischt bei `dryGrass` zu 85 % einen festen Strohton hinein; dort je Strecke ändern und den `customProgramCacheKey` mit ändern.
- **`trackAt` gibt es beim Laden der Bodenkarte noch nicht:** Weltkoordinaten vorab ausrechnen.
- **Gedrehtes Bauteil über der Fahrbahn (m 3690):** Ein Festzelt mit falschem Drehsinn ragte über die Bahn, kein Prüflauf meldete es, erst der Rundgang. Nach jedem Bau mit Drehwinkel die Draufsicht neben das Luftbild legen.
- **Kartenrechtecke am Foto benennen:** „Halle an der Bühne“ war ein weißes Festzelt.
- **Spitzkehre mit breiter Außenseite (Kurve 12, 22 m statt 15 m):** Der gemeinsame Streifen ist links und rechts gleich breit. Außen einen eigenen Bogen aus Luftbildpunkten (Belag, weiße Linie, Farbband), innen `HW` unter den Kurvenradius senken, sonst faltet sich der Randstein.
- **Doppelte Tafelschrift („TEXAAERIS“):** Der freie Bandenzug begann rund 10 m vor dem geöffneten Bereich der festen Bande. Anfang des offenen Bereichs auf den Anfang des Zugs legen.
- **Lange Gebäuderückseiten** (Boxen vom Fahrerlager aus) sind von mehreren Streckenteilen zu sehen; vor dem Bau mit `sicht.js` prüfen, nicht nur die Front gestalten.
- **Weiße Splitter mitten in farbigen Lackfeldern:** kein Fehler der Triangulierung. Die Lagen lagen 5 mm auseinander, das Netz durfte aber 10 mm vom Gelände abweichen, also stach die untere Farbe durch. Lagenabstand (jetzt 7 mm) muss größer sein als `TOL` in `yasNetz` (Austin 6 mm), dazu die untere Farbe unter der oberen ausschneiden.
- **Ausgefranste Enden an Lackfeldern** sieht man nur in der Draufsicht: alle Felder als Kachelblatt zeichnen, bevor gebaut wird, und die Enden von Hand mit geraden Kanten schließen.
- **Kanten in engen Kurven werden breiter als verlangt:** Die Faltsperre (`foldLim`) schob Fahrbahn und Farbband am Scheitel über den Randstein. In Austin begrenzt; dieselbe Stelle kann andere Strecken treffen (nicht geändert). Scheitel jeder engen Kurve von oben neben dem Luftbild ansehen.
- **Randstein am Hang verschwindet:** `qatH` lässt den Boden direkt neben der Fahrbahn ansteigen. Am Scheitel den Anstieg erst hinter Randstein und Farbband beginnen lassen (Austin 1,5 m später, weich auslaufend).
- **Randsteinabschnitte aus Mustererkennung waren viel zu kurz,** weil Reifenabrieb das Rot verdeckt. Fahrbahnränder abrollen, die eingetragenen Abschnitte als Balken darüberlegen und Anfang, Ende und Feldlänge von Hand ablesen.
- **Lackfarben an Fotos als Median messen,** Spielbild und Foto mit demselben Farbfilter. Reine Augenprüfung ließ Grün halb so hell wie in echt.
- **Gefräste Asphaltfelder aus der Farberkennung werden Nieren:** als Rechtecke aus abgelesenen Ecken setzen und den alten Bereich mit dem Belag darunter füllen; Brückenschatten sind keine Felder.
- **Hallen nach Streckenmetern gesetzt standen schräg und bis an den Auslauf** (Kurve 20): Eckpunkte in Weltkoordinaten vom Luftbild nehmen. Aufgefallen erst beim Vergleich der Draufsicht im Umkreis von 100 m, nicht im Rundgang.
- **Teleblick zeigt Knicke der Fahrbahnkante,** die aus Fahrersicht unsichtbar sind; vor dem Ändern am abgerollten Luftbild prüfen, manche sind echt (Boxeneinfahrt m 4985).
- **Fahrbahn unter Brücken blauschwarz:** Im eingebackenen Schatten bleibt nur blaues Himmelslicht. `bakeMin` größer 0 (Miami und Austin .85) hebt ihn an und nimmt dort das Blau heraus.
- **Leere Stellen im Umfeld (zweite Tribüne Kurve 15, Fahrerlager, Zuschauer am Hang Kurve 11):** je Kurve Luftbild und Rennfoto im Umkreis von 100 m abgehen und jedes Bauwerk abhaken, vor der Selbstprüfung, nicht danach.
- **Kies zieht sich zwischen zwei Absperrungen durch, Lackfelder enden ausgefranst:** kommt aus der Farberkennung. Umrisse aller Kiesbetten samt Banden über das Luftbild zeichnen (`tools/gelaende/kies_blatt.py`), falsche Stellen von Hand als Vieleck mit geraden Kanten setzen.
- **Leistung nach Prüfläufen immer erst nach einem Neustart messen:** nach `klippd` mit eingeschalteter Sichtbarkeit 463 statt 269 Aufrufe.
- **`innen_bande.js` bricht mit „Invalid array length“ ab:** Die Flutung erreicht den Rand des Messfelds. Zuerst Draufsicht und Bandenpunkte ansehen: In Austin war es kein Loch, die Bande steht dort 68 m neben der Strecke. Das Werkzeug misst jetzt bis 140 m und meldet „OFFEN“ mit Ort.
- **Spielberg-Summe nur in einer eigenen `rbr`-Instanz messen:** In der offenen Austin-Instanz mit `window.__K='rbr'` neu gebaut, ergaben sich 323 statt 245 Netze (Bodendaten der Strecke vermutlich nicht geladen). Richtig: `probe.py rbr --script` mit `window.__K="rbr"` vor `spa_esum.js`.
- **Höhenstufe, wo eine feste Bande in einen freien Zug übergeht (bis 2,5 m):** Die feste Bande folgte der Straßenhöhe (`ELEV`), der freie Zug dem Boden (`placeY`). Jetzt trägt `BANDY`/`bandY` die feste Bande auf dem Boden an der Wandlinie und `freierZug` übernimmt am Ende deren Höhe (bisher nur Austin). Messen mit `tools/pruefen/bandenstufe.js`, auf jeder Strecke mit freien Zügen. Seitlicher Versatz zuerst am Luftbild prüfen: Austin m 4936 ist eine echte Marshal-Öffnung.
- **Graben vor den Banden und schwebende Grashalme (Austin):** Strecken mit abgeschaltetem Wiesenstreifen (`gfm`: Abu Dhabi, Bahrain, Jeddah, Katar, Miami, Austin) zeigen neben dem Asphalt nur das 17-m-Bodenraster; am Gefälle lag es bis 1,9 m unter der Wiese. `feinRing()` teilt die Zellen rund um die Absperrung und legt sie auf `placeY` (bisher nur Austin). Messen mit `tools/pruefen/bueschel.js`: Büschel über 12 cm (vorher 4709 von 4981, danach 3 von 4965).
- **Gras vor der Bandentafel, schwarze Kante darunter:** Hangstreifen eines Streckenteils ragten auf dem Nachbarteil heraus. Sie werden jetzt innerhalb der Absperrung unter den feinen Boden gelegt (`__streifTief`). `userData.part` ist beim Bauen noch nicht gesetzt und taugte wieder nicht als Kennzeichen, der Zähler stand auf 0: nach jeder neuen Schleife den Zähler abfragen.
- **Bande versinkt an der Boxenausfahrt:** Der freie Zug folgte dem Gelände, der Belag der Boxengasse der Straßenhöhe. Messen mit `tools/pruefen/bandenboden.js`; nur „innen eingetaucht“ zählt, „Spalt“ hinter der Bande ist meist Fehlalarm.
- **Angeschnittene Bandenschrift am Übergang:** Endet `…_OFFEN` mehr als 4 m vor dem Ende des freien Zugs, liegen zwei Tafeln übereinander. Beide Enden auf denselben Meter legen.
- **„Behoben“ in der Liste, aber noch gemeldet (Lkw in Austin):** Behoben war die Unterseite, gemeldet wurde danach die Frontscheibe, deren Rückseite bündig auf dem Fahrerhaus lag. Nach jeder Behebung dieselbe Prüfung wiederholen und die Zahl vergleichen.
- **Vor jedem neuen Bauteil nachsehen, was dort schon steht:** In Austin gab es die Terrasse an Kurve 1 danach doppelt.
- **Zusatzbelag neben der Fahrbahn (Austin Kurve 12) zeigt eine Bogenkante:** Er muss denselben Werkstoff `roadM` tragen, weil das Belagfoto später nachgeladen wird; ein Klon bleibt alt. Reihenfolge beachten: Die Umstellung lief vor dem Bau der Fläche und tat still nichts. Danach mit einem Strahl den Werkstoff am Netz abfragen.
- **Zelte am Hang versinken:** `wBau` nimmt die Straßenhöhe, nicht die Geländehöhe; Höhe mit `placeY` übergeben.
- **Tribünenoberkante wellig:** Sie folgt der Straßenwelle. `userData.gerade = [s0, y0, s1, y1]` führt sie gerade.
- **Farberkennung hält braune Wiese für Wald:** Baumraster vor dem Pflanzen über das Luftbild zeichnen.
- **Weißer Stahlbau wirkt im Schatten grau:** `boxLicht(m, .2)`, dazu den Kern dahinter dunkler; .32 machte ihn flach.
- **Volle Tribüne ohne Gliederung:** Treppengänge sind auf Fotos breit und hell (Austin 2,1 m), nicht 1,1 m und dunkel.
- **Mappenkamera an den Fotostandort:** Vom falschen Standort war die Menge am Hang verdeckt; erst Standort am Foto bestimmen, dann bauen.

### Mexiko (26.12.)
- **Streckenmeter verschieben sich durch die Glättung:** Die Linie im Spiel ist 4296,6 m lang statt 4305,1 m. Bauten nie nach Kartenmetern setzen, sondern in Weltkoordinaten oder mit einer Umrechnung (`sp(s)`).
- **`trackFree` scheitert hinter freien Zügen:** Es kennt nur die festen Wände. Abstand zur wirklichen Bande mit `hinter(x, z, d)` prüfen, und zwar jede Stütze und jede Wandecke einzeln, nicht nur die Mitte (Brückenstützen und Torwände standen vor der Bande).
- **Fußgängerbrücken am Luftbild lesen:** Ein Gittermuster über der Bahn ist ein Stahlfachwerk, keine Betonplatte. Rampen und Böschungen dort weglassen.
- **Kartenhäuser gesammelt über das Luftbild zeichnen,** bevor einzelne umgebaut werden: zeigt in einem Bild doppelte, abgerissene und falsche.
- **Kartenhäuser ohne Geschosszahl bekommen eine Zufallshöhe und Fensterläden:** Im Park standen dadurch alpine Wohnblöcke. Ohne Angabe niedrig halten (3 bis 7 m) und in der Stadt-Fassade `shutter` und `balcony` weglassen.
- **Wald aus einem 8-m-Raster des Luftbilds** traf die Lücken besser als Streuen; Bäume danach gegen Boxengasse und Tribünen sperren. Einzelne Büsche auf dem Asphalt der Boxengasse fielen erst beim Blick von innen auf.
- **Graue Naht zwischen Lack und weißer Linie:** Umrisse mit shapely bis an die Randlinie ziehen, nicht nur runden.
- **Kurz gemähter Rasen:** Büschel (`grassTufts`) für die Strecke abschalten, sonst sieht er ungepflegt aus.
- **Grüner Saum vor den Boxentoren:** Der Belag in `inPit` endete 20 bis 60 cm vor der Front, weil diese eine gerade Sehne ist und die Bande nicht. Belag bis unter die Front ziehen (hier 18,6 m) und mit waagerechten Strahlen nachmessen.
- **Zwei bündige Bleche (Schild auf Wand, Endkappe auf Dach)** meldet `klippf` als „flimmern“: 3 cm vorsetzen oder einlassen.
- **Fotomappe:** Ein Foto von einem anderen Standort lieber weglassen; ältere Fotos (2015, 2016) zeigen die Hallen östlich von Kurve 4 bis 6 noch nicht.
- **„Gäste“ in der Tribünenfront waren Büsche:** `klippf` meldete sie, ich hatte sie nach dem Farbeindruck als Zuschauer abgetan. Bei jeder Meldung das Netz bestimmen (Zahl der Eckpunkte, Instanzfarbe) und dann aus der Nähe ansehen.
- **Buschlage ist je Bau zufällig:** Ein sauberer Lauf beweist nichts. Alle Büsche rechnerisch gegen feste Bauten prüfen und Sperrbereiche in der `bu`-Schleife setzen.
- **`klippf` „steckt in“ bei Büschen neben hohen Wänden:** Gemessen wird 1,6 m über der Buschmitte, daher Fehlalarme (Stadion m 3967 bis 3999). Am Bild entscheiden.
- **Graue „Hallendächer“ im Luftbild können leere Tribünen sein:** Die „Hallen“ innen an Kurve 1 bis 3 waren die offene Grada 5A mit hellen Bänken. Vor dem Bauen den Sitzplan des Veranstalters daneben legen.
- **Mappenkamera zuerst am Foto bestimmen:** Drei Funde entstanden mit, weil der Blick unter dem Dachrand stand. Den Bildwinkel in `__view` wertet das Spiel nicht aus; näher heran statt zoomen.
- **Randbänder hinter Randsteinen aus Streckenpunkten rechnen** (`band` in `mexLack`), nicht aus der Farberkennung: überall gleich breit, keine Ecken. Der Einlauf muss dieselbe Länge haben wie der des Randsteins (`KBR`, 10 m), sonst bleibt hinter seinem Ende eine graue Lücke.
- **Große Lackfelder mit Schrift als eine Zeichnung je Feld in Weltmetern** (`feld` in `mexLack`): keine Lagen, die durcheinanderstechen, Kanten genau an Fahrbahn und Bande.
- **Abriebflecken klein halten** (unter 25 cm): große helle Ellipsen auf Lack wirken wie Wasserflecken.
- **Der „Rasen“ zwischen Absperrung und Stadionrängen ist Kunstrasen,** der nur zum Rennen liegt; im Luftbild ohne Rennen ist dort Asphalt.
- **Durchblick auf ein Wahrzeichen:** Bäume und Büsche im Sichtkeil aus allen Quellen entfernen, erst danach beurteilen, ob das Bauwerk zu klein ist.
- **Bodenraster lag bis 0,72 m unter Asphalt und Randstein,** obwohl `groundY` nur 0,55 m absenkt: `applyElevation` zieht das Raster zusätzlich unter die Straßenhöhe, und zwar bis zur Ersatzbreite von `WL`/`WR` (60 m), wo keine feste Bande steht. In Jeddah, Katar und Miami am 26.12. gemessen: dort nicht sichtbar (`rastertief.js`). In Mexiko auf `HW + 3` begrenzt und die Absenkung auf 10 cm (unter gemessenem Asphalt 22 cm) gesetzt. Messen: Strahl von oben gegen `placeY`, danach prüfen, dass das Raster nirgends durch die Asphaltflächen sticht.
- **Zahl der geprüften Objekte in `klippf`/`klippd` schwankt mit der Ausblendung:** einmal 120, einmal 1184 Objekte. Nur Läufe mit gleicher Zahl vergleichen.

- **Großes Dach auf Stützen (Baseball-Stadion, 26.12.):** Stützenköpfe aus der Dachform selbst rechnen, nicht mit festem Abstand, sonst enden sie frei in der Luft oder stechen durch. Dunkle Sockel unter dem Dach heller ansetzen als auf dem Foto, sonst sind sie im Dachschatten ein schwarzer Block. Baumreihe an der Bande erst nach dem Bau setzen, sie bestimmt den halben Eindruck.

- **Fachwerk aus dünnen Zickzackstäben wirkt wie loser Draht:** Ober- und Untergurt durchgehend und dicker als die Streben, dazu Pfosten an jedem Knoten. Lamellenwand als Zeichnung in Metern mit dunklen Fugen statt Trapezblech. Dachhaut unter `unterLicht` leicht bläulich ansetzen, sonst wird sie gelb.

### Madrid (26.12.)
- **Höhenmodell Spanien:** Der Kartendienst des IGN liefert als TIFF gerundete oder leere Werte; als ASCII-Raster abfragen.
- **Erdarbeiten nach der Höhenmessung:** Das amtliche Modell zeigt das Gelände vor dem Bau. Unterschied zwischen gefahrener Höhe (OpenF1) und Modell je Streckenmeter zeichnen: zeigt Einschnitte, Dämme und Unterführungen sofort.
- **KI-Bilder und Entwürfe in Bildersammlungen neuer Strecken:** An falscher Schrift, unmöglichen Zäunen und fremden Bauten erkennen. Jedes Foto vor der Verwendung einem Streckenmeter zuordnen; gelingt das nicht, nicht verwenden.
- **Zustand vor dem Rennen ist nicht der Rennzustand:** Auf Rundgangsfotos fehlen Lackfelder und Planen, die zum Rennen da waren.
- **Sitzplan zeigt Tribünen, die nie aufgebaut wurden.** Das Rennfoto gilt.
- **Rundgangsfotos blicken oft gegen die Fahrtrichtung:** zuerst Seite von Randstein und Tafel prüfen, dann den Kamerastandort festlegen. Die gelbe Brücke war dadurch lange am falschen Meter gesucht.
- Mappenkamera früh anlegen und am Fotostandort bestimmen. Das Spiel wertet den Bildwinkel nicht aus; Spielbild stattdessen auf den Bildwinkel des Fotos zuschneiden (mittlere 66 Prozent).
- **Neue Strecke mit gemessenem Boden** muss in der gemeinsamen Randsteinzeile stehen, sonst baut die Automatik eigene Randsteine daneben.
- **Dünne Lacklagen auf überhöhter Fläche stechen durcheinander:** Streifen eines Bands in eine Zeichnung legen, ein Netz statt drei (`bahnen` in `madLack`).
- **Asphaltzacken im Lack an einem Buckel:** `yasNetz` teilte Kanten unter 3,2 m nicht weiter. Für Madrid jetzt bis 1 m; auf anderen Strecken mit Buckeln (Austin, Mexiko) an denselben Zacken zu erkennen.
- **Freie Bande schwebt über einer Senke (bis 60 cm):** Die Höhe wird über 12 m geglättet. Für Madrid einmal statt dreimal, dazu ein Fuß in Bandenfarbe bis unter den Boden (`jedPlane`). `bandenstufe` und `bandenboden` hatten die Stelle nicht als Fehler gezeigt.
- **Hellblaue Oberkante an der freien Bande:** Der Ausschnitt der Tafelzeichnung war mit .117 höher als eine Zeile (1/9 = .111), die Nachbarzeile ragte herein. Bei neun Bandenfarben .104.
- **Tafel wird grau:** `rueckGrau` erkennt die Rückseite an der Laufrichtung der UV-Werte. Ergänzte Flächen brauchen dieselbe Richtung, nie gleiche UV-Werte an allen Ecken (weiße Punkte durch das Relief).
- **Angeschnittene Tafel am Zuganfang:** Beginn von `…_OFFEN` und Anfang des freien Zugs müssen auf 4 m genau zusammenfallen; danach jeden Übergang aus 10 m ansehen. Kein Prüflauf meldet das.
- **Wiesenstreifen des Nachbarteils überspannen Lack:** Büsche und Streifen auf Lackausläufen über `excl` sperren.
- **Tribünenbaustein `rang`** folgt dem Bogen der Bande; gerade Blöcke ließen Lücken.
- **Ein Haus kann in drei Quellen stehen** (`OSM_…`, `umfeld.json`, eigener Bau); beim Entfernen alle drei prüfen.
- **Doppelter Schlüssel in `WEG`** überschreibt den ersten still.
- **Glasfarbe bei `wzCGlas`** ändert sich nur über den Shader, nicht über die Werkstofffarbe.
- **Einseitige Wandzüge** zeigen nur ihre Innenseite: von der anderen Seite ansehen.
- **Gepunktete sandfarbene Linie unter festen Banden:** Die Erdschürze (`skirtM`) scheint zwischen Tafel und Belag durch. Die Tafel beginnt in Monaco und Madrid 7 cm tiefer. Betrifft vermutlich weitere Strecken, dort nicht geprüft.
- **Zeltdach wirkt aus Fahrersicht wie ein Gitter:** Das Fachwerk war im Foto unter der Plane gar nicht zu erkennen. Geschlossene graue Untersicht mit `unterLicht` und kräftige vordere Pfosten (`D.schlicht`, `D.pf`).
- **Dächer standen an den falschen Blöcken:** Die Rundgangsfotos waren gegen die Fahrtrichtung aufgenommen. Vor dem Bauen die Blickrichtung über Blocknummer, Farbband und Krümmung bestimmen.
- **Lackfeld mit Schrift als eine Zeichnung** (`feld(...)` samt `wort`), nicht als zwei Lagen; das Ende läuft an der weißen Linie spitz aus.
- **Asphalt wirkt neben dem Foto zu hell:** erst messen. Die Mittelwerte lagen im Spiel bei 59 bis 103, auf den Fotos bei 59 bis 144; der Eindruck kam vom Bildausschnitt.
- **Hallentore und Lisenen melden bündige Rückseiten als „flimmern“:** Fehlalarm, trotzdem aus Fahrersicht ansehen.
- **Bild geöffnet, bevor es fertig war:** Unter gleichem Namen lag noch die alte Aufnahme. Zieldatei vor jeder Aufnahme löschen.
- **`boxendicht` meldet offene Lackausläufe als Loch:** waagerechte Messstrahlen vom Asphalt gegen die Bande zählen (15.510 Strahlen, 0 Lücken), danach Ein- und Ausfahrt ansehen.
- **Rundgang dauert länger als 15 Minuten:** Das Warten bricht ab, das Skript läuft weiter; nicht neu starten.

- **Bremstafeln als Maßstab:** Steht auf dem Foto die Tafel 100 neben einem Bauwerk, muss sie es im Spiel auch. In Madrid saßen die Tafeln 42 m zu früh; dadurch war auch der Kamerastandort der Mappe falsch und die Bildwand schien zu fehlen.
- **Fehlt ein Bauwerk im Mappenbild,** zuerst von oben auf den Weltpunkt sehen (`mad_wv`) und dann den Kamerastandort prüfen, erst zuletzt am Bau ändern.
- **Tunnel nach Foto von außen abgedunkelt war innen unfahrbar schwarz:** Die Abdunklung hängt jetzt von der Lage der Kamera ab. Tunnel immer auch von innen ansehen.
- **Klipp-Meldungen vor dem Ansehen sortieren:** Strahl aus Fahrerposition auf jede Stelle, das Gelände als Verdecker mitzählen. Aus 112 Stellen wurden 14.
- **Schachbrettdach** als Textur, nicht aus Stäben; Stäbe wirken aus der Ferne wie Drahtgeflecht.
- **Große Lackfläche** als eine Zeichnung unter das Randband legen, sonst sticht sie durch.
- **Werkstoffname doppelt belegt** (`M.zg`): Der zweite Bau bekommt still den Werkstoff des ersten. Vor `M.x ||=` nach dem Namen suchen.
- **`inBld` gibt es im Bautenblock nicht;** der Aufbau bricht dort ab.
- **Leistung mit derselben Messung vergleichen:** `leistung.js` ergab 375 Aufrufe, die Messung mit und ohne Autos 342; beide setzen Autos und Kamera verschieden.
- **Leistung, Bodenraster (26.12.):** Das gleichmäßige 17-m-Raster kostete auf jeder Strecke 130.000 bis 200.000 Dreiecke je Bild. `kachelGrob()` fasst ebene Zellen ab 40 m neben der Strecke zusammen (Spa 180.000 auf 92.630 im ganzen Netz, Zähler `__kachelGrob`). Vergleich im selben Aufbau: `window.__ohneGrob = 1`, neu bauen, Bilder, dann `kachelGrob(trackGroup)` und dieselben Bilder; nur so sind Bäume und Büsche gleich. Vor weiteren Leistungsarbeiten zuerst `lei.js` nach dem größten gemeinsamen Posten fragen.

- **Leistung, ferne Häuser (26.12.):** Instanznetze mit Fernstufe lagen in vielen kleinen Kacheln. Was weiter als die letzte Umschaltgrenze + 60 m von der Strecke steht, kommt in `chunkInstances` jetzt sofort als Fernstufe in viermal so große Kacheln (Zähler `__fernKachel`, außer Spielberg). Monaco m 2987: 461 auf 352 Aufrufe, 1,41 auf 1,10 Mio. Dreiecke, kein sichtbarer Unterschied.
- **Leistung, Bodensäume (26.12.):** Lack-, Kies- und Randsäume lagen als viele kleine durchsichtige Netze mit demselben Werkstoff da (Ungarn 12 Netze mit zusammen 900 Dreiecken). `saumBuendel()` legt sie am Ende von `chunkStrips` zusammen (Zähler `__saumBuendel`, außer Spielberg und Nordschleife): Ungarn 438 auf 368 Aufrufe, Bild gleich. Neue Bodenlagen immer mit gemeinsamem Werkstoff bauen, nicht je Stück einen Klon.
- **Palmenkronen wie Schirme (Madrid):** Der Durchhang der Wedel war zu stark. Halb so viel Durchhang, Winkel von fast senkrecht oben bis steil nach unten verteilen, das untere Drittel trocken braun.
- **Werkstoff aus `M` vor seiner ersten Zuweisung benutzt (Austin, Käfigsteg):** `M.bt2 ||= …` stand weiter unten, oben war er leer und alle Brücken fehlten still. Beim ersten Gebrauch selbst mit `||=` anlegen, danach `__cotaBauF` abfragen.
- **Kein Foto von einem Bauwerk:** Ein vergrößerter Ausschnitt aus dem Luftbild samt Schattenwurf reicht für Grundriss, Neigung und Stützen (Käfigsteg Austin).
- **Prüfskripte dürfen nie das ganze Sitzungsprotokoll laden** (Speicher voll), nur die nötige Zeile suchen.
- **Messschleife zeigt überall dieselben Zahlen:** `__view` bewegt die Kamera erst mit dem nächsten gezeichneten Bild. Vor jeder Messung `await shot(...)`.

### Madrid, Kritikerfunde (26.12.)
- **`hangNetz` und `BOESCH` im Bautenblock bleiben unsichtbar:** `standSchief()` leert die Sammelliste vorher. Eigenes Netz mit `TEX.grassP` und `userData.flat` anlegen; Probe: `BOESCH.length` nach dem Aufbau muss 0 sein.
- **Schrift fehlt still:** `rechts` und `links` sind einseitig, die Tafel zeigte nach hinten. Zuerst die Laufrichtung prüfen, nicht die Farbe.
- **Seite „innen“ beim Blick gegen die Fahrtrichtung:** links im Bild ist dann rechts der Strecke; eine Sperrfläche lag dadurch auf der falschen Seite.
- **Bewuchs hat mehrere Quellen:** Busch entfernt, dahinter stand noch ein Baum aus dem Waldraster (auch dessen Wiesenzweig). Sperre vor die Abfrage setzen.
- **Tribünenwange:** eine gerade Linie knapp über allen Stufen statt eines Kastens je Reihe; `offen: 1` in `rang` baut stattdessen ein Gerüst.

### Baku, „Das sieht gezeichnet aus“ (Nutzer 26.12.)
- **Große Wände nie einfarbig mit `putz`:** Philharmonie wirkte gezeichnet, obwohl Form und Maße stimmten. Eigener Vierer-Atlas je Wahrzeichen (`tools/textur/baku_phil.py`: Fugenputz, Stuck, Blendbogen, Holzerker), Werkstofffarbe = Zielwert geteilt durch Texturmittel. Bögen und Erker als Foto auf die Rundung legen statt aus Leisten bauen. Trapezblech (`blech`) auf runden Dächern gibt wellige Streifen, dort Stuck nehmen.
- **Hügelnetz nie nur mit Eckpunktfarben:** `landHook` (braucht `uv` und `aF`) plus Baumreihen quer zum Hang in einem Zeichenaufruf (`bakhang`). `horizTex` ist dunkel, Farbe rund (2,3 / 2,35 / 1,7), sonst wird der Wald schwarz.

### Schikanenstrafe und Ferne (26.12.)
- **Strafe für Abkürzen gilt überall (Auslöseregel überholt, siehe „Track Limits“ bei 3.14):** `schikanenZonen(key)` findet Schikanen aus der Krümmung, `cutCheck` zählt Meter innen neben der Bahn (über 10 m) oder gesparten Weg (über 5 m). Nur Meter innen zu zählen übersah gerade Fahrten über die Sehne (Zandvoort, Miami, Mexiko, Monza erste Schikane): dort ist man abwechselnd innen und außen. Prüfen: `tools/pruefen/schikanen.js`, rechnet alle Strecken in einer Minute ohne Aufbau.
- **Ferne vor dem Umbau messen:** `tools/pruefen/fernsicht.js` listet, welche fernen Flächen ohne Fototextur beim Fahren wirklich sichtbar sind; in Mexiko keine. `horizTex` ist bereits eine Fototextur, `tex.js` meldet sie fälschlich als gezeichnet.
- **Runde Blechdächer an Wahrzeichen:** Stuck plus Stehfalze (`falz`), kein Trapezblech.

### Freie Flächen (26.12.)
- **Bande steckt halb im Asphaltauslauf (Jeddah m 1290, 26.12.):** Der Auslaufstreifen liegt auf Straßenhöhe samt Querneigung, `freierZug` folgte dem tieferen Gelände. Höhe dort auf `ELEV + bankY` heben, Enden über 16 m auf die feste Bande führen (Jeddah, Miami). Nur `ELEV` ohne `bankY` erzeugte an anderer Stelle eine neue Stufe von 38 cm. `bandenstufe.js` meldete 0; `tools/pruefen/zugende.js` zeigt Stufen an den Enden und eingesunkene Stücke. In Bahrain meldet es viele Enden, dort sind die Leitplanken in echt versetzt; am Bild entscheiden.
- **Keil fehlt in einer Asphaltfläche (Suzuka Schikane, 26.12.):** `muldeNetze()` löschte Dreiecke, die über 60 cm neben der Straßenhöhe liegen, als „doppelte Nachbarstreifen“, auch bei freien Flächen. Diese (`fixed` und `flat`) sind jetzt ausgenommen (Suzuka, Interlagos, Monaco angesehen). Suche nach verschwundenen Dreiecken: Setzer für `geometry` am Netz abfangen und die Aufrufstelle ausgeben, nicht Filter raten.

- **Dunkle Mulden in der Wiese der Nordschleife (26.12.):** `hangSpalten()` brach dort wegen einer Größengrenze still ab, alle Löcher zwischen den Wiesenstreifen blieben offen. Läuft jetzt fensterweise (300 Streckenpunkte). Gemeinsame Bausteine mit Größengrenze je Strecke über ihren Zähler prüfen (`__hangSpalt`). Bei Fenstern jede Zelle nur einmal füllen und die Kachelgröße des Nachbarstreifens nehmen, sonst bleibt ein andersfarbiger Fleck.
- **Böschung des Nachbarteils schiebt sich vor die Mauer (Suzuka m 1755 bis 1862):** `hangVorBande([[von, bis, Seite]])` teilt die Wiese dort fein und legt sie vor der Mauer unter die Straße, Zähler `__hangVorBande`. Eigene Asphaltflächen bleiben bis zur Mauer auf Straßenhöhe, nicht auf `placeY`.
- **`bandenboden.js` maß feste Banden ohne Straßenhöhe (26.12.):** `bankY` enthält `ELEV` nicht; alle Werte hängen dann am Höhenprofil (Barcelona, Monaco, Baku) und verdecken echte Funde. Behoben. Hängen Meldungen am Höhenprofil statt an Orten, zuerst das Messskript prüfen.

### Tageszeit im Rennen (Abu Dhabi, 26.12.)
- **Licht während des Rennens ändern ohne Ruckler (`ABEND`):** Lichtanzahl und Shader nie ändern, nur Werte. Spiegelung und Umgebungslicht vor dem Start für fünf Zustände berechnen und mischen; Himmel in zwei Würfeln überblenden, die nächste Stufe eine Seite je Bild. `scene.fog` nie neu anlegen, nur Farbe setzen. Geprüft: 0,5 ms Rechenzeit je Schritt, keine neuen Shader oder Texturen.
- **Prüfen:** `window.__abend = 0 … 1` stellt den Zeitpunkt fest. Danach Fahrbahnfarbe messen: Fällt das Sonnenlicht weg, bleibt der Blaustich von Flutlicht und Umgebung übrig (Farbe `fl` je Zustand).
- **Dämmerung zu bunt:** Himmelsfarben wirken durch die Bildabstimmung viel satter als der Farbwert; Mitte und Horizont fast grau ansetzen.

### Fotoabstimmung (26.12.)
- **Fotolook an Rennfotos messen** (Helligkeitsstufen, Buntheit, Farbton Grün und Himmel), dann nur helle, wenig bunte Flächen und Grün verändern. Fast neutrale Flächen ausnehmen, sonst wird die weiße Linie bläulich; Schwarzpunkt an dunklen Banden prüfen.
- **Shader ausprobieren ohne Neubau:** `finishPass.material.fragmentShader` ersetzen und `needsUpdate = true`.

### Startgitter messen (26.12.)
- **Während der Überblendung zeichnet jeder nahe Gegner beide Stufen.** Vor jeder Messung `for(let i=0;i<14;i++)updateMeshes(0.033)`, sonst sind die Dreiecke bis zur Hälfte zu hoch. Schatten kosten im Startgitter wenig, die nahen Gegner viel.
- **`gv.sh`:** als Ziel nur den Dateinamen angeben, sonst sieht man ein altes Blatt an.

### Speicher (26.12.)
- **Rohlisten eines Bausteins bleiben im Speicher,** solange irgendeine seiner Funktionen erreichbar ist (`wzABau`, Monaco 200 MB). Nach dem letzten Netz leeren (`CH.clear()`). Prüfen mit `probe.py … --halde`, nicht nur Aufrufe und Dreiecke messen.
- **Netzkopien nach dem Laden freigeben (`speicherFrei`):** Netze und Zeichnungen liegen nach `warmUpTrack()` auf der Grafikkarte, die Kopie im Arbeitsspeicher wird geleert (Madrid 213, Monaco 143, Abu Dhabi 134, Spielberg 94 MB). Code, der im Rennen Eckpunkte liest oder schreibt, muss über `bewegt(o, f)` angemeldet sein, sonst bricht das Zeichnen ab (Fund: wehende Netze in Abu Dhabi). Prüfläufe behalten die Netze (`__cpuBehalten`); wie beim Spieler prüft nur `probe.py … --race --frei`, nach jedem neuen bewegten Teil laufen lassen.
- **Grafikkarte verloren (Handy lange im Hintergrund):** `webglcontextrestored` baut die Strecke neu, geprüft mit `WEBGL_lose_context`.
- **`ffffff:glas` in `tex.js`** heißt nur „durchsichtig ohne Textur“: In Las Vegas waren es Randlinien und Lampenschein, kein Fund.

### Brücke Abu Dhabi m 2757 (26.12.)
- **Glatte graue Brückenunterseite** (gefunden mit `glatt.js`): `unterLicht(bauStruktur(…, 0), .3)` gibt Betonplatten. **Palme wuchs durch die Brücke:** `excl` galt nur für die Widerlager; die ganze Brückenlinie sperren. Palmen stehen je Bau anders, deshalb rechnerisch prüfen (Instanzen im Abstand zur Brückenlinie), nicht nur am Bild.

### Kontaktschatten an Banden (26.12.)
- **„Sieht zu pixelig aus“ (Nutzer):** Ein schmaler Verlauf in der Schattenkarte (19 cm je Bildpunkt) zeigt linear gelesen Streifen und Stufen. Mehr Messstrahlen halfen nicht. Lösung: Verlaufsband genau auf der Bandenlinie in die Kachel multiplizieren (`kScene`) und bis 45 m kubisch lesen (`BAKE_NAH`). Jedes Schattenbild vor dem Weitermachen vergrößert und schräg ansehen.
- **„Due Mauer sticht jetzt zu sehr raus“ (Nutzer):** Ist der Boden am Fuß fast schwarz, die Mauer aber hell, wirkt sie davorgesetzt. Rund ein Drittel der Stärke (.35) reicht; Stärken in einem Lauf über `window.__kontakt` und `bakeShadows()` vergleichen, bevor ein Bild hinausgeht.
- **Banden fehlen in der Höhenkarte von oben,** sie sind hauchdünn; Verdeckung dort immer über `WL`/`WR`/`ZWALL` rechnen.
- **Mindesthelligkeit unter Brücken (`bakeMin`)** gehört in den Backschritt (`aoMin`), beim Lesen hob sie jeden feinen Schatten wieder auf.

### Kleine Funde (26.12.)
- **Lack löst sich am Randsteinanfang von der weißen Linie (Baku m 200):** Die Innenkante sprang mit dem ersten Randsteinpunkt 1,5 m nach außen, der Randstein ist dort aber noch spitz. An beiden Enden läuft der Lack jetzt 14 m weit unter dem Randstein durch.
- **Stadiondach Miami bleibt glatt:** in echt eine glatte Platte. Blechstruktur (Art 4) probiert, am Bild kein Unterschied, zurückgenommen. Fund „einfarbig“ zuerst mit dem Foto vergleichen.
- **Abu Dhabi bei Regen:** Den Sonnenuntergang hatte ich eigenmächtig auf trockenes Wetter beschränkt, der Nutzer hat nachgefragt. Einschränkungen gleich beim Übergeben nennen. Der Verlauf bei Regen (`ABEND.nass`) ist seit dem Go vom 26.12. an.
- **Regen im Flutlicht blieb schwach (Abu Dhabi):** Auf Strecken ohne `TH.night` war `WX.lamps` leer, dadurch fehlten Lichtkegel und Lichtkarte. Erst `WX.lamps.length` und `RAINC.n` abfragen, dann an Helligkeiten drehen.
- **Strecke baut langsam:** mit `probe.py … --profil` nachsehen, welche Funktion rechnet. Fast immer war es eine Suche über alle Streckenpunkte oder Vielecke je Bodenpunkt: Ergebnis je Zelle merken oder Zellenliste vorschalten (`TERRZ`, `VIELECK`). Danach Summe aller Eckpunkte alt gegen neu mit festem Zufall vergleichen, sie muss genau gleich sein.
- **Knopf „nicht da“ im Test:** `APPL.start()` läuft erst 3 s nach dem Laden; wer vorher misst, bekommt überall „nein“. Ein Nein zählt nur, wenn derselbe Test an anderer Stelle ein Ja liefert. `standalone` erkennt eine APK mit WebView nicht, dafür wird zusätzlich `; wv)` in der Browserkennung geprüft.
- **`sw.js` fehlte bei der Veröffentlichung von 3.12:** Das eigene Commit-Skript nahm nur `docs`, `index.html` und `tools` auf. Vor jedem Push auf `main` muss `git status` leer sein, danach `sw.js` online auf die neue Version prüfen.
- **Download-Test:** `node tools/menue/app_download.js <ordner>` immer mit leerem Profil; ein Rest vom vorigen Lauf zeigte „fehlen 2“ und bewies nichts. `liveries/` steht jetzt in der Prüfsummenliste, nach jeder Änderung dort `python3 tools/dateiliste.py`.

### Wärme und Ruckler am Handy (3.13, 26.12.)
- **Mehrere `render()` je Bild ins selbe geglättete Ziel** lösen es jedes Mal auf (Helm- und TV-Kamera dreimal). `resHold`/`resFree` halten bis zum letzten zurück; neue Zusatzansichten dort einreihen. Tiefe nur kopieren, wenn ein Effekt sie liest (`finSync`).
- **`needsUpdate` lädt den ganzen Puffer hoch.** Immer nur den benutzten Teil (`nahHoch`), lebende Teilchen dicht packen. Messen: `bufferSubData` abfangen und Bytes je Bild samt Spitze zählen, bei voller Fahrt.
- **Prüfbild steht, Messung überall 0:** `probe.py` setzt nach jeder Aufnahme `REBUILD = true`, das Spiel läuft dann nicht. Vor jeder Messung `REBUILD = false`, Start über `SG.on = false; SG.armed = true; lightsT = 99`, Autopilot braucht `profBot`. Immer `raceState` und `pl.v` mit ausgeben. Regen: `window.__wx('heavy', 1)`, nicht eine Zahl.

### Ruckler durch die Bildtakt-Begrenzung, Pflanzen in Tribünen (3.14, 27.12.)
- **Jede Taktbegrenzung mit nachgebildeten Bildschirmraten prüfen** (`node tools/pruefen/bildtakt.js`: 60, 80, 96, 120 Hz und Wechsel dazwischen). 3.13 kannte nur 120 Hz; bei 80 und 96 Hz und beim Umschalten durch das Handy kamen die Bilder ungleichmäßig. Ein ungleicher Takt ruckelt sichtbar, auch wenn genug Bilder kommen. In der Cloud nur gerechnet, am Gerät zu bestätigen.
- **Pflanzen in Tribünen:** `tribuenenFrei` prüfte nur den Stamm und nur Tribünen aus `__standGroups`. `pflanzenFrei()` prüft zuletzt alle Pflanzen samt Kronenradius gegen die gebauten Zuschauer (Zähler `__pflanzenWeg`). Messen mit `tools/pruefen/baum_tribuene.js` (ohne `--frei`), Ziel 0; Melbourne hatte 15.
- **Fototafel ferner Bäume ist breiter oder höher als der 3D-Baum** (Feld 256 × 448): Abstände mit dem größeren Maß rechnen.

### Track Limits (3.14, 27.12.)
- **Strafe ohne Abkürzen (Nutzerfund):** Die alte Regel zählte Meter innen neben der weißen Linie; zehn Meter auf dem 1,5 m breiten Randstein reichten. Das Prüfskript fuhr nur Mitte, Sehne und außen, nie normal über den Randstein. Jede Strafregel auch mit normalem Fahren prüfen (Randstein, erste Kurve verpasst), nicht nur mit dem Verstoß.
- **Neue Regel:** alle vier Räder jenseits des Randsteins UND kein längerer Weg als der kürzeste erlaubte (`cutWeg`, gespannter Faden). 3 s leicht, 5 s quer durch; beide heißen „Track Limits“. Enge Schikanen (Monaco Hafen, Ungarn) sparen kaum Weg, dort entscheidet der Abstand innen.
- **`probe.py` kürzt die Zeile `RES` auf 1.500 Zeichen:** lange Ergebnisse aus `res.json` lesen.

### Aufprall, Grafikwechsel, Reifen (3.17, 27.12.)
- **Unsichtbare Wände:** Der Aufprall rechnete mit `WL`/`WR`, auch wo die sichtbare Bande als freier Zug (`ZWALL`) woanders steht. Jetzt `zCheck` am gezeichneten Zug, `wandBei` zwischen den Streckenpunkten. Prüfen: `tools/pruefen/wand_aufprall.js` fährt alle 10 m rechnerisch nach links und rechts; `fern` nennt Orte ohne sichtbaren Zug.
- **Schwarzes Bild nach Grafikwechsel im Rennen:** nur über `neuImRennen()` neu bauen (`buildTrack` ohne `placeOnGrid`, danach vorwärmen), nie `buildTrack` allein.
- **Abkürzen durch das Innenfeld (3.18):** `abkCheck` vergleicht Fortschritt mit gefahrenem Weg vom Verlassen bis zur Rückkehr; über 6 m Gewinn 5 s, je weitere 30 m 5 s mehr. Prüfen mit `tools/pruefen/abkuerzung.js` (M, R, A müssen 0 sein).
- **Strafe statt Bande (Mexiko, Nutzer 27.12.2026: „Ich habe gesagt nur mit Strafe lösen!“):** Wo in echt keine Bande belegt ist, keine erfinden. Den unsichtbaren Aufprall abschalten und das Abkürzen nur bestrafen.
- **Reifen, gelbe Pixel am Umriss und zackige Schatten (3.18):** Flankenaufdruck bei flachem Blick ausblenden, Schatten 5 cm außerhalb des Gummis abfragen, Rauheit am Start nicht unter .33 (sonst zeichnet der Glanz die Facetten nach).
- **Knöpfe:** `tools/menue/pruefen.js` meldet Text, der aus Knöpfen ragt; längsten Liedtitel mitprüfen.
- **Keile auf runden Teilen im Shader:** Radius je Eckpunkt als `varying` übergeben, nicht im Bildpunkt aus der Sehne rechnen.

### Autolack von oben (3.26, 30.12.)
- **Zerrissene Schriften und Flecken von oben:** Die Seitenansicht wurde auf waagerechte Flächen gezogen. Jedes F1-Team hat jetzt eine eigene Ansicht von oben (`top` in `tools/sticker/<Team>.json`); `backen.js` blendet je nach Neigung der Fläche über.
- **Schwelle der Überblendung (`bn.y`):** zu niedrig (.30) schneidet Seitenschriften oben an, zu hoch (.45) zieht Seitenschrift auf die Haube. Gewählt .38 / .40 bis .56 / .43 bis .61. Nach jeder Änderung alle elf Teams von oben UND schräg ansehen.
- **Leuchtendes Rücklicht nie als massive Platte:** `rlLeds` zeichnet einzelne LEDs, dadurch wird auch der rote Schein auf der Straße klein.
- **Nach einem Skript, das Notizen ergänzt, `git diff` lesen:** Einmal hatte es nur alte Zeilen verdoppelt.

### Bildtakt und späte Uploads (3.27, 30.12.)
- **Begrenzung auf 60 Bilder ruckelt trotz genug Bildern:** Berechnen und Zeigen trennen (`FPACE`, `fpRechne`, `fpZeig`), Spielzeit glätten. Nach Größenwechsel oder ohne `composer` direkt zeichnen, sonst blitzt es schwarz (`bildNeu`).
- **Texturen, die `TextureLoader` nach dem Vorwärmen liefert,** landen erst beim ersten Zeichnen auf der Grafikkarte: im Ladeaufruf `renderer.initTexture` mitgeben. Messen mit `tools/pruefen/spaetshader.js`.
- **Bildvergleich „0 Unterschied“ immer mit Helligkeit ausgeben:** Ein leeres Bild ergibt ebenfalls 0. Nur mit `--race` messen.

### Sprache (3.28, 30.12.)
- **Neuer sichtbarer Text** braucht einen Eintrag in `sprache.js` (`D` oder `M`), Text in CSS-`content` oder `fillText` eine eigene Behandlung, siehe `SPRACHE.md`.
- **Knöpfe auch im Pausenmenü im Querformat ansehen:** „Nächstes Lied“ war seit 3.18 oben und unten angeschnitten; die Überlaufprüfung hatte es nicht als Fehler hervorgehoben.

### Historische Cockpits (30.12.)
- **„Die neuen Cockpits sehen schlechter aus als die Vorlagen“ (Nutzer 30.12.):** Vorgelegt, obwohl der Vergleich mit dem alten Stand fehlte. Vor jedem Vorlegen alt, neu und Originalfoto groß untereinander; ist ein einziger Punkt schlechter als vorher, ist es nicht fertig. Glatte einfarbige Werkstoffe durch Narbung, Blech oder Carbon ersetzen (`roadLeder`, `roadNarbe`), Spiegel mit `roadSpiegel`.
- **„Cannot access … before initialization“:** eine Konstante aus einem späteren Block in einer früh laufenden Funktion; eigene Hilfsvektoren in die Funktion legen.
- **Immer auch bei vollem Lenkeinschlag ansehen:** Weiße Splitter hinter dem Lenkrad erschienen erst dann. Ort mit einem Strahl durch den Bildpunkt bestimmen, dann eine `fix`-Regel eintragen; die erste passende Regel gilt und erfasst auch Lenkradspeichen.
- **Vor dem Entfernen klären, was das Teil ist:** Die „schwarzen Flossen“ am MP4/4 sind die echten Endplatten. `weg` legt außerdem den Lack darunter frei.
- **Räder stecken in `L[l].wp[k].spin/steer`** (Listen, keine Objekte), nicht in `.w`. Ein Fehler in `histPrep` lädt den Klassiker still nicht; `histLoad` im Prüfskript mit abgefangenem `console.warn` aufrufen.
- **Schwarzes Bauteil im Innenraum:** zuerst per Strahl das Netz bestimmen (A-Säule war `interior`, nicht `black`). Nachts wird aufgehellter Himmel wieder schwarz, darum auch das Nachtbild ansehen (`ROAD_HIM`).
- **Hände aus Kugeln wirken wie Wülste:** Mulden zwischen den Mittelhandknochen und feineres Netz (`handWeich`), Schaft eng ans Handgelenk.
- **Je Knopffarbe ein Werkstoff kostet je einen Aufruf:** ein Netz `cockpit_knopf` mit Eckpunktfarben. Netze, die nach dem Umbau leer sind, ausblenden (MP4/4: +34 auf +12 Aufrufe).
- **Drehkörper aus `LatheGeometry`** nach `rotateX` nicht noch einmal umdrehen. `gummi.jpg` ist ein Atlas mit zwei Hälften.
- **Lackwerte über 1 (F2004)** strahlen nachts und bei Regen orange und flach; stark spiegelnder Lack wird am Tag durch den Himmel himbeerrot. Lack immer bei Tag, Nacht und Regen ansehen, `envMapIntensity` im `lack`-Eintrag begrenzen (sechster Wert).
- **Weiße Splitter im Radinneren** sind keine Karosserieteile, `fix` erfasst sie nicht: `radGrau` setzen (Faktor, rund .1).
- **Eckige Griffe:** `histRund`. **Maße in `HIST_ZEICH`:** `k` ist je Millimeter. **Reifenschrift** je Seite auf Spiegelschrift prüfen. Überhängende Wandstreifen werden schwarz.
- **Heißladen (`heiss.py`) erfasst die Anzugtabelle nicht,** Handschuhfarben erst nach einem Neubau beurteilen.
- **Erstes Bild nach dem Öffnen der Strecke ist unbrauchbar** (falsche Kamera). Regen in `dauer.sh js`: `window.__wxForce = 'heavy'`, `__wx` wird vom Rennstart zurückgesetzt. Messskripte brauchen eine offene Strecke, sonst warten sie still.
- **Last nur bei gleicher Grafikstufe vergleichen:** `probe.py` öffnet mit `high`, mit `--gfx ultra` kommen durch die Umgebungsverdeckung rund 229 Aufrufe dazu. Stufe (`S.gfx`) und aktive Durchgänge immer mit ausgeben.
- **Spiegel zeigt nachts im Prüfbild noch Abendhimmel:** nur im Standbild; im laufenden Rennen zeichnet `roadSpiegel()` ihn neu. Vor der Aufnahme einige Bilder laufen lassen.
- **Vergleichsfoto zuerst dem richtigen Modell zuordnen:** Zum Ferrari 312 lag das Foto eines älteren Ferrari in der Mappe, bis kurz vor dem Vorlegen.

### Hände und aufgesetzte Teile (30.12.)
- **„Das Lotus Logo schwebt noch“ (Nutzer):** Aufgesetzte Teile (Zeichen, Naben, Knöpfe) immer schräg und bei Lenkeinschlag ansehen, nicht nur von vorn; die Nabe hinter der Platte mit bauen.
- **Hand steckt im Griff, am Bild kaum zu sehen:** Der wirkliche Griff ist am unteren Ende dicker als der angenommene Zylinder. Nach jedem Umbau von Hand oder Lenkrad `tools/lenkrad/check_lenkrad.py` laufen lassen, Abstand muss über 0 mm liegen.
- **„Die Hände clippen noch“ (Nutzer):** Nur zwei von zehn Lenkrädern waren gemessen. Einen Fund sofort an allen Autos prüfen, gegen das wirkliche Netz (`hand_klipp.py`), immer auch bei vollem Einschlag im echten Cockpitbild.
- **Leere Stulpe oder Knick am Handgelenk:** Ärmelende muss in der Stulpe liegen; Ringe messen statt Winkel vermuten. Der Unterarm folgt der Hand.
- **Punktlinie um dunkle Kanten bei Nacht:** Relief (`bumpN`) im Streiflicht; am Umriss ausblenden, nicht an Rauheit oder Farbe drehen.
- **Shaderproben:** je Lauf einen neuen `customProgramCacheKey`, sonst sieht man die alte Fassung. Der erste Eintrag eines Aufnahmelaufs zeigt das falsche Auto.
- **Zweites `window.__race` in derselben Sitzung lädt die Seite neu:** vorher `running = false` setzen.

### Neues Menü (3.31, 30.12.)
- **Alte CSS-Regeln mit `!important` wirken weiter:** `input[type=range]{height:4px!important}` machte die Regler unbedienbar, `th{font-size:10px!important}` die Tabellenköpfe zu klein. Im neuen Menü dieselbe Eigenschaft ebenfalls mit `!important` setzen und danach am Gerät bedienen, nicht nur ansehen.
- **Schräge Schrift erschien gerade (`#menu * { font-style: normal !important }`):** Im CSS stand `italic`, am Bild war alles aufrecht, fünf Durchsichten hatten es übersehen. Fertige Seiten immer direkt neben den abgenommenen Entwurf legen und Schriftart, Schräge und Gewicht vergleichen; innere Elemente (`span`) mit erfassen.
- **„Die LED Wand fand ich aber schöner“ (Nutzer):** Beim Umbau waren LED-Wand, Kamerafahrten und Teamlogos ersetzt worden, ohne es im Vorschlag zu nennen. Vor jedem Umbau auflisten, was der Nutzer heute sieht und was davon wegfiele, und das ausdrücklich dazuschreiben.
- **„Ich mag die neue hybrite Führung nicht“ (Nutzer):** Alte Bühne und neuer Aufbau waren vermischt, der Fahrerwechsel mit Kamerafahrt ging dabei verloren. Gefällt ein Ablauf, ihn unverändert lassen und nur das Aussehen verbessern; eine Entscheidung je Seite, nicht zwei auf einer.
- **Teamfarbe der LED-Wand wurde rosa:** additiver Dunst mit Weißanteil und graue Lichtbänder. Schein und Dunst nur in reiner Teamfarbe addieren, die Farbe vergrößert neben dem alten Stand ansehen.
- **Das Spiel läuft nur quer („Es gibt kein Hochformat!“):** kein Hochformat entwerfen, prüfen oder zeigen.
- **Menüseiten mit 3D-Studio laufen, bevor eine Strecke geladen ist:** `TH` und `N` sind dann leer (`roadSpiegel` brach ab, die Legenden fehlten still). Logos nie auf weiße Auswahlflächen setzen, ein weiß oder schwarz gefiltertes Wappen wird dort zum Fleck.
- **Helle Haarlinie am Rand schräger Knöpfe:** Schräge am Knopf und Gegenschräge an der Schrift ergeben beim Zusammensetzen einen Saum. Schräge nur auf die Fläche (`::before`), Schrift ungedreht lassen.
- **Regler springt beim Ziehen zurück:** Während des Ziehens nie neu zeichnen, erst nach dem Loslassen.
- **Ergebnisart** (Rennen, Qualifying, Zeitfahren, Saisonende) am gesetzten Titel erkennen, nicht an `QL`; die Variable ist beim Anzeigen schon wieder umgestellt.
- **Überlaufprüfung `tools/menue/pruefen.js`** wertet nur Texte aus (abgeschnitten, unter 10,5 px, übereinander). Vorher ergaben schräge Flächen 337 Fehlalarme.
- **Höchstens zwei Spielinstanzen gleichzeitig,** eine dritte bricht ab. Im Test eine kleine Strecke (Wackersdorf) nehmen; Silverstone baut zu lange.
- **Saisonende nachstellen:** `CHP.races` braucht je Rennen `res` als Liste je Fahrer, sonst bricht die Tabelle ab.

- **Autoseite schwarz nach einer neuen Seite ohne Studio (30.12.):** `showScreen` zeichnet beim Verlassen die alte Seite noch einmal, `m3studio` schaltete dabei das neue Studio ab. Seiten außerhalb von `M3STUDIO` schalten nur ab, wenn auch die Zielseite (`MENU.scr`) kein Studio hat. Nach jeder neuen Menüseite Hin- und Rückweg ansehen.

### Menü wirkt billig, Auto steckt im Boden (Nutzer 31.12.)
- **„Keine Animationen, sieht richtig billig aus“, „Auch Design“ (Nutzer):** Standbilder in schrägen Feldern, halbleere dunkle Seiten und dieselbe graue Kachel für alles wirken billig, auch wenn nichts überläuft. Je Seite ein großes Motiv in Bewegung (Aufnahme aus dem Spiel oder LED-Wand) und genau ein geplanter Ablauf beim Öffnen; keine verstreuten Einblendungen auf jedem Teil. Regeln in `MENUE-ENTWURF.md`.
- **„Hässliches und unnötiger Screen“ (Karriere-Übersicht):** Eine Seite, auf der es nichts zu entscheiden gibt, entfällt; der Knopf führt direkt zum nächsten Schritt.
- **Auto steckt in Kurven im Boden:** Die Autos folgten nur der gerechneten Straßenhöhe in der Fahrzeugmitte. Belag, Randstein, Lack und Auslauf liegen höher. Jetzt steht jedes Auto über `bodenTafel()` und `radLage()` auf vier Radpunkten des gezeichneten Bodens. Neue Bodenflächen brauchen `userData.flat`, wenn sie durchsichtig sind. Prüfen mit `tools/pruefen/auto_boden.js` auf allen Strecken.

- **„AI slop“, dreimal hässliche Menüs (Nutzer 31.12.):** Jedes Mal Screenshot, dunkler Verlauf, weiße Schrift, Kachelleiste, nur neu sortiert. Vor jeder Gestaltung Anleitung und Vorbilder studieren, mindestens zwei grundverschiedene Richtungen bauen, selbst hart kritisieren, erst dann zeigen. Regeln in `MENUE-ENTWURF.md`, Entwurf 6. Keine Videos.
- **Höhentabelle neben der Fahrbahn hatte Löcher an den Nähten** zweier Streifen: ein leeres Feld aus den Nachbarfeldern füllen. An Belagskanten zählt die ganze Reifenbreite, nicht nur die Radmitte. Auffällige Messwerte erst je Rad einzeln nachsehen, viele waren Messfehler.
- **Kameraruhe messen:** Auto und Kamera wackeln absichtlich zufällig; `Math.random` vorher festsetzen, sonst vergleicht man Zufall.
- **`probe.py`:** `--size` mit Komma (`1098,696`, das Bild wird 200 px niedriger), Fahrzeugklasse im Rennen über `--ser`, nicht über `F1SER`.

### Studio-Menü eingebaut (01.01.2027)
- **Startseite zeigte nach der Karriere das Kart:** Karriere und freies Rennen teilten sich `S.driver`/`S.track`. Jeder Modus, der die Auswahl überschreibt, merkt sie vorher (`S.frei`) und stellt sie wieder her. Wege immer hin UND zurück ansehen.
- **Langer Knopftext verdeckt Nachbarn:** Seiten mit Teamnamen im Knopf immer mit dem längsten Namen ansehen, `pruefen.js` meldet das nicht. Erst die Messung Knopf gegen Logoleiste über alle 32 Teams in allen drei Klassen fand sieben F2-Teams und ein Kartteam; nur Aston Martin anzusehen reichte nicht. `m3kurz` kürzt die Namen jetzt.
- **Alte Regeln mit `!important`** (`.mnext`, `border-radius:0`) wirkten wieder auf neue Seiten: dieselbe Eigenschaft überschreiben und am Bild prüfen.
- **Hinweisfenster ohne Text:** fehlendes Semikolon nach einem Aufruf mit Vorlagentext, `node --check` meldet es nicht.
- **Vergleichsbilder der Autoseite** erst nach 9 s aufnehmen, vorher läuft die Kamerafahrt.
- **Prüfskript bricht mit „browser has been closed“ ab:** meist die eigene Zeitgrenze, kein Spielfehler. `weg.js` und `mehrfinger.js` brauchen je rund 100 s.

### Menülogik (3.33, 01.01.2027)
- **„Die Logik macht kein Sinn“, „komplett random“ (Nutzer):** Die Klickwege funktionierten, der Ablauf war trotzdem falsch. `weg.js` prüft nur, ob ein Knopf etwas tut. Vor dem Hochladen den Weg als Spieler gehen: Wird etwas zweimal gefragt? Führt Zurück genau einen Schritt zurück, auch nach einem Karrierebesuch? Ist ohne Scrollen zu sehen, was es gibt?
- **Was dem Nutzer gefällt, überall gleich verwenden:** Die LED-Wand der Teamauswahl war gut, die anderen Seiten hatten eine eigene Fotodarstellung ohne Leuchtpunkte. Eine Wandgrafik, ein Glitch, ein Seitenwechsel für alles.
- **„Überall“ heißt wirklich überall (LED-Wand):** auch Einstellungen, F1 Hub, Laden, Pause und Ergebnis. Alle Seiten auflisten und einzeln am Bild abhaken.
- **Standbild der Wand** erst aufnehmen, wenn sie die gewählte Strecke zeigt (`wandDa`), sonst steht in Pause und Ergebnis die vorige.
- **Seitenwechsel:** erst die alte Seite hinaus, dann die neue herein, sonst liegen beide Texte übereinander.
- **`pl.v` ist vor der Aufstellung leer** und brach `updateAudio` und damit den Rest von `tick` ab.
- **`git log -S` auf `index.html` nicht benutzen,** es läuft minutenlang.
- **Hänger beim Klassenwechsel:** Es wurde das ganze Fahrerfeld im Menü gebaut. Teures erst bauen, wenn es gebraucht wird (`feldBauen` beim Aufstellen). Code, der das Feld liest, muss vorher `feldBauen()` rufen.
- **Streckenbilder als Kontaktblatt ansehen,** nicht einzeln: nur nebeneinander fallen die schlechten auf.
- **Vorladen nicht aus dem DOM ableiten** und die Zahl der geladenen Bilder nachmessen (war 0, jetzt 24).
- **Animationen in der Cloud mit festem Zeitschritt aufnehmen,** ein Bildschirmfoto zeigt nur den Endzustand.
- **Neue CSS-Klassennamen auf Doppelbelegung prüfen** (`.u7` gab es schon). Fehlen Knöpfe in einer Leiste, zuerst ihre Breite messen.
- **`pruefen.js` immer mit Ausgabeordner außerhalb des Repos aufrufen.**

### Bedienung mit mehreren Fingern (30.12.)
- **Knopf im Rennen reagiert nicht, während man lenkt:** `click` gibt es nur für den ersten Finger. Knöpfe, die man beim Fahren braucht, auf `pointerdown` legen und den nachfolgenden `click` desselben Fingers übergehen. Prüfen mit `tools/menue/mehrfinger.js`.
- **Knopf ohne eigene Seite dahinter** („Helm ansehen“ öffnete die alte Oberfläche ohne Rückweg): nach jedem Menüumbau jede Schaltfläche einmal anklicken.

### Menü nach dem Handytest (3.35, 01.01.2027)
- **Erst einstellen, dann laden (Nutzer):** Die Strecke wird erst mit „Rennen starten“ gebaut, nicht schon beim Wechsel auf die Rennseite.
- **Hänger beim Klassenwechsel:** Auswahl sofort anzeigen, Auto danach bauen (`MENU.serBau`), alle Klassen im Hintergrund vorbereiten (`showroomPreload`). Gemessen in der Cloud: längstes Bild 1.920 auf höchstens 523 ms, am Handy zu bestätigen.
- **Ladebild blieb über dem Rennen stehen:** Nach jeder Änderung am Startablauf Kart, Formel 1, Legende und Karriere bis ins Rennen fahren, dazu ein zweites Rennen auf anderer Strecke.
- **Senkrechte Kante im Dunst des Studios:** Nicht das Ende der Schwade, sondern die zweite Wand bei x 8,5 schnitt sie ab. Zuerst die Lage aller Flächen ausgeben, dann ändern.
- **Streckenbilder ohne fremde Autos,** auch kleine in der Ferne; vergrößert ansehen.
- **„Die Bäume hängen in der Luft“ (Monaco, Nutzer 01.01.2027):** Zwei Pinien standen an der Kante der oberen Terrasse; von der Hafengeraden darunter endete der Stamm frei. Boden 0,7 m rund um jeden Stamm messen (`window.__pinOrt`, höchstens 0,2 m Abweichung) und von der tieferen Straße aus ansehen. Solche Fehler in der Strecke beheben, nicht nur ein anderes Bild nehmen.
- **Streckenbild zeigt die markanteste Stelle,** nicht irgendeine Gerade: Wahrzeichen zuerst, siehe `tools/menue/streckenbilder.md`.

### Ladebild und Erklärbildschirme (3.37, 01.01.2027)
- **Erklärbild muss die erklärte Sache selbst zeigen (Nutzer 01.01.2027):** Ein fahrendes Auto reicht nicht. ERS = gedrückte Taste, Upgrades = die echte Seite, Windschatten = sichtbare Luftströmung. In Anzeigegröße prüfen; bei Text im Bild auch eine englische Fassung.
- **Auto fehlt in der Aufnahme nach dem Umsetzen:** `requestAnimationFrame` anhalten, `tick` von Hand rufen und `__camFix` setzen.
- **Bewegung im Ladebild steht still:** Der Streckenbau blockiert den Hauptthread. Was sich beim Laden bewegen soll, in einen Worker mit `OffscreenCanvas` legen und die Bilder zählen.
- **Auto hinter Tafeln lugt in Stücken durch die Lücken (Karriereseiten):** Füllen Tafeln die Seite, das Auto ausblenden (`showroomPick`) und nur die Wand zeigen; `pruefen` meldet das nicht.
- **Menüseite zeigt ein eingefrorenes Bild, teils mitten im Glitch (Karriere beginnen):** `showScreen` schaltete dort `SHOW.on` ab. Jede Menüseite muss das Studio anlassen; prüfen, ob `SHOW.t` weiterläuft.
- **Deutsch heißt es „Formel 1/2“,** nur der Eigenname bleibt „FIA Formula 2“; den Schlüssel in `sprache.js` mit ändern.
- **Spielszenen für Menübilder aufnehmen:** Autos über `x` und `z` setzen, nicht nur über `d`; Namensschilder (Sprites über dem Auto) ausblenden; helle Autos nehmen, schwarze verschwinden auf dem Asphalt.
- **Menüprüfung:** `tools/menue/weg.js` und `pruefen.js` passen nicht mehr zum Menü seit 3.34; `entwurf8/weg.js`, `weg3.js` und `seiten.js` nehmen.

## Aus dem Vault und den Chat-Notizen übernommen (23.12.2026)
- Tribünen von der Seite: nach zwei erfolglosen Versuchen die Bauweise wechseln, nicht weiter an der alten drehen.
- Autolack 2026 kommt aus der gebackenen Textur, nicht aus dem Lack-Shader: Farbänderungen dort oder über `NASE_KANTE`.
- Bäume brauchen Abstand zu Werbetafeln (`TAFELN`), sonst wachsen sie hindurch.
- Ausrichtung und Grundform zuerst klären, dann Details. Luftbilder täuschen (Sitze sahen wie Dachbahnen aus): immer eine zweite Ansicht suchen.
- Schattenlängen verraten Höhen; Kamerastandort und Steigung lassen sich aus Fotos ausrechnen (`kamera.py`). Höhenprofile im Spiel nicht blind glauben.
- Bilder vor dem Ansehen auf ihre Uhrzeit prüfen, sonst beurteilt man alte Aufnahmen.
- Zwei Netze dürfen sich keine Geometrie teilen, die ans Gelände angehoben wird (fliegende Tafeln).
- Bauwerke an Hängen auf den tiefsten Punkt ihrer Grundfläche setzen (Suzuka schwebte).
- Durchsichtige Flecken auf dem Boden müssen vor den Autos gezeichnet werden, sonst schwarze Balken.
- Durchsichtige, beidseitige Materialien brauchen `forceSinglePass`, sonst zeichnet three.js sie doppelt.
- Muster, die fest am Bildschirm stehen, kommen aus einem Raster in Bildschirmkoordinaten, nicht aus einer Textur.
- Vor dem Bauen prüfen, ob es die Funktion schon gibt (ein zweiter Regenmodus war umsonst).
- **Randsteine und Lackbänder ebenfalls am abgerollten Luftbild messen (Barcelona 24.12.):** Außen lag statt Randsteinen meist ein rotes Band. Muster `BCN_RAND.S` (Randsteine je Seite) und `.F` (Bänder), Streifen in vergrößerten 250-m-Stücken ablesen, Lage zur Fahrbahnkante statt zur Mittellinie.
- **Grasstreifen `wM` an der Start-Ziel-Geraden liegt 5,5 cm hoch** und verdeckt alles darunter; Bereiche mit Lack dort ausnehmen (`inL`).
- **Bauten seit 2024 prüfen:** neue Brücken und Boxen stehen oft nur auf Hospitality-Seiten im Bild (Barcelona Rooftop).
- **`wzCBau`: v soll in Fahrtrichtung zeigen** (`+ RZ*v, - RX*v`, Werkstoffe `DoubleSide`), sonst steht das Bauwerk seitenverkehrt und Schrift gespiegelt.
- **Bäume je 50 m zählen** und gegen das abgerollte Luftbild halten; Farbklassifikation verwechselt Wiese mit Wald, Handliste ist sicherer.
- **Lack: Netzweite `FN` 1,2 m und 8 bis 9 cm Höhe,** sonst sticht Gras durch; Ecken von Malflächen vor der Wand enden lassen.
- **Lage der Wahrzeichen zuerst prüfen (Barcelona 24.12.):** Der Kontrollturm stand 320 m falsch, trotz zwölf Kritikerrunden; der Kritiker sieht nur Form, nicht Lage. Boxenseite am Luftbild abrollen und Streckenmeter ablesen. Fotos aus der Mediathek des Betreibers nehmen, Baustellenfotos nicht nachbauen.
- **Lange Gebäude an der Strecke:** Baustein `hunBau` (folgt dem Gefälle), Kommandostände `boxenStaende`. Danach Kartenhäuser an derselben Stelle in `WEG` eintragen (`umfeld.json`), sonst stecken sie im Neubau.
- **Gäste hinter einer Brüstung** auf Hüfthöhe anheben, sonst sind sie aus Fahrersicht unsichtbar. Metall: `bauStruktur(…, 3)`, Art 0 sieht nach Beton aus.
- **Mehrere Lackfelder nebeneinander (24.12.):** als ein Eintrag in `MALFL` mit fünftem Feld (`ex`: Vielecke, Linien, Schriften in fester Reihenfolge) malen, nicht als einzelne Flächen: ein Zeichenaufruf, keine Reihenfolgefehler. Kanten entlang der Fahrbahn alle 6 m mit einem Punkt versehen, sonst schneidet die gerade Sehne in Kurven ab. Beim Ablesen auf den Abrollbildern die Skala quer (9,1 px/m) und längs (12,2 px/m) getrennt messen.
- **Beton oder heller Belag wirkt braun oder rosa (Ungarn 24.12.):** Farbe über 10 % Buntheit wählen (sonst `asphGrau`) und am Bild messen; für neutrales Grau auf `TEX.runoff` rund (2,65 / 3 / 4).
- **Gepunktete helle Linie an einer Unterkante:** zwei Bauteile stoßen genau an derselben Kante oder Höhe aneinander; eines 3 bis 4 cm überlappen lassen.
- **Zwei Buckel mit Mulde zwischen Tribünen:** Lücke im Abstand der freien Böschungen; Grenze in `standSchief` erhöhen (Ungarn 26 m), dann liegt eine Wiese in der Neigung der Ränge.
- **Harte Querkante an Asphaltfeldern:** Breite über 14 m auslaufen lassen (`feld`).
- **Konflikte in sehr langen Zeilen:** `git checkout --conflict=diff3 index.html`, dann `tools/pruefen/konflikte_wort.py` (führt wortweise zusammen).
- **Kritikerberichte:** Der Prüfer verwechselt gelegentlich Bildnamen; jede Stelle vor dem Umbau selbst im genannten Bild nachsehen.
- **Farbige Rechtecke im Publikum (24.12.):** Jeder Platz schnitt 1/24 des Fotostreifens aus, dadurch schwebten Fahnenstücke und Arme. Jetzt `personen()` mit der Liste `LEUTE` (nur saubere Einzelfiguren) und wechselnden Hemdfarben im Shader; alle Strecken außer Spielberg.
- **Umriss wie ein Glasring:** Glasscheiben über die ganze Form einer offenen Schale gelegt. Offene Kabinen ohne Scheiben bauen.
- **Bauteil im Schatten aufhellen (`multiplyScalar`)** macht helle Teile grellweiß; helle Farben davon ausnehmen.
- **Stufen an Lackbändern:** Außenkanten benachbarter Bänder als eine geglättete Linie führen, nicht je Band.
- **Planungsbilder sind keine Fotos (Barcelona 24.12.):** Der Kritiker bemängelte Bauteile, die nur im Entwurf stehen. In die Mappe nur Fotos des fertigen Baus legen.
- **Punktraster in Bäumen:** 3D-Baum und Tafel haben nie denselben Umriss. Tafel 6 m früher voll einblenden, 3D-Baum in 3 m ausblenden; keine langen Überblendungen.
- **Stäbe über der Tribüne:** Stahlgerüst rechnete mit `hgt * .62`, die Reihen sind aber auf 92 cm Stufe begrenzt. Bauteile unter Reihen immer aus `R` ableiten.
- **Kies wie Bretter:** Rillen mit fester Phase sind Streifen; Phase stark wandern lassen, stellenweise ausblenden, Körnung nur nah (`kiesHarke`).
- **Fahrerhöhe-Fotos zuerst suchen (Zandvoort 24.12.):** Streckenrundgänge (auto-motor-und-sport) zeigen jede Kurve vom Asphalt aus; danach fielen Fehler auf, die Luftbilder nie zeigten.
- **`elevStetig` enthält keine Querneigung:** Flächen in überhöhten Kurven brauchen `+ bankY(j, seitlich)`, sonst liegen sie bis 2,5 m unter der Bahn.
- **Eckige Asphaltflicken neben einer Fläche:** kommen von `fillGroundHoles` (`holeFill`), weil ein anderer Schritt (`faltenWeg`) ein Loch gerissen hat. Das Loch beheben, nicht den Flicken.
- **Düne oder Hang neben der Strecke fehlt:** 15-m-Raster und Blende glätten sie weg. Amtliche Höhen im 8-m-Raster einsetzen und `feinBoden` dazu (Muster `ZAN_DUENE`).
- **`RAND.A` mit `mitte: true` zählt ab der Streckenmitte,** nicht ab der Fahrbahnkante.
- **`sst01()` begrenzt nicht:** immer `clamp(…, 0, 1)` davor, sonst entsteht ein Berg.
- **Nadelbäume wie Kegel:** Eintrag der Strecke in `WZ_BILD` (`wald_alpen`) schaltet auf die Fototafeln um.
- **Punktraster bei Büschen:** `schrumpfFade` statt `distFade`; der Busch wird kleiner statt gepunktet.
- **Fels wie Mauerwerk:** Normalenkarte weg, `uv.x` als Tiefe unter der Oberkante, Gras und Erde von oben einblenden, Enden über 25 bis 50 m auslaufen lassen.
- **Kies, der nirgends eingetragen ist:** Wo beide Absperrungen fehlen (`NOWALL` 3), setzte die Automatik immer Kies. Spa ist ausgenommen, andere Strecken am Luftbild prüfen.
- **Lackfläche mit Zacken:** Netz liegt stellenweise unter dem Asphalt. Von oben ansehen, Höhe mindestens `surfH` + 5,5 cm.
- **Dunkle Rückseiten:** `MeshLambertMaterial` ohne Umgebungslicht; `lam` mit `envMapIntensity` 0,6 nehmen, nicht die Farbe aufhellen.
- **Gehölzinseln:** erst sammeln, dann nur Gruppen ab drei Pflanzen setzen; einzelne Reste wirken wie Kugeln.
- **Rampen und Schrägen:** den Belag daneben nehmen und in Metern auslegen; gestreckter Beton wirkt verwaschen.
- **Luftbild Spa:** Ursprung 50.434665 / 5.968656, im Bus-Stop liegt das Spiel rund 6 m neben dem Bild.
- **Splitter quer über die Fahrbahn (24.12.):** `hStrip` liest am letzten Stück den Wert des Punktes danach. Wer Tabellen nur innerhalb eines Bereichs füllt, muss den Punkt dahinter mitfüllen, sonst springt der Rand auf 0. Prüfung für jede Strecke: `JS=splitter.js bash tools/pruefen/lauf.sh <strecke> <port>`.
- **Reifenspuren immer mit `spurAuslauf` beenden,** eine Maske allein schneidet sie gerade ab.
- **Steilkurven:** Querneigung aus dem Höhenmodell messen (`bankProfil`); zu kurze Übergänge wirken wie eine Kuppe auf der Fahrbahn.
- **Wandtabellen mit steilen Sprüngen** werden durch die Glättung verengt: dort `freierZug` nehmen.
- **Lokale Bauvariablen (`KART_X`, `excl`)** gibt es in globalen Funktionen nicht; der Fehler verschwindet im `try`. Nach jeder neuen Funktion einen Zähler abfragen. Sperrflächen stehen in `trackGroup.userData.sperr`.
- **Hohes Gras** braucht eine eigene Halmtextur (`strandhafer.py`), Rasentextur ergibt weiße Schirmchen. Farbe eher dunkel und grün ansetzen, in der Sonne wirkt sie sonst orange.
- **Prüfskript beendet, Chromium läuft weiter:** nach dem Beenden nach eigenen verwaisten Prozessen sehen (Port im Profilnamen).

### Dreiecke und Kanten im Boden (Interlagos Senna-S, 24.12.)
- **Zackige Dreiecke, Riss oder Buckel auf der Innenseite einer Kurve am Hang:** Jede Fläche nimmt die Höhe des nächsten Streckenpunkts; in der Mitte zwischen Ein- und Ausfahrt springt der Boden (hier 4 m). Lösung: ein Eintrag in `MULDE` (Mitte, Radius, Meter von/bis, Seite), dazu `muldeNetze()`. Nicht Flächen einzeln anheben. Suchen: Höhensprung zum nächsten Streckenpunkt innerhalb von WL/WR.
- **Bodenschrift** aus den Dreiecken der Lackfläche bauen, gerade in Weltlage, nie um die Kurve biegen und nie den Höchstwert der Nachbarzellen nehmen (gab 1-m-Stufen).
- **Lackflächen** nicht aus wenigen Handpunkten: Kanten dicht (2 bis 4 m) und mit weichem An- und Auslauf vorgeben, Abstand zur Bande lassen.
- **Prüfbilder vor der Aufnahme löschen,** sonst beurteilt man alte Bilder.
- **Wellige Lackkanten, Treppen und Dreiecke im Gefälle, alle Strecken (24.12.):** `surfH` nahm die Höhe eines einzelnen Streckenpunkts; der Boden sprang alle 2 m (Interlagos bis 14 cm). Jetzt `elevBei()` zwischen den Querlinien, gemeinsam für alle Strecken außer Spielberg (abgenommen) und Monaco (`mcNear`). Lehre: bei Wellen zuerst die Höhe jeder Schicht Meter für Meter messen (Strahl von oben), nicht an der Farbe oder am Umriss drehen.
- **Umrisse aus Farberkennung glättet `kanteGlatt()`** beim Laden (alle `…_FLAECHE`-Tabellen); nicht von Hand nachziehen.

- **Baum ragt über die Bande (Ungarn 24.12.):** Nicht der Stamm steht falsch, die Krone hat bis 11 m Radius. Begrenzt jetzt gemeinsam `KRONE` (alle Strecken außer Spielberg); Sträucher aus anderen Quellen einzeln prüfen.
- **Vor dem Entfernen dunkler Streifen im Auslauf das Luftbild ansehen:** In Ungarn war der Streifen echt, falsch war die Lücke im Randstein davor.

### Singapur, Nachtstrecke (24.12.)
- **Nachtstrecke, Licht:** Selbst leuchten in `wzABau` nur Fenster-, Fassaden-, `licht`- und `glas`-Lagen über `lit`. Matte Flächen (Beton, Putz, Bewuchs), die angestrahlt werden, brauchen `B.flut(stärke, Auslaufhöhe)` und danach `B.flut(0)`; `lit` auf Beton tut still nichts.
- **Schwarzer Nachthimmel statt Blaustich:** `TH.abend = [1, .9]` und `clouds[0] = 0`.
- **Banden nachts zu dunkel:** schwaches `emissiveMap` (.16) mit derselben Textur, sie stehen in echt im Flutlicht. Nicht die Farbe aufhellen.
- **Traversen über der Strecke statt Einzelmasten:** `raeum` dort nicht rufen, sonst verschwinden Bäume auf 20 m.
- **Baumkronen schwarz trotz Licht:** Bei Laubkarten mit `DoubleSide` dreht three.js die Normale nach der Blickseite. In `normal_fragment_begin` `faceDirection` auf 1.0 setzen (Muster `regenbaeume`).
- **Tropische Regenbäume:** Standorte am abgerollten Luftbild je Seite ablesen (`SGP_BAUM`), Kronenradius aus dem Abstand zur Bande; flacher Schirm auf kurzem Stamm, keine Kugeln.
- **Lack- und Farbstreifen:** `uFixed` und `uGenau` in `hStrip` nie zusammen setzen.
- **Grauer Zackenring schwebt über einem Haus:** Gesimshöhe falsch gerechnet (Geschosshöhe versehentlich mal 5). Schwebende Ringe zuerst bei `B.gesims` und `B.band` suchen, Höhe gegen `y1` halten. Der Fehler steckte seit der Vorarbeit in allen Ziegelhäusern der Kartendaten.
- **Schachbrettfassade:** nie `glas` und Fensterfotos im selben `f` mischen; die Glasfelder wirken nachts wie helle Wandstücke.
- **`__wzWeg` nach `B.fertig()`** zählt entfernte Bäume und Büsche. Eine Zahl um 330 in Singapur ist kein Fehler.
- **`klippd.js` baut die Strecke nicht selbst neu,** Ergebnis steht erst nach mehreren Minuten im Protokoll; bei leerem Protokoll warten.
- **Tafeln vor Kästen:** Abstand mindestens 5 cm, 2 cm meldet `klippf` als Flimmern.
- **Fotoquelle:** Die Tribünen- und Hospitality-Seiten des Veranstalters zeigen fast jede Kurve bei Nacht; Lageplan des Veranstalters für Tribünen nehmen, denn das Luftbild (Mai) zeigt keine Rennaufbauten.

### Suzuka, Fotoabgleich (24.12.)
- **`TAB` der Suzuka-Tribünen zählt in Streckenpunkten (2 m), nicht in Metern:** B2 steht bei m 636 bis 718. Vor „fehlt“ erst am richtigen Meter nachsehen.
- **Tafelschrift auf langen Bändern wird gezogen:** Seitenverhältnis der Zeichenfläche gegen Länge × Höhe der Tafel rechnen und die Schrift quer stauchen (Muster `tafel` in Suzuka).
- **Graue Kästen am Zaun** sind oft Kartenhäuschen: als Streckenposten nach Foto bauen (`__suzPosten`).

### Löcher zwischen zwei Hängen (Suzuka, 24.12., alle Strecken)
- **Dunkles Dreieck im Hang hinter der Bande:** Die Wiesenstreifen zweier Streckenteile treffen sich nicht, man sieht durch den Spalt auf das 8 m tiefer liegende Raster. Schließt jetzt `hangSpalten()` gemeinsam (außer Spielberg, ebene Strecken und Nordschleife); Liste in `window.__hangSpalt`. Muss nach `tileGround` laufen. `ecken.js` und Rundblicke hatten es nicht gemeldet: Prüfblicke auch in Kurven mit Gegenhang ansehen.
- **Eckiger Absatz in der Wiese hinter einem Randstein (Spa m 2838):** Die graue Rampe endete mit fester Breite. Läuft jetzt über 8 m spitz aus (gemeinsamer Baustein für Spa, Barcelona, Interlagos, Silverstone).

### Monaco-Haarnadel (24.12.)
- **Straßenhöhe stimmt, Gelände daneben trotzdem falsch:** `mcCone` zog den Hang auf die tiefere Nachbarstraße, bis 15 m zu tief. Querprofil des Höhenmodells gegen `surfH` legen; Lösung `MC_HAAR`/`mcHaar` (6-m-Raster mit weichem Rand).
- **Rampe zwischen zwei Straßen auf verschiedener Höhe:** eine durchgehende Belagsfläche wird dort zur steilen Rutsche. Beide Höhen eben lassen, dazwischen Stufe hinter einer Mauer. Prüfblicke auch hinter dem Scheitel (Ausgang) aufnehmen, nicht nur davor.
- **Pfähle ohne Krone:** `WB.raeume` entfernte nur Kronen, weil Stämme `CylinderGeometry` sind. Behoben für alle Strecken mit `raeume` (Monaco, Baku, Abu Dhabi). Prüfen: Stämme ohne Krone am selben Ort zählen.
- **`buschNetz()` erst nach dem letzten `busch(...)` rufen,** sonst werden spätere Einträge still nicht gezeichnet.
- **Knick in einer Innenbande:** Sprung in `WL`/`WR` am Rand eines Sonderbereichs suchen, der Bereich braucht eine einheitliche Wand.
- **Tafel rechts der Strecke:** U läuft gegen die Fahrtrichtung (`1 - k / n`), sonst Spiegelschrift.
- **Bäume dicht vor einer Stützmauer:** erst mit einem waagerechten Strahl den Abstand Fahrbahn bis Mauer messen, Krone seitlich mit einer Grenze (`lim`) davor enden lassen; zwei Stämme steckten sonst in der Mauer.
- **Baum an einer Geländekante:** auch von der tieferen Straße aus ansehen; der Stamm kam unten aus der Stützmauer. Ein Baum, der dort zu schweben scheint, gehört oft zur oberen Straße (mit einem Strahl durch den Bildpunkt prüfen).
- **Gäste auf Booten:** `gaesteNetz` mit Deckflächen je Bootstyp (`DK` neben `LI` im Monaco-Hafen), Baustein auch für Miami, Abu Dhabi, Jeddah.
- **Gebäude über einem Tunnel (24.12.):** `klippf` meldet nicht, wenn Hausteile durch Tunneldecke oder Wand kommen. Alle 40 m durch den Tunnel sehen; Sockelwände in 0,5-m-Stücken gegen `trackFree` prüfen, nie nur in der Wandmitte.

### Suzuka, Mappe erneuert (24.12.)
- **Unterer Rang fehlt unter einem Oberrang:** Die Karte lässt verdeckte Stücke weg. Umriss des Eintrags in Streckenmetern ausgeben und das Stück in `TAB` ergänzen (Muster Eintrag 20).
- **Kiesflecken auf dem Randsteinanfang:** Saum `ks` richtet sich nach `K[i]`, der Randstein beginnt aber etwas früher. `nahK` hält jetzt Abstand (alle Strecken außer Spielberg).
- **Ferner Wald wie eine dunkle Mauer:** `fernBaeume` hatte überall die gleiche Kronenhöhe; jetzt wechselnd (außer Spielberg), Farbe je Strecke am Bild prüfen.

### Baku (24.12.)
- **Streckenlinie aus Positionsdaten:** OpenF1 liefert die gefahrene Linie samt Höhe. Die Ideallinie liegt am Scheitel innen, die Fahrbahnmitte also weiter außen; Hausumrisse aus OpenStreetMap sind die harte Grenze.
- **Meter je Grad:** Ost-West und Nord-Süd müssen im selben Kugelmaß stehen, sonst verzieht sich die Linie.
- **Linienfehler zeigt nur die Draufsicht je Kurve:** Linie, Fahrbahnrand und Wände über das Luftbild zeichnen (links Bild, rechts Bild mit Linien). In Baku lagen zwei Äste an Kurve 7/19 nur 4,6 m auseinander, die Wände sprangen; aus Fahrersicht sah es wie ein Bandenfehler aus.
- **Nach dem Verschieben der Linie** Wandtabellen um denselben Betrag gegenrechnen, sonst wandern die Mauern mit.
- **Zwei Äste Rücken an Rücken:** Beide Wände brauchen dieselbe Regel (halber Abstand) im selben Bereich. Rechnet eine Seite anders, kreuzen sich die Wände und die graue Rückseite der fremden Bande steht vor der eigenen.
- **Warme Sonnenfarbe färbt alles braun oder orange:** zuerst `sunCol`, `hi`, `tint`, `warm` der Strecke neutral stellen, erst danach Fassaden und Asphalt abstimmen.
- **`TREE_STYLE.<strecke>` kann später überschrieben werden:** mit `grep` nach einer zweiten Zuweisung weiter unten suchen (in Baku galt dadurch still der Wert von Silverstone).
- **Fassadenfotos (`w:…`, `h:ital`) sind bereits farbig:** nicht mit der Wandfarbe des Hauses multiplizieren (wird orange), sondern mit fast neutralem Grau.
- **`n:mauer` ist ockergelb:** für Kalkstein bei neutraler Sonne rund (.93/.86/.80); bläuliche Werte kippen ins Violette.
- **Bäume einzeln aus dem Luftbild:** Grünfilter plus Schatten- und Rauheitsfilter gegen Rasen, Mindestabstand 6 m.
- **Wayback-Stände nach Lagegenauigkeit wählen,** nicht nur nach Datum; Dächer hoher Häuser sind zusätzlich versetzt.
- **Türme auf Fotos** über Namen und Höhe in OpenStreetMap bestimmen, dann erst bauen.
- **`pitSide` gibt es nur in `buildTrack`;** globale Funktionen brauchen den Wert als eigene Konstante.
- **Streckenposten alle 270 m** können auf dem Auslauf des Nachbarasts landen: ansehen und ausnehmen.
- **`frei(R)` kann fehlschlagen, obwohl der Platz frei ist:** Zähler für ausgelassene Bauten führen (`window.__bakWegBau`), dann `trackFree` allein prüfen.
- **Bauwerk, das der Streckenmauer folgt (Altstadtmauer):** nicht über `trackFree` an der Bande entlang erzeugen; schon 10 cm andere Fahrbahnbreite ließen Mauerstücke erscheinen und verschwinden, das Doppeltor stand 40 m falsch. Verlauf und Türme stehen oft als eigener Umriss in OpenStreetMap (`building=yes` mit runden Ausbuchtungen): als feste Tabelle übernehmen (`BAK_MAUER`, `BAK_TURM`, `BAK_TOR`).
- **Kartenumriss, der kein Haus ist:** unterirdisches Bad (`location=underground`, Name „Bath“) und die Festungsmauer selbst wurden als Häuser gebaut (`BAK_LEER`).
- **Haus ragt um Dezimeter in den Wandstreifen und fehlt deshalb:** bis 5 m vom Rand wegschieben statt weglassen (`window.__bakVers`), sonst klafft in der Häuserzeile eine Lücke von 120 m.
- **Engstellen der Fahrbahnbreite** (`HW`) weich auslaufen lassen (Minimum, dann zweimal mitteln), sonst knickt die weiße Randlinie.
- **Klimageräte auf Winkelbauten** schwebten neben dem Haus: `flach` setzt sie jetzt nur, wenn alle Ecken im Dachumriss liegen (alle Strecken).
- **Boxenfront versetzt (Pfeiler doppelt, Schild halb verdeckt, weiße Leiste in der Bande):** Front und Baukörper hatten verschiedene Bezugslinien, sobald die Boxenmauer schräg zur Strecke läuft. Front auf die Kante von `trackPrism` legen (Muster `fL`, bisher nur Baku); andere Strecken mit Standardboxen darauf ansehen.
- **`klippf` „flimmern“ an den Boxen nicht als harmlos abtun:** aus der Boxengasse nah ansehen, hier steckte ein echter Fehler dahinter.
- **Gebäude nach einem einzigen Foto:** zuerst Kamerastandort bestimmen, dann Höhen über den Kartenumriss ausrechnen; so passte die Philharmonie beim ersten Bau.

### Melbourne, Fotoabgleich (24.12.)
- **Fangzaun oben zur Strecke geneigt:** nur wo das Foto es zeigt; Strecke in `KNICK_ZAUN` eintragen (Shanghai, Melbourne, Suzuka), gilt dann für Geflecht, Pfosten und `freierZug`.
- **Grünliche Stämme trotz neutraler Instanzfarbe:** Die Farbe steckt in der Baumtafel-Textur (`wz_wald_mel.jpg`), dort umrechnen.
- **Malerei auf der Wiese:** Grasbüschel (`tuft`) dort abschalten, sonst verdecken sie dunkle Flecken; Farben matter als auf dem Foto ansetzen.
- **Kamerastandorte der Kritiker-Mappen** liegen in `tools/pruefen/mappen/<strecke>.js`; nach jedem Umbau damit neu aufnehmen.

### Suzuka, Kritikerfunde (24.12.)
- **Gras sticht durch Tribünenstufen oder über einen Weg davor:** Wiesendreiecke am Rand der Ränge erst fein teilen, dann absenken. Die Grenze der Absenkung muss unter einem Bauteil liegen (erste Stufe) oder die Wiese davor als eigener Streifen (`hangNetz`) in einer Linie an die Kante führen; sonst zackt die Graskante.
- **Höhensprung zwischen den Ästen einer Schikane:** `MULDE` glättet nur `surfH`. Fertige Streifennetze brauchen zusätzlich `muldeNetze()` und `userData.lack` oder `wieseHoch` am Werkstoff.
- **Feine Linien in Lackflächen sind Risse:** Eckpunkte, die sich mehrere Dreiecke teilen, bei einer Bearbeitung nur einmal verschieben (Menge `fertig`).
- **Zuschnitt an `WL`/`WR` während des Flächenbaus** nutzt vorläufige Wandabstände und reißt Kerben; in Mulden nicht zuschneiden.
- **Weißer Beton im Schatten wird blaugrau:** warme, helle Farbe (2,5 / 2,4 / 2,2 auf `TEX.concrete`) und `envMapIntensity` 1,7.
- **Haus im Hang ohne passende Form:** am Luftbild die Dachform ablesen; Lagerhallen als `halle` mit Satteldach bauen statt mit Bürofassade.
- **Objekt mit `JSON.stringify(m.userData)` ausgeben** bricht ab (Ringbezug), `Object.keys` nehmen.
- **Brücke über der eigenen Strecke (24.12.):** von unten ansehen, auch schräg. Unterseite braucht `envMapIntensity` 2,6, sonst ist sie schwarz; Platte tiefer als die Grasschürzen des oberen Asts und bis hinter das Widerlager bauen; Fangzaun des unteren Asts darunter weglassen (`suzBr`).

### Melbourne, Kritikerfunde (24.12.)
- **Dächer über mehrere Tribünenstücke** mit gemeinsamen Stoßpunkten durchgehend bauen, Giebel nur an den Enden, sonst zackt der First.
- **Randsteinenden:** Breite je Streckenpunkt über fünf Punkte einlaufen lassen; der Kunstrasen dahinter ist ein eigener Streifen mit eigenem Auslauf.
- **Rippen und Tafeln auf Flächen:** Abstand mindestens 5 cm; das allein senkte `klippf` von 54 auf 8.

### Boxengasse (24.12.)
- **Boxengasse auch von innen ansehen (`S`-Blicke bei m −230 bis −20, seitlich 13 m):** Belag endete 10 bis 40 cm vor Mauer und Boxenfront (grüner Saum); reicht jetzt auf allen Strecken außer Spielberg bis darunter. Leuchtende Banden der Nachtstrecken zeigten hinten Spiegelschrift, behoben in `rueckGrau`.

### Baku und Interlagos, Kritikerfunde (24.12.)
- **Lange gerade Blattstreifen an Bäumen:** Zweigkarten von der Kante gesehen. `treeMat` blendet sie jetzt nach dem Blickwinkel aus (`smoothstep(.26, .56, …)`; .10 bis .32 reichte nicht). Alle Strecken außer Spielberg.
- **Punktraster beim Wechsel Baum/Tafel:** `distFade` blendet jetzt über `alphaToCoverage` weich aus (alle außer Spielberg).
- **Horizont wie eine Zinnenmauer:** Baumreihen auf Kämmen endeten in voller Höhe. `fernBaeume` läuft jetzt an den Enden aus.
- **Zweig in der Leitplanke:** Büsche nach ihrer Größe auf Abstand halten, nicht mit festem Wert.
- **Plateau mit Faltkante im Innenfeld (Interlagos):** Wo keine Bande steht, galt die Ersatzbreite von `WR` (38 m) als ebene Fläche; sie lag 9 m über dem Höhenmodell. Muster `braInnen()`: Innenfeld folgt dem Höhenmodell.
- **Häuser in falscher Farbe oder Form:** erst die Quelle suchen. Es gibt vier: `OSM_…`, `wzCNah`, `HOFB`/`umfeld.json` (Farben und Dach je Strecke in der Stiltabelle `ST`) und eigene Bauten. In Interlagos kamen die orangen Klötze aus `ST`, nicht aus `OSM_BRA`.
- **Raycast trifft instanzierte Häuser nicht,** wenn der Shader die Höhe setzt.
- **Helle Punktlinie an gewölbten, beidseitigen Dächern:** Die besonnte Oberseite blitzt an der Silhouette durch. Überlappung oder bündige Kanten helfen nicht; von unten gesehen die Oberseite im Shader verwerfen (Muster `zeltU`).
- **`clone()` eines Werkstoffs mit `garagenTiefe`** verliert die Raumtiefe; danach wirkt das Boxeninnere wie ein flaches Foto.
- **Zu grelle Häuser:** Wandfarben der `ST`-Tabelle erscheinen in der Sonne deutlich heller; helle Töne um rund ein Fünftel dunkler ansetzen.
- **Zwei Reihen Kommandostände übereinander (Baku):** Standardbaustein und eigener Bau standen am selben Ort; einen abschalten.
- **Grundebene bei `ground: 'city'` ist asphaltbraun:** Lücken im Belag wirken wie Erdflecken.
- **Farbe auf Fotofassaden:** Werkstofffarbe = Zielwert geteilt durch Mittelwert der Textur, nicht nach Gefühl.
- **Kiessaum quer auf der Fahrbahn (Ungarn m 2190):** Das Kiesbett wird an die Fahrbahnkante geklemmt, der Saum darum wurde es nicht. `splitter.js` hat es nicht gemeldet. Säume immer mit derselben Grenze bauen wie die Fläche.
- **Baumkronen aus der Nähe wie glatte Kleckse:** Die Maske der Fototafeln hat nur 256 Bildpunkte je Baum. Nicht die Textur vergrößern: In `treeSprites` (Zeile mit `LAUB`) kommen nah einzelne Blätter in Maske und Farbe, Stämme bleiben ausgenommen. Gilt für Laubbäume aller Strecken außer Spielberg. Zu weiches Vorzeichnen der Maske ergibt lose Punkte.
- **Schwarzgrüner Hügel neben einer Tribüne (Spa m 446):** gemeinsame Böschungen (`boesch`) fehlte `userData.flat`, sie beschatteten sich beim Einbacken selbst. Behoben für alle Strecken außer Spielberg. Eingrenzen: Werkstoff durch einen neuen ohne `bakeMat` ersetzen; wird die Fläche hell, ist es der eingebackene Schatten.

### Montréal, Vorprüfung (24.12.)
- **Schwarze Unterseite an Brücken, Dächern, Vorsprüngen:** `unterLicht(material, .2)` gibt nur nach unten zeigenden Flächen das Licht vom Boden zurück; Oberseiten bleiben unverändert. Besser als `envMapIntensity` anzuheben.
- **Randasphalt aufhellen:** Der Werkstoff sitzt an vier Stellen (`CHN_A`, `rm`, `a:` in `M`, `MTL_M.a`); alle zugleich ändern, sonst bleibt ein dunkler Streifen neben der weißen Linie.
- **Unterholz (`.he`) braucht eine eigene Tribünensperre** über `window.__standGroups`; `tribuenenFrei` erfasst es nicht.
- **Lackfelder am Randstein** aus Streckenpunkten (`HW + 1,42`) bauen, nur die Innenkante von Hand; Handvielecke lassen einen Asphaltstreifen frei.

### Montréal, Kritikerfunde (24.12.)
- **Schwarze glatte Löcher in Baumkronen:** der Kronenkern (`coreL`, `coreN`) trug eine 128-Pixel-Kachel, über Meter gezogen. `treeMat` legt dort jetzt Blatt- bzw. Nadelbilder auf, für alle Strecken außer Spielberg. Nicht mehr Zweige setzen.
- **Wasser wie Wellblech:** Summen weniger Sinuswellen ergeben aus der Ferne Streifen. `wellenNeu` benutzt Rauschen und unterschiedlich raue Felder.
- **Tribünengerüst hängt oder endet auf halber Höhe:** Stützen aus den Reihen `R` ableiten, nicht aus `hgt`.
- **Tribüne wirkt von unten leer:** Himmel scheint durch die Reihen; dunkle Untersicht statt mehr Publikum.
- **Publikum eintönig:** Auffällige Figuren (breite Hüte) fallen in Wiederholung zuerst auf; sie höchstens bei jedem Dreißigsten zulassen und Hüte einzeln färben.
- **Randstein spitz auslaufen lassen:** alle drei Streifen im selben Verhältnis schmaler rechnen (`F[i]`), sonst kreuzen sie sich unter 0,75 m Breite und es bleibt ein breites Endfeld. Höhe über `yL`/`yR` mit absenken, die graue Rampe entfällt dann.
- **Kameratürme (`__tvTurm`) stehen vor den Bäumen fest:** Bäume und Sträucher danach im Umkreis entfernen; bisher nur Montréal, auf anderen Waldstrecken ansehen.
- **Bild auf einem Großbildschirm:** Aufnahme aus dem Spiel in einem Blick ohne lesbare echte Marken.
- **Unbekannter Kasten auf dem Expo-Gelände:** Name in OpenStreetMap suchen, dann Archivfotos; ein erfundener Bogen fiel dem Kritiker sofort auf.

### Baku-Rundgang (25.12.)
- **Nacht abfragen immer mit `TH.night`:** `NACHT` ist ein Datenobjekt und auch am Tag „wahr“. Eine Fallunterscheidung damit nahm still den Nachtwert.
- **Nackte Hauswand mitten in der Bande:** Der Kartenumriss ragt bis 70 cm vor die Wandlinie. Mit waagerechten Strahlen von der Streckenmitte den Abstand je 4 m messen und die Wandtabelle 25 cm davor setzen.
- **Brücken aus `B.kasten` sind von unten schwarz:** eigene Fläche unter dem Träger mit `unterLicht` (am Tag rund .9), gebaut für Baku und Singapur.

### Verläufe über die Zeit (Abu Dhabi, Nutzerfund 27.12.)
- **„Die Sonne geht nicht unter“, obwohl geprüft:** `if (neu - alt < Schwelle) return` vor `alt = neu` verwirft jeden kleinen Schritt, bei 60 Bildern also alle. Den Wert immer weiterzählen, nur das teure Neuzeichnen drosseln. Verläufe mit festem Zeitschritt 1/60 in einem echten Rennen prüfen; `window.__abend` setzt den Wert direkt und der Softwarezeichner läuft zu langsam, beides hatte den Fehler verdeckt.

### Durchsichtige Balken im Himmel (Miami, Nutzerfund 27.12.)
- **Graue, halb durchsichtige Rechtecke oder „Türme“ über den Bäumen:** kommen aus der Umgebungsverdeckung (GTAO, nur Ultra). Ihr Vorlauf kennt weder die Ausstanzung noch das Drehen der Baum-Fototafeln und zeichnet volle Rechtecke. `treeSpr` ist dort jetzt ausgeblendet (alle Strecken). Neue Tafeln mit eigener Drehung im Shader ebenfalls ausnehmen.
- **Ich hatte sie erst für die ferne Skyline gehalten und das als Befund genannt:** nicht vom Aussehen schließen, sondern das Objekt ausblenden und nachsehen, ob es verschwindet. Die echte Skyline (11 km) ist nur wenige Bildpunkte hoch.
- **Ferne Türme hängen als Fetzen über dem Horizont (Miami, 27.12.):** Die dunstige Baumkulisse (Ring ab 4,7 km) steht vor `farSkyline` (R 11 km) und hat fast Himmelsfarbe, es sieht aus, als läge der Himmel davor. Miami nutzt jetzt `R: 3500`. Ferne Bauten immer vor die Kulisse setzen und aus erhöhtem Blick prüfen. Austin hat eigene Werte (`R: 3200`, `hs: 1.8`) und war am 27.12. am Bild in Ordnung.
- **Version:** `VERSION` in `index.html` und `CACHE` in `sw.js` immer gemeinsam hochzählen; 3.21 ging mit angezeigter 3.20 hinaus.

### Reifen im Cockpit (3.21, 27.12.)
- **Dreiecke auf den Reifen, dreimal gemeldet (3.17, 3.18, 3.21):** zuerst wurde nur an der Schattierung gedreht. Die Ursachen waren die Form (Modellreifen mit 2 bis 76 Ecken) und der Sägezahn-Aufdruck der Innenflanke. Bei „Kanten“ zuerst die Ecken im Netz zählen, und immer aus genau der Ansicht des Nutzers mit Zoom prüfen (`window.__camFix` vom Fahrerauge, `fov` 17).
- **Runde Teile aus Fahrzeugmodellen** nach dem Querschnitt neu drehen (`reifenGlatt`), nicht die groben Netze der Detailstufen verwenden.
- **Muster auf Flächen, die man fast von der Kante sieht,** durch glatte Ringe ersetzen.

### Feuerwerk durch Tribünen (3.23, 27.12.)
- **Teilchen mit weiter Flugbahn brauchen eine begrenzte Reichweite** (Luftwiderstand) und eine Zündhöhe aus den wirklichen Bauhöhen (`fwHoehen`), keine feste Zahl. Höhen vor `speicherFrei()` sammeln, danach sind die Netze leer.
- **„Nicht durchschneiden“ hieß auch: nie davor (3.24):** Himmelserscheinungen bekommen im Shader eine ferne Tiefe (Feuerwerk 1200 m), dann verdeckt sie jedes Bauwerk. Prüfbild mit einem Fall, der absichtlich vor der Tribüne liegt.

### Streckenwechsel und Grafikspeicher (3.25, 27.12.)
- **Immer mit Streckenwechsel prüfen, nie nur mit einer frisch geladenen Strecke:** `tools/pruefen/wechsel.js` baut viele Strecken in einer Sitzung; zwei Reihenfolgen müssen je Strecke (fast) dieselben Zahlen liefern.
- **`trackGroup.clear()` lässt `userData` stehen:** Der Wald der Nordschleife stand in der nächsten Strecke auf der Fahrbahn. `buildTrack` leert `userData`.
- **Ein `window.__…`-Name nur für eine Bedeutung:** `__wzWeg` war Zahl und Liste, nach Monaco brach der Aufbau von Interlagos mittendrin ab.
- **Nach `speicherFrei()` nie eine Geometrie `dispose()`n, die wieder gebraucht wird:** Die Kopie im Arbeitsspeicher ist leer, Fahrbahn und Banden der Nordschleife verschwanden beim Fahren. Nachstellen nur mit `probe.py … --race --frei`.
- **Freie Bande weit außen:** `trackFree` kennt nur `WL`/`WR`; `pflanzenFrei` prüft jetzt zusätzlich gegen `ZWALL`. Messen mit `tools/pruefen/baum_strecke.js` (auch Netze ohne Baum-Kennzeichen).

### Zurück auf den gelobten Stand (3.34, 01.01.2027)
- **„Gehen wir zum ursprünglichen Design zurück“ (Nutzer):** Nach mehreren abgelehnten Menüumbauten nicht weiter am neuen flicken. Unterbau und Abläufe des gelobten Stands nehmen, nur die Oberfläche ändern, und die Spielkorrekturen seitdem einzeln übernehmen.
- **`.mh` aus dem alten Menü hat durchsichtige Schrift** (Farbverlauf als Text): Wird der Hintergrund entfernt, bleibt nur der Schatten als Wisch. Immer `color` und `-webkit-text-fill-color` mitsetzen.
