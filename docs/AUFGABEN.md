# Aufgaben: die einzige führende Liste (wird über CLAUDE.md automatisch geladen)

**Grenzen:** Branch `grafik-modelle`; nichts auf `main` ohne ausdrückliches Go des Nutzers. Version 3.12 am 26.12.2026, 3.13 am 27.12.2026 („Ja“) und 3.14 am 27.12.2026 („hochladen“) sowie 3.15 am 27.12.2026 („Lade im Anschluss alles hoch auf main“, „lade hoch“) , 3.16 am 27.12.2026 („Lade es hoch“) und 3.17 am 27.12.2026 („Mach jedem abgehackten Punkt direkt hochladen“) und 3.21 am 27.12.2026 („Ja“) freigegeben, gilt nur für diese Versionen. Höchstens ein Bot. Halt bei 50 % Wochenverbrauch (zuletzt 24 %, 23.12.2026, vom Nutzer genannt; in der Cloud nicht ablesbar), ab 40 % keine neue Strecke. Neue Gestaltung erst als Bild. OneDrive/Vault darf immer benutzt werden (Nutzer 23.12.2026).

**Vorrang (Nutzer 26.12.2026):** „Wir sind bei 90% Verbrauch, aber das mit meiner Absicht. Alles gut. In den letzten 10% will ich noch die letzte Strecke fertig kriegen und an der Performance arbeiten“. Der Halt bei 50 % gilt dafür nicht. Ergänzt am selben Tag: Stadion, Bahrain, bewegte Umgebung und kleine Reste „gehört auch noch dazu“. Reihenfolge P1 bis P6. Nach jedem Teilschritt sichern, damit am Limit nichts verloren geht.
- [x] (26.12.) P1 Madrid übernommen, Kritiker, A-Funde behoben, Klipp-Stellen (53 Meldungen, die 18 Orte) angesehen, höchstens 442 Aufrufe
- [~] (26.12.: Bodenraster, Häuserkästen und ferne Häuser zusammengefasst; Monaco 461 auf 352 Aufrufe, Singapur höchstens 382, Montréal 392, Austin 430; Bodensäume gebündelt, Ungarn 438 auf 368; sechs weitere Strecken nachgemessen, höchstens 424; offen: Startgitter mit 22 Autos, siehe V1) P2 Leistung: Zeichenaufrufe und Dreiecke der schwersten Strecken senken, ohne sichtbaren Unterschied
- [~] (26.12.: 3.13 gebaut, gemessen und geprüft bei Tag, Nacht und Regen, Zahlen in `LEISTUNG-GRAFIK.md`; Go des Nutzers für 3.13 am 27.12.; offen: Test am Handy) P22 VORRANG (Nutzer 26.12.2026, nach dem Test von 3.12: „Handy wird noch zu heiß und es gibt kleine Rückler, ansonsten gute arbeit“) Wärme und kleine Ruckler am Galaxy S26 senken: Rechenlast je Bild messen, Auflösung und Bildtakt, Nachbearbeitung, Schatten, Ruckler-Quellen im Rennen
- [~] (27.12.: Takt folgt jetzt jedem Displaytakt, nachgestellt gleichmäßig bei 60, 80, 96 und 120 Hz; offen: Bestätigung am Handy) P23 VORRANG (Nutzer 27.12.2026, nach dem Test von 3.13: „Weniger wärme, dafür mehr ruckler“) Ruckler aus 3.13 finden und beheben, Wärmegewinn behalten; Verdacht: Bildtakt-Begrenzung `FPACE`, verteiltes Umschalten `nahTick`
- [~] (27.12.: `pflanzenFrei`, 24 Strecken gemessen 0 Treffer; Spa hatte 1 Fototafel m 1026, danach Maß verschärft, Nachmessung auf Wunsch des Nutzers abgebrochen) P24 VORRANG (Nutzer 27.12.2026: „Und sind die Bäume zufällig platziert? Manchmal sind die in Tribünen“) alle Bäume, Büsche und Tafeln rechnerisch gegen alle Tribünen und Bauten prüfen, gemeinsam sperren, alle 25 Strecken
- [x] (27.12.: neue Regel, 45 Zonen gerechnet geprüft: Randstein und Hinausrutschen 0 s; Probefahrt am Handy offen) P25 VORRANG (Nutzer 27.12.2026: „Und 5sek Strafe checken, die wird aktuell auch ohne schickane schneiden rausgegeben, woran liegt das? Was sind die Kriterien?“) falsche 5-Sekunden-Strafen finden und beheben, Kriterien nennen; noch vor 3.14. Ergänzt (Nutzer 27.12.2026: „Du kannst auch noch eine 3sek Strafe einführen wenn die angemessener ist. Wir können die einfach Track Limits nennen, oder?“): 3 s bei leichtem Abkürzen, Anzeige „Track Limits“
- [x] (27.12. in 3.16; Abnahme im Spiel offen) P31 (Nutzer 27.12.2026: „Die Reifen sollen ihren Glanz in den ersten 2 Rinden verlieren …“, berichtigt „2-3 Kurven“; „Lade es hoch“) Reifenglanz bis Ausgang Kurve 3 weg, Verschleiß unverändert
- [~] (27.12. in 3.17: Sonne blieb nach einem Grafikwechsel im Rennen stehen, behoben; Himmel wird verteilt gezeichnet; Rennlauf geprüft, Test am Handy offen) P26 (Nutzer 27.12.2026, nach dem Test von 3.15: „Sonnenuntergang bei abu Dhabi reparieren, der hängt.“) Ursache messen und beheben
- [~] (27.12. in 3.17, am Bild geprüft; Test am Handy offen) P27 (Nutzer 27.12.2026: „Die Reifen haben noch dreiecke.“) Keile auf den Reifen, alle Autos
- [x] (27.12. in 3.21, auf `main` mit Go „Ja“; Abnahme am Handy offen) P36 (Nutzer 27.12.2026: „Die Reifen haben noch dreiecke und Kanten“, „meine eigenen Vorderreifen aus der Cockpit Ansicht“, „Ich weiß nicht ob Geometrie oder Texturen das Problem sind“) Ursache messen und beheben: Reifenform und Innenflanke, siehe `REIFEN-ENTWURF.md`
- [~] (27.12. in 3.17: nur Darstellung, Physik gleich; Test am Handy offen) P28 (Nutzer 27.12.2026: „Die Reisen sollten sich dem Lenkwinkel entsprechend drehen, jetzt Slider das Auto zu sehr. Physik soll erstmal die gleiche bleiben.“, „Reisen“ als „Reifen“ gelesen) sichtbarer Einschlag der Vorderräder und Ausrichtung des Autos passend zur Kurve, nur Darstellung
- [~] (27.12. in 3.17: Aufprall am sichtbaren Bandenzug, gerechnet in Miami, Austin, Barcelona, Monaco, Mexiko; übrige Strecken nicht einzeln gemessen) P29 (Nutzer 27.12.2026: „Zu viele falsche unsichtbare Wände, die Banden sollen die Wände sein, keine unsichtbaren Wände davor mehr“) Aufprall genau an der sichtbaren Bande, alle Strecken, gemessen
- [~] (27.12. in 3.17: im Rennen nur Auflösung, Effekte, Schatten; Strecke wird vor dem nächsten Rennen neu gebaut; Spielberg und Abu Dhabi geprüft; Test am Handy offen) P30 (Nutzer 27.12.2026: „Und wenn ich die Grafik ändere während des Rennens bleibt alles schwarz“) Grafikstufe im Rennen wechseln, Bild muss bleiben
- [~] (27.12. in 3.17, am Bild geprüft; Test am Handy offen) P32 (Nutzer 27.12.2026: „Lenkrad leuchtet noch zu sehr bzw sticht zu sehr raus.“) dunkler. Dazu: „Mach jedem abgehackten Punkt direkt hochladen da nur noch 2% nutzung“ = P26 bis P32 je nach Fertigstellung sofort auf `main`
- [~] (27.12. in 3.19: Bande im Innenfeld Mexiko wieder entfernt (Nutzer: „Ich habe gesagt nur mit Strafe lösen!“), kein Aufprall ohne Bande, nur Strafe oder Zurücksetzen; Strafe `abkCheck` auf allen Strecken; Grafikwechsel baut die Strecke sofort neu, dauert etwa wie das Laden; Test am Handy offen) P33 VORRANG (Nutzer 27.12.2026: „Auffällige Stellen: In Mexiko und Grafikwechsel im Rennen beheben“) a) Mexiko m 1800 bis 1960 rechts: Aufprall ohne sichtbare Bande; b) Grafikwechsel im Rennen: auch die Strecke sofort in der neuen Stufe. Ergänzt (Nutzer 27.12.2026: „Oder eine Strafe die hart genug ist“): Abkürzen durch das Innenfeld kostet mehr, als es bringt
- [~] (27.12. in 3.18: Karte und Rangliste auf mehrere Bilder verteilt, Liedtitel gekürzt; Test am Handy offen) P34 (Nutzer 27.12.2026 mit zwei Handybildern: „Hier der ruckeltest noch und beim zweiten Bild Schecken das keine Knöpfe klippen“) a) Ruckler-Protokoll Abu Dhabi v3.15 (5.645 Bilder, 26 Ruckler, 0,5 %, längstes 33 ms, 42 % davon mit Wartezeit vor dem Bild) auswerten und senken; b) Einstellungen: langer Liedtitel läuft aus dem Knopf, alle Knöpfe auf Überlauf prüfen
- [~] (27.12. in 3.18: Reifen behoben; Ruckler nur teilweise, siehe P34, am Handy zu prüfen) P35 VORRANG (Nutzer 27.12.2026: „Die Reifen haben noch Artefakte. Ruckler sind noch ein Problem“) a) Reifen aus allen Kameras und Abständen vergrößert ansehen, Ursache messen, beheben; b) Ruckler: Ursachen über P34a hinaus suchen und senken
- [ ] P12 (Nutzer 26.12.2026: „Mache die offenen Sachen noch. Überlege wie wir das Spiel noch besser zum laufen kriegen können.“) offene Punkte P2, P6 bis P9, V1, V4 abarbeiten; Leistungsideen mit Messung in `LEISTUNG-GRAFIK.md`, Startgitter zuerst
- [x] (26.12.: `speicherFrei()` auf allen Strecken gebaut, alle 25 geprüft, im Mittel rund 107 MB Arbeitsspeicher weniger, Spielberg-Summe unverändert) P17 (Nutzer 26.12.2026: „Checkst du auch die anderen Strecken ob wir uns da Speicher einsparen können?“) Speicher aller 25 Strecken messen (`probe.py … --halde`, dazu Netzdaten und Texturen) und senken; gemessen: Monaco (282 auf 70 MB Skriptspeicher), Singapur, Baku, Barcelona
- [x] (26.12., Go des Nutzers „Kontaktschatten einschalten“: Stärke .35 auf allen Strecken außer Spielberg) P19 (Nutzer 26.12.2026: „Sollte es an den Kanten zur Banden nicht einen Schatten geben? Wie nennt man dieses Schatten“, „Oder hast du das bereits?“, zur ersten Fassung „Sieht zu pixelig aus“, zur zweiten „Due Mauer sticht jetzt zu sehr raus“) Kontaktschatten (Umgebungsverdeckung) am Fuß der Banden, Mauern und Bauten: im eingebackenen Schatten vorhanden, aber an den Banden nicht sichtbar; gebaut 26.12. (`kontAn`, bis zum Go aus), Monaco, Miami, Barcelona am Bild weich; drei Fassungen, Stärke .35 angenommen; Spielberg bleibt ohne, dort nur mit eigenem Go
- [x] (26.12. vom Nutzer abgenommen) P18 (Nutzer 26.12.2026: „Farbabsimmung dir Spielberg auch anpassen“) Farbabstimmung auch in Spielberg: eingeschaltet, sieben Blicke aufgenommen, drei vorher und nachher verglichen; Fahrbahn unverändert (Rot 7 unter Grün wie bisher)
- [~] (27.12. behoben in 3.14, 5-Runden-Rennen geprüft: Runde 4 q = 0,75, Runde 5 Nacht; am 27.12. hochgeladen; Test am Handy offen) P23 (Nutzer 27.12.2026: „Die Sonne in Abu Dhabi geht nicht unter. Die sollte immer an die ausgewählte Rundenanzahl angepasst sein, das heißt bei 5 Runden Rennen am Ende bei Nacht enden“)
- [x] (27.12. in 3.14, ohne Bildabnahme auf Wunsch „Keine Bilder, wenn das korrigiert ist hochladen“; Flanke bleibt glänzend; Abnahme im Spiel offen) P24 (Nutzer 27.12.2026: „Dazu sollen die Autoreifen am Anfang das Rennens glänzen und nur nach und nach rauer werden wie die jetzt sind. Bei rauer werden dürfen die keine streifen haben wir jetzt“, gelesen als „keine Streifen wie jetzt“) Reifen: am Start glänzend, über das Rennen matt, ohne Streifen; erst Bild zur Abnahme
- [x] P13 (Nutzer 26.12.2026: „Dann noch F1 Lenkrad in 22 übernehmen“) F1-Lenkrad übernehmen (als „F2“ gelesen; am Bild geprüft 26.12.: F2 fährt bereits mit demselben Lenkrad `SW`)
- [x] (26.12. vom Nutzer abgenommen: Kart mit neuem Lenkrad und Falten im Overall, F2 mit sichtbarem Innenraum und hellen Handschuhen) P14 (Nutzer 26.12.2026: „Cockpit F2 und GoKarts checken und grafisch anpassen“) Bestand ansehen, Foto daneben, Entwurf als Bild zeigen
- [x] (26.12. vom Nutzer abgenommen für alle Strecken) P15 (Nutzer 26.12.2026: „fotorealistischer Colourgarding für alle Strecken“) gemeinsame fotorealistische Farbabstimmung; an Rennfotos messen, Weißabgleich bleibt neutral, Entwurf als Bild zeigen, Spielberg nur mit Go
- [x] (26.12. gebaut und geprüft: Bild von Start bis Nacht, Verlauf über alle Runden, Neustart, Zeitfahren; `ABEND` in `index.html`; Probefahrt am Handy offen) P16 (Nutzer 26.12.2026: „Kriegen wir es bei abu Dhabi hin daß wir auf die komplette Länge des Rennens ein Sonnenuntergang wie in echt simulieren? Das die solle also mit Verlauf des rennen immer weiter unter geht und die letzte Runde beirets macht ist?“, „macht“ als „Nacht“ gelesen) Abu Dhabi: Himmel, Sonne, Umgebungslicht und Flutlicht folgen dem Rennfortschritt (Führender, unabhängig von der Rundenzahl), letzte Runde Nacht; ohne Ruckler, Bild an den Nutzer
- [x] (26.12., Go des Nutzers, eingeschaltet; Rennlauf bei Regen und trocken ohne Fehler; Probefahrt am Handy offen) P20 (Nutzer 26.12.2026: „Warum keinbsonnenuntergang bei regen?“, auf den Vorschlag „Ja“) Abu Dhabi auch bei Regen bis zur letzten Runde Nacht werden lassen: trüb, dann blaugrau, dann Flutlicht mit Spiegelung auf nasser Bahn, ohne sichtbare Sonne; Bild an den Nutzer vor dem festen Einbau
- [x] (26.12.: Komplett-Download gebaut und mit leerem Profil getestet, 314 Dateien, 94 MB, davon rund 45 MB zusätzlich; Go des Nutzers, eingeschaltet, Knopf nur in der installierten App oder im WebView einer APK, im Browser unsichtbar (geprüft); Test am Handy offen; Bauzeit auf mehreren Strecken deutlich verkürzt, Ergebnis gleich, alle 25 Strecken verglichen) P21 (Nutzer 26.12.2026: „Ein sinnvollen weg zum Speichern finden. Ich würde gerne alle Streckendaten herunterladen wenn ich die apk benutze, damit ich nicht immer so lange auf die Strecken warten muss. Bei der Browser Version bleibt alles wie gehabt, aber die Ladezeiten verkürzen“) APK: alle Streckendaten auf Wunsch einmal herunterladen und dauerhaft speichern; Browser: Ablauf unverändert; Ladezeit messen und in beiden verkürzen; neue Anzeige im Menü erst als Bild
- [x] P3 Bahrain m 478 bis 500 behoben und am Bild geprüft 26.12. (`foldLim`); mex, yas, mia, jed, qat gemessen, kein Fund; bra und mel ebenso 0
- [x] (26.12.) P4 Baseball-Stadion Mexiko: Kritiker, A-Funde behoben, Bild an den Nutzer; Klipp-Stellen Mexiko (42) und Bahrain (15) angesehen, sauber, einziger Fund Büsche zwischen den Gästen im Stadion gesperrt
- [x] P5 Bewegte Umgebung: nach Notizen entschieden 26.12.: Flame Towers entfallen (Rennen am Tag, die LED-Flammen leuchten nur im Dunkeln), Jeddah Fontäne und Rad beim Fahren verdeckt, Abu Dhabi laut Fotos nichts dergleichen, Bahrain Fahne weht; Katar: acht Fahnen an der Nordtribüne wehen (Code geprüft, `fahnenNetz`)
- [x] (26.12., 22 Strecken, 47 Zonen, gerechnet geprüft mit `tools/pruefen/schikanen.js`: abgekürzt 5 s, Fahrbahn und außen herum 0 s; Spielberg, Katar, Shanghai und Nordschleife ohne Zone; Probefahrt am Handy offen) P10 (Nutzer 26.12.2026: „es gibt eine Regel bei Monza und Monaco welche 5sek Strafe gibt wenn man eine Schikane schneidet. Diese Regel sollte bei allen Schikanen gelten wenn man abkürzt“) Abkürzungsstrafe auf alle Schikanen aller Strecken
- [x] (26.12. gemessen, sechs Strecken: Aufrufe und Dreiecke etwa gleich bis +13 %, Ungarn danach um 16 % gesenkt; Zeit am Handy offen) P11 (Nutzer 26.12.2026: „Also sollte das Spiel jetzt nicht langsamer laufen als vor den Umbauten?“) `main` gegen neuen Stand auf sechs Strecken messen (`vgl.js`), Ergebnis in `LEISTUNG-GRAFIK.md`
- [~] (26.12.: Käfigsteg Austin, Palmen Madrid, Büsche Stadion Mexiko, grüner Lackzipfel Baku m 200; übrige in den `KRITIK-…`-Dateien) P6 kleine Reste je Strecke, die auffälligsten zuerst
- [~] (26.12.: Brücke Abu Dhabi m 2757 behoben; größere Funde der Suche nach glatten Flächen in Las Vegas, Shanghai und Miami angesehen, in echt ebenso glatt; offen nur kleine Stellen Jeddah m 3942, Katar m 4436, Suzuka m 5143, Austin, Mexiko) P9 VORRANG (Nutzer 26.12.2026, markiertes Bild Philharmonie Baku: „Das sieht gezeichnet aus“): Philharmonie mit eigenen Fototexturen (Putz, Stein, Fenster, Dach), danach alle Wahrzeichen aller Strecken auf glatte einfarbige Flächen durchsehen
  - [x] (26.12. gebaut, Bild an den Nutzer) P9a (Nutzer 26.12.2026, markiertes Bild Baku m 3560 bis 3620) Philharmonie samt Gartenpavillon mit Fototexturen
  - [x] (26.12. gebaut, Bild an den Nutzer) P9b (Nutzer 26.12.2026: „Und hier ist noch ein grüner gezeichneter Hügel“, Baku, Blick aus Kurve 15 die Gerade hinunter) Hügel mit Fototextur und Bewuchs wie auf dem Foto
- [~] (26.12.: `horizTex` ist bereits Fototextur; ferne Flächen ohne Foto beim Fahren kaum zu sehen; Silverstone und Nordschleife nachgemessen: Ferne fast durchweg Fototextur; übrige Strecken beim nächsten Umbau) P8 (Nutzer 26.12.2026: „Horizon sollte auch mit Texturen laufen“) Fernhorizont (`horizTex`) aller Strecken auf eigene Texturen umstellen: Umriss bleibt aus echten Höhendaten, Flächen (Wald, Fels, Wiese, Stadt, Wüste) aus eigenen Fototexturen; Entwurf erst als Bild zeigen, Spielberg zuletzt und nur mit Go
- [~] (26.12. gemessen, Ergebnis in `AUSNAHMEN-TEXTUREN.md`; Einzelfund Las Vegas geklärt) P7 (Nutzer 26.12.2026: „Wird auch nichts mehr selber gezeichnet und wird nur noch über Texturen gelöst?“) `tex.js` auf allen Strecken ohne Messung nachholen (mia, cota, mex, mad, bhr, jed, qat, vegas, yas, sgp, baku, nos, bcn, spa, zan, monza) und Shanghai Z3946 klären; was nicht in `AUSNAHMEN-TEXTUREN.md` steht, durch eigene Textur ersetzen

- [x] (27.12. in 3.20, Go „Ja“) Durchsichtige Balken im Himmel (Nutzer, Miami): Baum-Fototafeln aus der Umgebungsverdeckung genommen; am Bild geprüft in Miami, Test am Gerät offen
- [x] (27.12. in 3.22, Go „Ja“) Miami: ferne Skyline vor die Baumkulisse gerückt (`R: 3500`), Austin geprüft (in Ordnung); Test am Gerät offen
- [~] (27.12.: Durchschneiden behoben und gemessen, neue Sprites eingeschaltet, 3.23 mit Go „Ja“ auf `main`; Test am Handy offen; siehe `FEUERWERK.md`) P37 (Nutzer 27.12.2026: „Das Feuerwerk sieht nicht mehr passend aus, erstelle neue Sprites und die sollen nicht durch Tribünen clippen“)
- [~] (27.12.: 3.24 am Bild geprüft, mit Go „Ja“ auf `main`; Test am Handy offen) P38 (Nutzer 27.12.2026: „Die Sprites vom Feuerwerk müssen in den Hintergrund also hinter Strukturen“)
- [~] (27.12. in 3.25: `dispose()` in `evictTick` entfernt, mit `--race --frei` nachgestellt und am Bild geprüft; Test am Handy offen) P39 (Nutzer 27.12.2026 mit Handybild: „Bei Nürnburgring verschwindet irgendwann die Asphalt Texturen“) Nordschleife: Fahrbahn wird zu Wiese
- [~] (27.12. in 3.25: Wald der Nordschleife wurde in die nächste Strecke vererbt, Aufbau brach nach manchem Wechsel ab, Miami-Bäume im Auslauf; alle 25 nach Streckenwechsel gemessen, kein Stamm auf der Fahrbahn; Test am Handy offen) P40 (Nutzer 27.12.2026 mit Handybild Interlagos: „Bei anderen Strecken stehen Bäume auf der strecke“) alle Strecken messen und beheben

**Nach jedem Schritt:** 1. am Bild oder durch Messung prüfen, 2. hier abhaken, 3. committen und pushen. Neuer Wunsch des Nutzers: sofort als Punkt hier eintragen, erst dann weiterarbeiten. `[x]` = geprüft, `[~]` = teilweise, Rest steht dabei.

**Welche Datei wofür:** hier = was zu tun ist · `LEARNINGS.md` = Fehler und Lösungen · `KRITIK-OFFEN.md` = alle Funde je Strecke · `UEBERSICHT.md` = Status je Strecke · `OFFENE-PUNKTE.md` = Wünsche und Ideen · `CHAT-NOTIZEN.md` = Aussagen des Nutzers · `ARBEITSSTAND.md` = Technik und Verlauf.

## Nächste Woche (Nutzer 27.12.2026: „To-Dos für nächste Woche“; ab dem neuen Wochenlimit, Neustart 30.12.2026 02:00 UTC)
Noch nichts begonnen. Reihenfolge wie vom Nutzer genannt. Der Halt bei 50 % Wochenverbrauch gilt dann wieder.
**Ablauf (Nutzer 29.12.2026):** „Du fängst heute Nacht um 3Uhr automatisch mit W5 und W6 an und arbeitest die zuende.“, „Dann weiter mit W4“, „Sobald die Punkte fertig sind machst du alleine am W1 weiter. Ich nehme nur finale Cockpits ab.“, „W2 und W3 fängst du erst mit mir morgen an.“ Also: Start 30.12.2026 03:00 deutscher Zeit, Reihenfolge W5, W6, W4, W1, ohne auf Zwischenabnahmen zu warten; die Bilder je Schritt trotzdem zeigen. W1: nur die fertigen Cockpits zur Abnahme vorlegen. W2 und W3 NICHT ohne den Nutzer beginnen. Unverändert: Halt bei 50 % Wochenverbrauch, höchstens ein Bot. **Freigabe `main` (Nutzer 29.12.2026: „Ja“ auf die Frage, ob W5, W6 und W4 nachts jeweils direkt auf `main` dürfen, sobald fertig und geprüft):** gilt nur für W5, W6 und W4; W1 erst nach Abnahme der fertigen Cockpits durch den Nutzer.

- [ ] W1 „historische Cockpits uberarbeiten und aufwerten“: alle sechs Klassiker (`KLASSIKER.md`, `modelle/klassiker/LIESMICH.md`, `COCKPIT.md`) aus der Cockpitsicht neben Originalfotos legen, je Auto zuerst einen Entwurf als Bild zeigen, erst nach dem Go einbauen Leistung gehört zur Abnahme (siehe W6): vor dem Umbau Ausgangswerte messen (Zeichenaufrufe, Dreiecke, Daten je Bild in der Cockpitansicht), jedes fertige Cockpit nachmessen und zu schwere vor dem Vorlegen vereinfachen.
- [ ] W2 „Physik Überarbeiten“: zuerst mit dem Nutzer klären, was stört (Rutschen, Bremsen, Lenkung, Randsteine, Gegner), Ist-Zustand messen (Rundenzeiten, Bremswege, Kurventempo); hebt die Vorgabe „Physik soll erstmal die gleiche bleiben“ (P28) auf; danach Strafen und Gegner prüfen
- [ ] W3 „strecken von 2027 einfügen und neue Saison“: zuerst den offiziellen Kalender 2027 sowie Teams und Fahrer an der Quelle prüfen (Lackierungen bleiben die von 2026, siehe W5), dann fehlende Strecken nach dem Ablauf von Spielberg bauen; Vermutung aus dem Gedächtnis, nicht geprüft: Portimão und Istanbul neu; klären, ob die Saison 2026 wählbar bleibt
- [ ] W4 „englische Lokalisierung“: alle sichtbaren Texte (Menüs, Einstellungen, Meldungen, Boxenfunk, Kartstrecken) sammeln, Sprachwahl Deutsch/Englisch; Knöpfe danach mit `tools/menue/pruefen.js` auf Überlauf prüfen; die neue Einstellung im Menü zuerst als Bild zeigen
- [~] (30.12. in 3.26 auf `main`: alle elf F1-Teams mit eigener Ansicht von oben, Rücklicht als LED-Feld, 15 F2-Autos von oben angesehen; Reste: kleine Schriftstücke auf der Haube bei Cadillac, „Claude“ und „Core Scientific“ am Anfang leicht angeschnitten, Aston-Martin-Heckflügel wellig; Abnahme im Spiel offen) W5 „Autotexturen Überarbeiten (von oben gibt es Probleme)“: zuerst alle Teams von oben aufnehmen (Verfolger- und TV-Kamera, Showroom), Fehler je Auto auflisten und die Ursache messen; Vorarbeit in `IDEE-LIVERIES.md` und `KRITIK-Autos.md`; Lack 2026 kommt aus der gebackenen Textur (LEARNINGS); Entscheidung (Nutzer 29.12.2026: „Wir nehmen die Texturen von dieser Saison“, verstanden als Lackierungen 2026): die Lackierungen 2026 werden überarbeitet und gelten auch für die neue Saison (W3), keine Lackierungen 2027 bauen; Entwurf zuerst als Bild zeigen
- [~] (30.12. in 3.27: fester Zeigetakt, weniger Zeichenaufrufe, keine späten Texturen im Cockpit, siehe `LEISTUNG-GRAFIK.md`; offen: Bestätigung am Handy, Messung der sechs neuen Cockpits aus W1) W6 „weitere Leistungsoptimierung vor allem TV und Cockpit Ansicht“ (Nutzer 27.12.2026): zuerst `LEISTUNG-GRAFIK.md` lesen; TV- und Cockpitansicht gegen die Verfolgerkamera messen (Zeichenaufrufe, Dreiecke, Zusatzdurchgänge wie Spiegel, Helm und Halo, Daten je Bild), größten Posten zuerst senken, ohne sichtbaren Unterschied; danach Ruckler-Protokoll des Nutzers vom Handy je Ansicht, offene Reste aus P2, P22, P34 und P35 hier mit erledigen; mit W1 abstimmen (neue Cockpits nicht schwerer als nötig) VORRANG innerhalb W6 (Nutzer 29.12.2026, Test am Handy): „60FPS Modus erzeugt noch Rückler, ohne Cap läuft es flüssig aber Handy wird heiß.“ Ziel: 60-Bilder-Modus so gleichmäßig wie ohne Begrenzung, ohne die Wärme; Bildtakt (`FPACE`, `tools/pruefen/bildtakt.js`) als Ursache zuerst prüfen, auch ungleichmäßige Zeitpunkte von `requestAnimationFrame` und den Zeitschritt der Physik/Kamera, dann Last je Bild senken. Ergänzt (Nutzer 29.12.2026: „W6 auch an den neuen Cockpits testen“): W6 ist erst fertig, wenn auch die sechs neuen Cockpits aus W1 gemessen sind; dieselbe Messung wie beim F1-Cockpit, je Klassiker vorher und nachher.

## Aufgabentafel (wer macht was, nach jedem Schritt nachführen)
| Wer | Aufgabe | Stand |
|---|---|---|
| Bot (Branch `grafik-c`) | `wahrzeichen-C` und Silverstone Schritte 1 bis 4 | fertig und übernommen 24.12.; `KRITIK-SILVERSTONE.md`, Kritiker steht aus |
| erledigt | mittlere Funde Monza, Zandvoort, Spa (Branch `grafik-funde`) | übernommen, vom Kritiker noch nicht geprüft |
| erledigt | Shanghai Schritte 1 bis 4 (Branch `grafik-d`) | übernommen 24.12.; `KRITIK-SHANGHAI.md`, Kritiker steht aus |
| erledigt | Monza: alle 12 Funde aus Runde 2 behoben, `klippf` 17 Meldungen angesehen, neue Gebäude nach den Boxen | vorerst fertig 24.12. |
| erledigt | Zandvoort: alle 12 Funde aus Runde 4 behoben, `klippf` 8, `klippd` 11 Meldungen angesehen | vorerst fertig 24.12. |
| erledigt | Interlagos Schritte 1 bis 4 (Branch `grafik-i`), neues Höhenprofil | übernommen 24.12.; `KRITIK-INTERLAGOS.md`, Kritiker und Probefahrt stehen aus |
| erledigt | Silverstone: alle 12 Funde aus Runde 1 behoben, `klippf` 12, `klippd` 11 Meldungen angesehen | vorerst fertig 24.12. |
| erledigt | Monaco Schritte 1 bis 4 (Branch `grafik-j`) | übernommen 24.12.; `KRITIK-MONACO.md`, bessere Fotos für die Mappe, Kritiker und Probefahrt stehen aus |
| erledigt | Singapur Schritte 1 bis 4 (Branch `grafik-k`) | übernommen 24.12.; `KRITIK-SINGAPUR.md`, Kritiker und Probefahrt stehen aus |
| erledigt | Baku Schritte 1 bis 4 (Branch `grafik-l`), neue Streckenlinie und Höhen | übernommen 24.12.; `KRITIK-BAKU.md`, Kritiker und Probefahrt stehen aus |
| erledigt | Melbourne Schritte 1 bis 4 (Branch `grafik-h`), neue Streckenlinie | übernommen 24.12.; `KRITIK-MELBOURNE.md`, Kritiker und Probefahrt stehen aus |
| erledigt | Spa: Funde aus Runde 11 behoben (Branch `grafik-g`), übernommen 24.12. | 38 `klippf`-Meldungen angesehen, sauber, vorerst fertig 24.12. |
| erledigt | Spa: Ränder nach Luftbild (`SPA_RAND`), `klippf` und `klippd` angesehen, 20 Fahrerblicke stimmig | 24.12.; Kritiker Runde 10 durchgefallen |
| erledigt | Montréal Schritte 1 bis 4 (Branch `grafik-e`), neue Streckenlinie | übernommen 24.12.; `KRITIK-MONTREAL.md`, Kritiker und Probefahrt stehen aus |
| erledigt | Suzuka Schritte 1 bis 4 (Branch `grafik-f`) | Kritikerfunde behoben, vorerst fertig 24.12.; Reste in `KRITIK-SUZUKA.md` |
| Hauptsitzung | Interlagos: Bodenschrift und Bodensprung im Senna-S (Nutzerfund 24.12., NF1) | behoben 24.12. |
| Kritiker 24.12. | Suzuka, Melbourne, Baku, Interlagos durchgefallen, Funde in den `KRITIK-…`-Dateien | Suzuka, Baku, Interlagos behoben, Melbourne behoben; Monaco durchgefallen, inzwischen behoben; Montréal behoben; Singapur wartet |
| erledigt | Baku BK1 bis BK12 und Interlagos IK1 bis IK12 behoben (Branch `grafik-m`), übernommen 24.12. | vorerst fertig 24.12. |
| erledigt | Montréal MT1 bis MT12 behoben (Branch `grafik-o`), übernommen 24.12. | vorerst fertig 24.12. |
| erledigt | Monaco MK1 bis MK12 behoben (Branch `grafik-n`), übernommen 24.12. | vorerst fertig 24.12. |
| erledigt | Melbourne: alle Funde behoben, Laub aus der Nähe (Fototafeln, gemeinsam); Spa: schwarzer Hügel m 446 | vorerst fertig 24.12. |
| erledigt | Boxenfront gegen Baukörper in Singapur, Montréal und Monaco angesehen, sauber; Belag der Boxengasse bis an die Mauer | 24.12.; die noch nicht umgebauten Strecken beim Umbau ansehen |
| erledigt | Abu Dhabi: Funde YK1 bis YK12 behoben, Rundgang alle 40 m, Nachtmessung, Weißabgleich, `klippf`/`klippd` angesehen, Spielberg unverändert | vorerst fertig 25.12. |
| erledigt | Las Vegas: Funde VK1 bis VK12 behoben, VK13 teilweise, Rundgang alle 40 m, `klippf`/`klippd` angesehen, Spielberg-Summe unverändert | vorerst fertig 25.12. |
| erledigt | Bahrain: Funde HK1 bis HK12 behoben (HK3, HK12 mit kleinem Rest), Prüfläufe, Spielberg-Summe unverändert | vorerst fertig 25.12. |
| erledigt | Katar: Funde QK1 bis QK12 behoben, Restprüfung | vorerst fertig 25.12. |
| erledigt | Austin: Funde AK1 bis AK12 behoben, Prüfläufe, Rundgang, Spielberg-Summe unverändert | vorerst fertig 26.12. |
| erledigt | Miami: Funde MI1 bis MI12 behoben, Prüfläufe, Spielberg-Summe unverändert | vorerst fertig 26.12. |
| erledigt | Mexiko: Funde MK1 bis MK12 behoben, übernommen 26.12. | vorerst fertig 26.12. |
| erledigt | Madrid Schritte 1 bis 4 (Branch `grafik-y`), übernommen 26.12. | `KRITIK-MADRID.md` |
| erledigt | Madrid: Kritiker gelaufen, Funde DK1 bis DK10 behoben, übernommen 26.12. | vorerst fertig 26.12.; Reste DK11, DK12 |
| erledigt | Jeddah: Funde JK1 bis JK12 behoben (JK7 mit Rest), schwebende Gäste behoben, Prüfläufe, Spielberg-Summe unverändert | vorerst fertig 25.12. |
| erledigt | Nordschleife: Funde NK1 bis NK12 behoben, Prüfläufe, Spielberg-Summe unverändert | vorerst fertig 25.12. |
| erledigt | Miami Schritte 1 bis 4 (Branch `grafik-v`) | übernommen 25.12. |
| erledigt | Singapur: Funde SK1 bis SK12 behoben, Reste SK1, SK4, SK7 | vorerst fertig 24.12. |
| Hauptsitzung | K7 Dreiecke, WEISS und BEWEGT auf den fertigen Strecken | läuft |
| erledigt | Shanghai: Funde aus Runde 1 behoben, `klippf` und `klippd` je 7 Meldungen angesehen | vorerst fertig 24.12. |

## Ungarn, Schritt für Schritt (abhaken, sobald gebaut UND am Bild geprüft)
- [x] U0 Fotos, Luftbild (alle Kurven), Fotos vom Umbau 2025 gesichtet
- [x] U1 Boden: Kies nur an zwei Stellen, heller Asphaltauslauf außen, Wiese innen, Türkis nur an den Außenrandsteinen wie im Luftbild; Draufsicht neben Luftbild verglichen, Ausläufe m 1520 bis 1725 und 2775 bis 2990 auf echte Breite, graue Kartenflecken und Mähstreifen weg; aus Fahrersicht geprüft
- [x] U1a (Nutzer, „Schau dir auch die Kies-Lösung an“): Kiesbetten nach Luftbild 2025 als Dreiecke, feines Korn und Harkrillen wie Zandvoort, dunkler Asphaltkeil, Zaun hinter dem Bett, Kartenkies hinter den Banden weg; am Bild geprüft. Baustein danach für alle Strecken außer Spielberg
- [x] U2 Farben: Wände durchgehend blau mit roten Enden, Schrift HUNGARORING und rotes Zeichen in Kurve 1, Wand dort auf 43 m gerückt; am Bild geprüft
- [x] U3 Boxengebäude neu (Foto 2025): Schrift, Balkone am roten Feld, Tore, Kommandostände, Stirnwände am Bild geprüft
- [x] U4 Haupttribüne neu (Foto 2025): Publikum natürlich gemischt, Dachuntersicht heller, Tafeln aus den Sitzen entfernt; am Bild geprüft
- [x] U5 alter runder Turm entfernt (im Luftbild 2025 nicht mehr da)
- [x] U6 fünf Übergänge gebaut (m 694, 2224, 2987, 3417, 3591), am Bild geprüft, Tafeln an den Stützen entfernt
- [x] U7 übrige Tribünen: Einzelpersonen, Sitze blau, zwei Ränge rotbraun, am Bild geprüft (Klipp-Prüfung folgt in U9)
- [x] U8 Umgebung: Waldrand am Kamm geschlossen, Hecken bis zum Boden, erfundene und doppelte Häuser entfernt; an 24 Fahrerblicken geprüft
- [x] (gemessen 24.12.: nur vereinbarte Ausnahmen übrig) U8a Texturen (Nutzer 23.12.2026, Regel wiederholt): `tex.js` für Ungarn, alles Gezeichnete oder Einfarbige an neuen Bauten durch eigene Texturen ersetzen; Asphaltnamen von 14 Strecken korrigiert, laden prüfen
- [x] U8b Bremsspuren: alle 16 Anbremszonen in Ungarn angesehen, liegen auf der Ideallinie
- [x] (24.12., offen nur Nr. 9 Kosten und Nr. 12 Licht) U8c `docs/REGELN.md` Punkt für Punkt für Ungarn abhaken
- [x] (24.12., 4 statt 14 Meldungen, angesehen) U9 Selbstprüfliste, `klippd.js` und `klippf.js`, gemeldete Stellen ansehen, `FEHLER_SEITE []`
- [x] (durchgefallene Funde behoben und am Bild geprüft; nach der Regel vom 24.12. keine weitere Runde) U10 Kritiker einmal (Bot muss fertig sein), A-Funde beheben
- [x] (25.12.) U11 Bilder an den Nutzer, Listen nachgeführt

### Nachholliste (Nutzer 23.12.2026, 23:10: „was hast du noch ignoriert“)
- [x] N1 `sicht.js` für Ungarn gelaufen (23.12.): Boxen, Haupttribüne samt Stirnseiten, Turmstandort und alle fünf Brücken sind beim Fahren zu sehen, Rückseiten nur flach (6 bis 10 Grad): dort schlicht bauen. Ab jetzt vor jeder Strecke
- [x] (26.12.) N2 Einzelpersonen gemeinsam in `buildStand` für alle Strecken; Personen gemessen (`window.__leute`): Ungarn 11.437, Spa 12.201, Zandvoort 15.633, Monza 20.824, Barcelona 23.222; je sechs Fahrerblicke angesehen
- [x] N3 Zandvoort `klippf` und `klippd` gelaufen, alle Stellen angesehen (24.12.)
- [ ] N4 Dreiecke und Zeichenaufrufe des Hintergrundbewuchses je Strecke vorher/nachher messen (Millisekunden in der Cloud wertlos)
- [x] (26.12.) N5 Glättung der Bodenstreifen: Spielberg, Ungarn, Spa, Barcelona, Monza, Zandvoort angesehen, gut; alle Strecken geladen
- [x] N6 Learnings vor jeder Etappe: jetzt über `@docs/LEARNINGS.md` in `CLAUDE.md` fest eingebunden, Vault gleicher Stand
- [x] N7 Chat-Notizen vom 23.12. nachgetragen

## Cockpit (Nutzer 25.12.2026, mit Handybild Spielberg, Mercedes: „allgemeine Fehler, notiere sie dir und arbeite die auch ab“)
- [x] (25.12., F1 und F2, Tag und Nacht am Bild geprüft) CP1 Halbtransparenter Halo fehlt in der Cockpitansicht: wieder einbauen, alle Autos mit Halo
- [x] (Go des Nutzers 26.12.2026) (25.12. gebaut: runder Rand, Polster mit Naht, dunkler Innenraum; Bild an den Nutzer geschickt, Go steht aus; Mercedes, Red Bull, Ferrari, Alpine, F2 geprüft, auch im Regen bei Tag und Nacht und in der TV-Kamera; Ferrari und Alpine nachts zusätzlich angesehen, sauber) CP2 „Das Cockpit sieht aus wie eine Wanne“: breiter leerer Innenraum mit weit außen liegenden Rändern; Cockpitrand und Innenraum nach Foto, alle Autos

- [x] (Go des Nutzers 26.12.2026) (25.12. gebaut, am Bild geprüft bei Mercedes, Bild an den Nutzer geschickt) CP3 „Warum ist da Stoff an den Seiten?“ (Nutzer 25.12.): Kopfschutz jetzt glatte matte Schale ohne Gewebe und Naht, niedriger; Go steht aus
- [x] (25.12., Mercedes vorher und nachher verglichen) CP4 Ärmel bei vollem Lenkeinschlag nicht mehr körnig

## Boxengasse (Nutzer 25.12.2026, wörtlich: „Achste darauf das Boxengasse zu sind bei allen strecken“)
Vom Nutzer am 25.12. mit markiertem Bild (Las Vegas, Ausfahrt Kurve 1: „Ist doch offen hier“) bestätigt: Einfahrt und Ausfahrt sind geschlossen, keine Lücke zum Hineinfahren. Prüfung: `tools/pruefen/boxendicht.js` (muss 0 Stellen melden) UND Bilder von Ein- und Ausfahrt.
- [x] (25.12., alle 25 gemessen und angesehen) BG1 Bestand auf allen 25 Strecken messen: Wo ist die Bande an Ein- und Ausfahrt offen, kommt man mit dem Auto hinein?
- [x] Las Vegas: Ausfahrt und Einfahrt geschlossen, am Bild geprüft 25.12.
- [x] (25.12.: Abu Dhabi, Spa, Interlagos, Bahrain geschlossen und am Bild geprüft; Spielberg war zu) BG2 offene Stellen schließen, gemeinsamer Baustein, je Strecke aus Fahrersicht ansehen; Spielberg nur melden

## Banden und Boden, Nachmessung (26.12.2026)
- [x] BB1 `bandenboden.js` misst jetzt mit Straßenhöhe; 14 Strecken neu gemessen, Verdachtsstellen angesehen
- [x] BB2 behoben: Suzuka m 1755 bis 1862 (Mauer verdeckt), Nordschleife (Löcher in der Wiese, ganze Strecke); Neubau und Bilder geprüft, Spielberg-Summe unverändert
- [x] BB3 angesehen, sauber oder beim Fahren nicht sichtbar: Interlagos m 454 und 3528, Austin m 5088, Monza m 4790, Silverstone m 874, 2932, 5721, Shanghai m 1520
- [x] (26.12.) BB5 Bodenraster unter Asphalt (Fund Mexiko) in Jeddah, Katar, Miami gemessen (`rastertief.js`): innerhalb der Banden nirgends offen, nichts zu ändern; Austin Weißabgleich nach Umbau 0,0 / −0,7
- [x] (26.12.) BB4 alle neun gemessen und angesehen: Jeddah behoben (Bande m 1254 bis 1410 links steckte bis 60 cm im Auslauf, Stufen an den Zugenden), Miami behoben (drei Stufen von 13 bis 22 cm m 3318, 3388, 3476); Shanghai, Bahrain, Katar, Singapur, Melbourne, Montréal, Las Vegas aus Fahrersicht sauber. Neues Werkzeug `tools/pruefen/zugende.js`

## Mexiko: Baseball-Stadion (Nutzer 26.12.2026: „ja“)
- [x] (26.12.) MB1 Lage und Umriss aus Luftbild und Karte, Fotos, `sicht.js`: was sieht man beim Fahren
- [x] (26.12.) MB2 bauen, neben Foto prüfen, `klippf`/`klippd`, Leistung vorher und nachher
- [x] (26.12.) MB3 Kritiker gelaufen, A-Funde behoben

## Kantige Kurven (Nutzer 24.12.2026), alle Strecken
- [x] K1 Interlagos Senna-S: Lackfläche, Gelbband und Schriften neu und glatt, Boden ohne Sprung (`MULDE`), am Bild geprüft 24.12.; ebenso „SAO PAULO“ und „BRASIL“
- [x] K2 (24.12., misst auch Höhensprünge und Lichtkanten) Prüfskript `tools/pruefen/ecken.js` bauen (Knicke in Rändern, Randsteinen, Lack- und Asphaltkanten, unruhige Höhen)
- [x] (24.12., auf den 14 umgebauten Strecken; jede weitere beim Umbau) K3 damit alle Strecken messen, Meldungen vergrößert ansehen und beheben. Fertige zuerst: Ungarn, Barcelona, Spa, Zandvoort, Monza, Silverstone, Shanghai (Spielberg nur messen und melden), dann Montréal, Suzuka, Melbourne, Monaco, Singapur. Erledigt 24.12.: Interlagos, Ungarn, Barcelona, Spa, Zandvoort, Monza, Shanghai (je 24 Fahrerblicke angesehen, glatt); Suzuka, Singapur, Monaco, Montréal, Melbourne, Silverstone ebenso; Spielberg nur gemessen: 25 Meldungen, 24 Fahrerblicke glatt, nichts geändert
- [~] K5 (Ursache 24.12. gemeinsam behoben: Boden war in 2-m-Treppen gebaut, jetzt stetig; Spalten zwischen zwei Hängen schließt `hangSpalten()`: Suzuka, Interlagos, Spa, Zandvoort, Ungarn, Barcelona, Shanghai je fünf bis zwölf Blicke angesehen, sauber; Monza, Silverstone, Melbourne, Montréal, Singapur sind eben, Monaco ohne Treffer) (Nutzer 24.12.2026) keine sichtbaren Dreiecke im Gelände: Facetten an Hängen, durchstechende Bodendreiecke, zackige Übergänge; auf allen Strecken messen (K2 erweitern) und beheben, Interlagos zuerst
- [~] K7 KEINE DREIECKE AUF MAUERN (Nutzer 24.12.2026, markiertes Bild Monaco m 1400 rückwärts: keilförmige Schatten auf der Stützmauer; „Das bei allen strecken“): Ursache beheben, Prüfskript für alle Strecken, danach je Strecke abhaken Ursache gemeinsam behoben (`wandGlatt`), Monaco m 1400 am Bild geprüft, als Learning und Abnahmekriterium eingetragen; alle Strecken außer Nordschleife an gemeldeten Stellen und 12 Rundblicken angesehen, keine Keile mehr (25.12.); Nordschleife beim Umbau ansehen
- [~] K6 MAUERN (Nutzer 24.12.2026: „Achte auf solche Fehler, nimm das als Learnings auf“): Relief verkehrt herum (gemeinsam behoben), harte Steinwechsel, Bauteile in Wänden. Rundgang alle 40 m in beide Richtungen auf jeder Strecke, fertige zuerst; Abu Dhabi [x] 25.12., Monaco [x] 25.12., Silverstone [x] 25.12., Ungarn [x] 25.12., Barcelona [x] 25.12., Zandvoort [x] 25.12., Spa [x] 25.12., Monza [x] 25.12., Baku [x] 25.12. (behoben in Branch `grafik-q`: Bande vor dem Eckhaus m 3700, schwarze Brückenunterseiten), Shanghai [x], Interlagos [x], Melbourne [x], Suzuka [x], Montréal [x], Singapur [x] 25.12. (Behebungen in `grafik-q`: Brückenunterseiten, schwebende Büsche an Hängen, Laub in der Tafel m 4620), Spielberg [x] 25.12. (216 Blicke nur angesehen, nichts Neues, nichts geändert); Las Vegas [x] 25.12. (312 Blicke); Miami [x] 25.12. (270 Blicke); Austin [x] 26.12. (276 Blicke); Mexiko [x] 26.12. (216 Blicke); offen: die noch nicht umgebauten Strecken jeweils beim Umbau
- [x] K4 Punkt in die Selbstprüfliste (`STRECKEN-ANLEITUNG.md`) und `REGELN.md`

## Je Strecke immer derselbe Ablauf: der Prozess vom Red Bull Ring (Nutzer 23.12.2026: „war der richtige, alle Strecken nach dem Prozess abarbeiten“)
Strecke für Strecke fertig machen, nicht erst alle umbauen. Neben mir arbeitet immer ein Bot (nur während eines Kritikerlaufs nicht).
1. Funde und Learnings zur Strecke lesen (`grep -i`), `sicht.js`: was sieht man beim Fahren.
2. Originalfotos und Luftbild holen, Punktliste hier anlegen (Boden, Randsteine, Boxen, Tribünen, Bauten, Bäume, Hänge und Hintergrund, Zuschauer, Banden, Licht).
3. Bauen, jeden Punkt am vergrößerten Bild neben dem Foto prüfen, erst dann abhaken.
4. Selbstprüfliste (`STRECKEN-ANLEITUNG.md`), `klippf.js`, `klippd.js`, Ladefehler.
5. Kritiker mit Mappe aus Spielbild und Foto. Alle A-Funde beheben, Ursache statt Aussehen, B-Funde so weit sie auffallen.
6. (Nutzer 24.12.2026) Sind nach einer Kritikerrunde alle A-Funde und die auffälligen B-Funde behoben und am Bild geprüft, hat die Strecke den Stand von Spielberg und ist vorerst fertig. Erneut zum Kritiker nur, wenn danach viel umgebaut wurde.
7. Bilder aus Spielkameras an den Nutzer, offene Kleinigkeiten ehrlich dazu; Listen und Vault nachführen. Die Endabnahme macht der Nutzer im Spiel; ich mache inzwischen mit der nächsten weiter.

## Reihenfolge der Strecken
- [x] Spielberg: vom Nutzer abgenommen (3.10 am Handy, 23.12.2026) und Maßstab für alle anderen
- [x] Ungarn: vorerst fertig (Stand Spielberg, 24.12.); Endabnahme durch den Nutzer im Spiel
- [x] Barcelona: vorerst fertig (Stand Spielberg, 24.12.); kleine Reste C11, C12 in `KRITIK-BARCELONA.md`
- [x] Spa und Zandvoort: vorerst fertig (Stand Spielberg, 24.12.); Reste in `KRITIK-SPA.md` und `KRITIK-ZANDVOORT.md`
- [x] Monza: vorerst fertig (Stand Spielberg, 24.12.); Reste in `KRITIK-MONZA.md`
- [x] Silverstone: vorerst fertig (Stand Spielberg, 24.12.); Reste in `KRITIK-SILVERSTONE.md`
- [x] Shanghai: vorerst fertig (Stand Spielberg, 24.12.); Reste in `KRITIK-SHANGHAI.md`
- [x] Suzuka: vorerst fertig (Stand Spielberg, 24.12.); Reste in `KRITIK-SUZUKA.md`
- [x] Melbourne, Interlagos: vorerst fertig (Stand Spielberg, 24.12.); Reste in den `KRITIK-…`-Dateien
- [x] Montréal: vorerst fertig (Stand Spielberg, 24.12.); Reste in `KRITIK-MONTREAL.md`
- [x] Baku: vorerst fertig (Stand Spielberg, 24.12.); Reste in `KRITIK-BAKU.md`
- [x] (alle sechs Nachtstrecken gemessen, 26.12. abgehakt) NACHT-Licht (Nutzer 24.12.2026: „Die Beleuchtung sollte für alle Nachtstrecken greifen, Gebäude sollten nicht zu hell wirken“): Flutlicht nimmt mit Abstand und Höhe zur Strecke ab, gemeinsamer Baustein; auf jeder Nachtstrecke am Bild prüfen
  - [x] (Nutzer 24.12.2026: „Die Helligkeit für alles prüfen bei den Nachtrennen“) auf jeder Nachtstrecke alles messen, nicht nur Gebäude: Publikum, Fassaden, Dächer, Bäume, Wiese, Banden, Boxen, Brücken. Werkzeug `tools/pruefen/nachthell.py`; Negativbeispiel: National Gallery und Publikum in Singapur. Singapur [x], Las Vegas [x], Bahrain [x], Jeddah [x], Katar [x], Abu Dhabi (Dämmerung) [x]
- [x] (26.12. abgehakt, Entscheidung je Strecke in P5) BEWEGT (Nutzer 24.12.2026: „z. B. bei der Marina Lichtscheinwerfer animiert, Riesenrad soll sich drehen usw., und das bei jeder Strecke wo es Sinn macht“): bewegte Umgebung, nur was es dort wirklich gibt, ein gemeinsamer Baustein, fast ohne Kosten. Liste je Strecke:
  - [x] (Nutzer 24.12.2026: „auch die Animationen auf alle Strecken übertragen, auch die bereits fertigen checken“) alle 25 Strecken einzeln durchgehen und hier abhaken, fertige zuerst
  - [x] Singapur: Lichtstrahlen am Marina Bay Sands (Lichtschau), Riesenrad Singapore Flyer dreht (am Bild zu zwei Zeiten geprüft 24.12.)
  - [x] (25.12. am Bild geprüft) Suzuka: Riesenrad dreht · Las Vegas: High Roller dreht, Bellagio-Brunnen tanzen (Sphere unverändert) · Interlagos und Silverstone: Fahnen wehen · Melbourne: neun Jollen segeln · Bahrain: Fahne auf dem Turm weht
  - [x] (siehe P5) Baku: Flame Towers (Flammenbild wechselt), Riesenrad · Bahrain, Jeddah, Katar, Abu Dhabi: Scheinwerfer und Fontäne prüfen
  - [~] Montréal: Riesenräder liegen außer Sicht, entfällt · Monaco, Jeddah: Boote schaukeln im Hafen (Bewegung klein, am Bild nicht eindeutig) · Miami: Boote stehen in echt still · Baku: Rad und Fahne aus dem Auto nicht zu sehen · übrige: Fahnen, Hubschrauber; vorher prüfen, was es schon gibt
- [x] WEISS (Nutzer 24.12.2026: „übernehme bei allen Strecken den richtigen Weißabgleich bei den Strecken und Lichtern“): Fahrbahn, weiße Linien und Lampen ohne Farbstich, gemessen mit `tools/pruefen/weiss.py`, Vergleich mit Foto derselben Tageszeit; 24 Strecken gemessen und neutral (25.12.; Singapur war nach dem Umbau der Lichtflecken wieder blau, am 25.12. behoben; danach alle Nachtstrecken neu gemessen, Katar ebenfalls korrigiert), Spielberg nur gemeldet (Rot 7 unter Grün, abgenommen)
- [x] LAMPEN (Nutzer 24.12.2026: „Sind die nur viereckige Sprites?“): `strahlerMat` mit Linsen und Reflektorrand, `lampenFeld` statt gemalter Tafel. Singapur, Las Vegas, Bahrain, Jeddah, Katar am Bild geprüft; Abu Dhabi Rest YK12
- [x] Leuchtballons der Sky Suites Singapur nach Foto (Nutzer 24.12.2026: „Was sind die?“)
- [x] SG-Licht (Nutzer 24.12.2026: „Singapur sieht noch zu hell aus, die Beleuchtung passt noch nicht ganz“): Helligkeit von Publikum, Fassaden, Asphalt, Bäumen an Nachtfotos messen und anpassen, erst danach Kritiker Nutzer markiert 24.12.: National Gallery m 2480, Publikum m 3380 und Kurve 17 zu hell; Soll laut Fotos: Publikum 26 bis 77, Bahn 120 bis 180, Fassaden dunkler als die Bahn
- [x] Monaco: vorerst fertig (Stand Spielberg, 24.12.); Reste in `KRITIK-MONACO.md`
- [x] Singapur: vorerst fertig (Stand Spielberg, 24.12.); Reste in `KRITIK-SINGAPUR.md`
- [x] Abu Dhabi: vorerst fertig (Stand Spielberg, 25.12.); Reste in `KRITIK-ABUDHABI.md`
- [x] Las Vegas: vorerst fertig (Stand Spielberg, 25.12.); Reste in `KRITIK-LASVEGAS.md`
- [x] Nordschleife: vorerst fertig (Stand Spielberg, 25.12.); Reste in `KRITIK-NORDSCHLEIFE.md`
- [x] Bahrain: vorerst fertig (Stand Spielberg, 25.12.); Reste in `KRITIK-BAHRAIN.md`
- [x] Jeddah: vorerst fertig (Stand Spielberg, 25.12.); Reste in `KRITIK-JEDDAH.md`
- [x] Katar: vorerst fertig (Stand Spielberg, 25.12.); Reste in `KRITIK-KATAR.md`
- [x] Miami: vorerst fertig (Stand Spielberg, 26.12.); Reste in `KRITIK-MIAMI.md`
- [x] Mexiko: vorerst fertig (Stand Spielberg, 26.12.); Reste in `KRITIK-MEXIKO.md`; Baseball-Stadion: Nutzer 26.12. „ja“, kommt wieder hinein
- [x] Austin: vorerst fertig (Stand Spielberg, 26.12.); Reste in `KRITIK-AUSTIN.md`
- [x] Madrid: vorerst fertig (Stand Spielberg, 26.12.); Reste in `KRITIK-MADRID.md`

## Aus der To-do-Liste im Vault (gelesen 23.12.2026)
Vor der nächsten Testversion in der Cloud prüfbar:
- [~] (26.12.: Gegner beim Aufstellen nicht mehr doppelt gezeichnet, Barcelona 1,47 auf 1,02 Mio. Dreiecke; Schatten des eigenen Autos vereinfacht, 42.000 bis 80.000 Dreiecke weniger; Bildrate am Handy offen) V1 Spa: Ruckler am Startgitter mit 22 Autos (26.12. gemessen: 703 Aufrufe, 3,7 Mio. Dreiecke, `main` 668 und 3,4; fast alles sind die Autos samt Schatten, also dort sparen; Zeichenaufrufe messen, Millisekunden nur am Handy)
- [x] V2 Gischt in Cockpit- und TV-Kamera, Nachtstrecken mit Regen ansehen (25.12.: Spielberg am Tag, Singapur bei Nacht)
- [x] V3 Monza: erste Schikane wie im Original (24.12., Luftbild und Foto)
- [~] V4 (26.12.: Abu Dhabi m 1335 bis 1400 am Bild sauber; Monaco: Skriptspeicher 282 auf 70 MB gesenkt, wahrscheinliche Ursache des Absturzes; Test am Handy offen)

Nur der Nutzer kann es am Handy prüfen: Bildrate, Regen, Klassiker, Teamleiste, neue Strecken (Einzelheiten in der Vault-Liste).
