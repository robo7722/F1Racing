# Chat-Notizen Grafik-Umbau (22.12.2026, gesamter Chat)

Arbeitskopie `_bots/grafik`, Branch `grafik-modelle`. Nichts ist auf `main`; dorthin erst nach ausdrücklichem Go. Aufgaben: [OFFENE-PUNKTE.md](OFFENE-PUNKTE.md), Bauwerke: [WAHRZEICHEN.md](WAHRZEICHEN.md).

## Was der Nutzer will
- **Ziel:** durchgehend fotorealistisch, beeindruckend, aus einem Guss; flüssig auf dem Galaxy S26, nicht deutlich mehr Leistung, parallel Leistung sparen.
- **Freie Hand** bei allen Modellen, Polygonen, Detailstufen, Shadern. Streckenverlauf und markante Gebäude bleiben an ihren Stellen.
- **Alles mit Texturen:** nichts mehr per Code zeichnen, keine alten Texturen übernehmen, keine hässlichen Gratis-Texturen. ElevenLabs-Guthaben darf komplett genutzt werden, aber nicht unnötig; wenn es knapp wird, Bescheid sagen. Modelle selbst bauen.
- **Von Grund auf neu modellieren**, nicht neue Bilder auf alte Klötze. Gilt für alle Wahrzeichen und alle Gebäude nahe der Strecke auf allen Strecken, mit derselben Sorgfalt wie beim Yas-Hotel. Sphere bleibt.
- **Häuser und Bäume:** Häuser nicht flach, je Region verschieden, wenig Wiederholung; Bäume neu, gut aussehend und sparsam.
- **Prüfen statt raten:** immer gegen echtes Foto und Luftbild, Unsicheres nachsehen, sich selbst hinterfragen. Der Nutzer will Offensichtliches nicht selbst melden müssen.
- **Nichts klippt,** keine verschobenen Texturen, keine Lücken, keine Löcher im Boden, keine Büsche in Tribünen.
- **Tribünen** wie in echt: Lage, Größe, Form, im Gelände sitzend, kein erfundener Erdwall.
- **Durcharbeiten,** nicht mit Zwischenständen anhalten; Bots nebenher nutzen; Speicherplatz und Testprozesse aufräumen.
- **Reihenfolge:** Wahrzeichen und nahe Gebäude → Autolack, Farben, Licht, Bäume → Monaco-Berg und übrige Punkte → Hände und Daumen ganz zum Schluss.

## Verlauf
1. **Start:** neueste Version (v3.09) geholt. Der alte Fable-Branch (Handschuhe schlecht, Gebäude falsch platziert, kein sichtbarer Gewinn) wird nicht verwendet.
2. **Erste Texturrunde:** Bäume, Häuser, Banden, Zäune, Gras, Himmel, Asphalt, Reifen, Garagen, Zuschauer als Fotofiguren.
3. **Lenkrad:** Textur saß nicht, Stufe, schiefe Knöpfe. Lösung: Körper direkt aus dem Umriss der Fotovorlage gebaut. Reifen glatt am Start, im Rennen rauer.
4. **Tribünen:** Baukasten neu, Lage nach Karte und Luftbild; selbst erfundene schwarze Vierecke entfernt.
5. **Yas-Hotel:** mehrfach beanstandet (Brücke, Naht, Klippen, Höhe, Glas). Ursache der falschen Wirkung: Die Brücke war spiegelverkehrt. Jetzt Nase am Turm, breiter Fuß am Hauptbau, dichte bläuliche Hülle; echte Glastexturen fehlen noch.
6. **Regeln eingeführt:** Klipp-Prüfung, unabhängiger Kritiker, Wahrzeichen-Liste, Gelände-Kriterium, Foto-Vergleich, Aufräumen (alle in CLAUDE.md).
7. **Las Vegas:** Riesenrad, Ballonschild, Eiffelturm, Campanile neu; Hotelbaukasten mit Relief, Strahlerlicht von unten und oben. Hoteltürme noch nicht gut genug.
8. **Drei Bau-Bots** (A: Singapur, Monaco, Baku; B: Bahrain, Dschidda, Katar, Miami, Austin, Mexiko, Madrid; C: Silverstone, Shanghai, Montréal, Suzuka, Melbourne, Interlagos) in eigenen Arbeitskopien `_bots/wzA…C`.
9. **ElevenLabs:** seit dem Nachmittag offizielle Störung, bestellte Bilder hängen. Kein Wechsel zu anderem Anbieter; regelmäßig nachsehen.
10. **Red Bull Ring:** Bulle als Skulptur, Tribüne Mitte (erst falsch mit Dach und Gegenrichtung, dann mit Erdwall, jetzt richtig als Keil auf Gerüst, Kritiker bestanden), echtes Gelände und Umgebung aus Karte.
11. **Abu Dhabi:** Shams Tower und Ferrari World neu (fehlte ganz), Graskreise unter den Häusern durch Pflaster ersetzt.
12. **Nordschleife:** Nürburg und Kaiser-Wilhelm-Turm neu, ferne Wälder mit fotografierten Baumreihen.
13. **Rechner:** 345 alte Testprofile gelöscht, alle überflüssigen Edge-Prozesse beendet; jeder Testlauf räumt jetzt selbst auf.

14. **Boxengassen (abends):** Nutzer bemängelt Stufen zwischen den Abschnitten und schlägt vor, sie schräg zum Boden zu setzen. Umgesetzt: Gebäude folgt der Steigung durchgehend, Wände senkrecht. „Keine Stufen“ ist jetzt Kriterium des Kritikers.
15. **Sichern:** Zwischenschritte immer abspeichern, damit beim Komprimieren nichts verloren geht.

## Lehren
- Ausrichtung und Grundform zuerst klären, dann Details (Brücke, Tribüne).
- Luftbilder können täuschen: blau-weiße Sitze sahen wie Dachbahnen aus. Immer zweite Ansicht (Streckenfoto) suchen.
- Schattenlängen verraten Höhen; Kamerastandort und Steigungen lassen sich aus Fotos ausrechnen.
- Höhenprofile im Spiel nicht blind glauben (Red Bull Ring war erfunden).
- Bilder vor dem Ansehen auf ihre Uhrzeit prüfen, sonst beurteilt man alte Aufnahmen.
- Zwei Netze dürfen sich keine Geometrie teilen, die ans Gelände angehoben wird (fliegende Tafeln).
- Preis je Bildmodell vorher prüfen: Seedream 5.5 rund 82 Credits mit Rabatt, 5 Pro 409.
- Nicht ankündigen, was noch nicht getan ist, und nicht vor Schluss aufhören.
- 22.12. 20:55: „schaue nach, ob da wirklich Häuser hinter der Tribüne sind, weil ich glaube, das ist falsch“ (Barcelona) → stimmte, Wohnhäuser entfernt, Zweckbauten nach Luftbild.
- 22.12. 21:00: Stadtgenerator um die Strecke entfernen, alles so platzieren, wie es sich gehört; im Hintergrund darf er bleiben, wenn es Sinn ergibt.
- 22.12. 21:08: ElevenLabs regelmäßig versuchen; alles muss danach mit den richtigen Texturen noch einmal geprüft werden.

- 22.12. 21:30: „Endlich können wir alle Texturen machen! … Alle Wahrzeichen mit Texturen checken lassen und alles texturieren.“ → Freigabe für alle nötigen ElevenLabs-Bilder; jedes Wahrzeichen nach dem Texturieren einzeln zum Kritiker; alles noch Gezeichnete ersetzen.
- 22.12. gegen 21:43: „Du denkst noch an die Normal Maps von vorhin? Du wolltest die auch bei Monaco nutzen.“ → aus jedem Fassadenblatt eine Normal Map ableiten (wz_*_n.jpg) und im Bau-Shader nutzen, Monaco zuerst; Natursteinmauer (natur.jpg, Feld 6) ebenfalls.
- 22.12. gegen 21:45: „Verliere nicht den Überblick, mache dir Notizen, was erledigt ist und was noch ansteht.“ → docs/UEBERSICHT.md, nach jedem Schritt aktualisieren.
- 22.12. gegen 21:48: „und auch die Bodentexturen mit Übergängen. Auf das achtet der Kritiker-Bot auch, oder?“ → war bisher kein fester Prüfpunkt; jetzt im Auftrag des Kritikers und je Strecke in der Übersicht.
- 22.12. gegen 21:49: „Der Kritiker soll alles überprüfen mit den gleichen Kriterien.“ → Regel in CLAUDE.md und im Auftrag des Kritikers; Prüfliste je Strecke in UEBERSICHT.md.
- 22.12. gegen 21:54: Cloud-Auslagerung besprochen und vom Nutzer verworfen („dann lass ich dich weiter arbeiten ohne die Cloud“). Repository ist öffentlich, Branch grafik-modelle NICHT hochladen.
- 22.12. gegen 21:57: „Das Gras neben der Strecke ist jetzt falsch, wenn da Asphalt ist.“ → Büschel nur auf Wiese; Fahrphysik muss zum sichtbaren Belag passen.
- 22.12. gegen 22:08: „und keine schwebenden Gebäude auch“ → automatische Schwebeprüfung in umf.js, Punkt in der Übersicht.
- 22.12. gegen 22:25: „die Tribünen sollen keine Stufen mehr haben!“ → standSchief(): Ketten von Tribünen folgen stufenlos dem Gefälle; auf allen Strecken prüfen.
- 22.12. gegen 22:28: „Schau dir an, wie Eau Rouge in echt aussieht, also die Tribüne dort.“ → Fotos holen, Tribünen links am Raidillon danach bauen (Luftbild: lange überdachte Tribüne mit weißen Trägern bei x 262–325, z −780 bis −650; davor zwei offene bei (235,−848) und (258,−812)).
- 22.12. gegen 22:32: „Tribünen auf Hängen, die ansonsten Stufen hätten, mit Bildern abgleichen.“ → Liste je Strecke aus window.__standHang (docs/TRIBUENEN-HANG.md), jede mit Originalfoto vergleichen: waagerecht auf Unterbau oder dem Gefälle folgend, nie Stufen.
- 22.12. gegen 22:47: „Auch Banden dürfen keine Stufen haben, genau so wie die Reifenstapel oder absperrungen“ → gilt für alle Strecken: Banden, Reifenstapel, Leitplanken, Zäune, Mauern folgen dem Gefälle stufenlos.
- 22.12. gegen 23:34: „wenn dein Limit ausgeht, will ich, dass du um 1:20 wieder startest und weitermachst und erst aufhörst, sobald alle Punkte umgesetzt sind. Arbeite die Nacht durch, damit ich morgen alles fertig habe“ → durcharbeiten, Wecker 1:20 Uhr; `main` bleibt ohne Go unberührt.

## 23.12.2026, Cloud
- „arbeite weiter ohne ständig zu stoppen“ → Halt nur bei 50 % Wochenverbrauch, vor `main` und bei neuer Gestaltung.
- „Wieso startest du nicht den zweiten Bot automatisch? … unstrukturiert“ → immer ein Bot neben der Hauptsitzung, Tafel und Punktliste in ARBEITSSTAND.
- „Punkt für Punkt alles abarbeiten“, „notiere dir alles, da bei der Komprimierung viel verloren geht“.
- Querstreifen in Ungarn Kurve 1 markiert: „Dieses Problem wurde doch bereits gelöst bei Red Bull Ring“ → Dreiecksnormalen, jetzt für alle Strecken geglättet.
- „Der lokale Chat hat sich das alles als Learnings notiert. Checke diese, bevor du doppelte Arbeit nach jeder Komprimierung machst“ → Pflichtliste oben in LEARNINGS, Datei wird über CLAUDE.md automatisch geladen.
- „Was war der Grund, dass du es ignoriert hast? Und was hast du noch ignoriert“ → Nachholliste N1–N7 in ARBEITSSTAND.
- „Hast du jetzt alles und sorgst dafür, dass wir mit Ordnung weiterarbeiten können und nichts mehr untergeht?“ → es gab zwei Tafeln, die sich widersprachen; jetzt nur noch `AUFGABEN.md`, automatisch geladen.
- „Du darfst immer auf OneDrive zugreifen“ → Regel in CLAUDE.md.

- **24.12.2026:** Nutzer fragt: „Wie weit bist du über die Nacht gekommen?“ Antwort: keine weitere Strecke fertig, abgenommen nur Spielberg; Ungarn am weitesten, Barcelona und Spa in Nacharbeit, Silverstone, Shanghai, Montréal und Suzuka umgebaut, aber ungeprüft vom Kritiker.
- **24.12.2026:** Nutzer fragt: „Wie viele Strecken bleiben noch?“ Antwort: 24 von 25 (5 in Nacharbeit, 4 umgebaut und ungeprüft, 15 noch umzubauen).
- **24.12.2026:** Nutzer fragt, ob Ungarn, Barcelona, Spa, Zandvoort und Monza auf dem Stand sind, den Spielberg vor seinem Test hatte.
- **24.12.2026:** „Wenn eine Strecke den Stand von Spielberg erreicht dann ist die erstmal fertig. Finale Abnahme mache ich dann im Spiel“ (als Regel in `CLAUDE.md`).

- 24.12.2026, Nutzer zum Senna-S in Interlagos (Bild mit roter Markierung): „Ist die Stelle bereits final?“, „Das ist mega verbuggt bei dir, so kantig“, „Halte Ausschau nach solchen kantigen / eckigen Kurven, auch bei anderen Strecken“. Regel in CLAUDE.md, Punkte K1 bis K4 in AUFGABEN.md.
- 24.12.2026: „ich will keine Dreiecke beim Terraforming sehen“ → Regel in CLAUDE.md, K5 in AUFGABEN.md.

- 24.12.2026: „Singapur sieht noch zu hell aus, die Beleuchtung passt noch nicht ganz.“ (Punkt SG-Licht in AUFGABEN)
- 24.12.2026: „Die Beleuchtung sollte für alle Nachtstrecken greifen, Gebäude sollten nicht zu hell wirken“ (Regel in CLAUDE.md, Punkt NACHT-Licht)
- 24.12.2026: Lichtscheinwerfer an der Marina animiert, Riesenrad soll sich drehen, „und das bei jeder Strecke wo es Sinn macht“ (Punkt BEWEGT in AUFGABEN)
- 24.12.2026: „Sieht das nicht unnatürlich hell aus?“ (Bild Singapur, eingekreist: National Gallery, Publikum an Esplanade und Kurve 17).
- 24.12.2026: „Und auch die Animationen auf alle Strecken übertragen, auch die bereits fertigen checken“.
- 24.12.2026: „Die Helligkeit für alles prüfen bei den Nachtrennen, nehme dir das als negativ Beispiel für Sachen die du noch prüfen musst“.
- 24.12.2026: „Schau dir mal die Scheinwerfer Texturen an, sind das nur Sprites die sich drehen?“ Antwort: Strahlen am Marina Bay Sands waren einfarbige Kegel ohne Textur (seit dem Umbau verloren), Flutlichtkegel sind 3D-Formen, nur der Lichthof um die Lampen ist ein Sprite. Strahlen werden neu gebaut (weicher Rand, Auslauf, Dunst, Lampenkopf).
- 24.12.2026: „Und die Lampen als solche? Sind die nur Viereckinge Sprites?“ (Nachfrage zu den Scheinwerfern; Lampenbau aller Nachtstrecken prüfen)
- 24.12.2026: „Was sind die?“ mit zwei eingekreisten weißen Scheiben über den Sky Suites (Singapur, Zielgerade). Es sind die Leuchtballons vom Foto, wirken aber wie flache Scheiben ohne Halt: neu bauen (Farben, Verlauf, Halteseil).
- 24.12.2026: „Und übernehme bei allen strecken auf den richtigen Weißabgleich bei den Strecken und Lichtern“: Fahrbahn und Lampen auf allen 25 Strecken auf Farbstich messen und am Foto derselben Tageszeit abgleichen (AUFGABEN, Punkt WEISS).
- 24.12.2026: „KEINE DREIECKE“ (Monaco, Stützmauer m 1400 rückwärts), „Das bei allen strecken“, „Als learning und Kriterium schreiben“: eingetragen in LEARNINGS, REGELN Nr. 43, Selbstprüfliste 2c und beim Kritiker als Punkt 13 (A-Fund).
- 25.12.2026, Handybild Spielberg (Cockpit, Mercedes): „Das Cockpit sie ein wenig aus wie eine Wanne jetzt. Das halb transparente Halo fehlt. Das sind jetzt allgemeine fehler. Notiere sie dir und arbeite die auch ab“
- 25.12.2026: „Achste darauf das Boxengasse zu sind bei allen strecken“, danach mit markiertem Bild Las Vegas, Ausfahrt Kurve 1: „Ist doch offen hier“. Gemessen und geschlossen: Las Vegas, Abu Dhabi, Spa, Interlagos; übrige waren zu.
- 25.12.2026: „Warum ist da Stoff an den Seiten von Cockpit?“ (Kopfschutz jetzt glatte Schale) und „Wie viel % fertig?“ (16 von 25 vorerst fertig).

## 26.12.2026
- Baseball-Stadion in Mexiko wieder einbauen: „1 ja“. Neues Cockpit abgenommen (CP2, CP3): „3ja“. Wochenverbrauch nicht beantwortet (zuletzt 24 %).

## 26.12.2026, Texturen
- „Wird auch nichts mehr selber gezeichnet und wird nur noch über Texturen gelöst?“ → P7
- „Horizon sollte auch mit Texturen laufen“ → P8
- „Das sieht gezeichnet aus“ (Philharmonie Baku) → P9a, behoben
- „Und hier ist noch ein grüner gezeichneter Hügel“ (Baku) → P9b, behoben

## 26.12.2026, Speicher und Abnahme
- „Checkst du auch die anderen Strecken ob wir uns da Speicher einsparen können?“ → P17
- „Was muss ich abnehmen?“, danach „Abgenommen“ → Farbabstimmung (ohne Spielberg), Kart-Cockpit, F2-Cockpit abgehakt; keine Freigabe für `main` und Spielberg daraus abgeleitet
- „Farbabsimmung dir Spielberg auch anpassen“ → P18, damit ist die Farbabstimmung auch für Spielberg freigegeben
- „Passt“ zum Vergleichsbild Spielberg → P18 abgenommen
- „Sollte es an den Kanten zur Banden nicht einen Schatten geben? Wie nennt man dieses Schatten“, „Oder hast du das bereits?“, zur ersten Fassung „Sieht zu pixelig aus“ → P19 Kontaktschatten, neu und weich gebaut, Vergleichsbild geschickt, bis zum Go abgeschaltet
- „Due Mauer sticht jetzt zu sehr raus“ (zweite Fassung Kontaktschatten, Barcelona) → P19, Schatten zu dunkel, schwächer einstellen
