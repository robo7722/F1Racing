# Arbeitsstand (wird nach jedem Teilschritt aktualisiert)

**Nach einem Komprimieren zuerst lesen:** `UEBERSICHT.md` (Status je Strecke und Thema), diese Datei, dann `OFFENE-PUNKTE.md`, `CHAT-NOTIZEN.md`, `WAHRZEICHEN.md`.

## Aufgabentafel (wer macht was, nach jedem Schritt nachführen)
| Wer | Aufgabe | Stand |
|---|---|---|
| Hauptsitzung | Ungarn nach dem Umbau 2025: neue Boxen, neue Haupttribüne, Kies/Asphalt, Farben | läuft seit 23.12. 22:15 UTC |
| Bot (Branch `grafik-funde`) | mittlere Funde Monza, dann Zandvoort, dann Spa | läuft seit 23.12. 22:20 UTC |
| danach Kritiker | Ungarn Runde 1 | wartet |
| danach Bot | `wahrzeichen-C` übernehmen (Silverstone, Shanghai, Montreal, Suzuka, Melbourne, Interlagos) | wartet |
| danach Hauptsitzung | Silverstone, dann die übrigen | wartet |

## Ungarn, Schritt für Schritt (abhaken, sobald gebaut UND am Bild geprüft)
- [x] U0 Fotos, Luftbild (alle Kurven), Fotos vom Umbau 2025 gesichtet
- [~] (gebaut; offen: jede Auslauf- und Kiesfläche einzeln vergrößert ansehen, grüner Streifen hinter den Randsteinen entscheiden) U1 Boden: Kies nur an zwei Stellen, heller Asphaltauslauf außen, Wiese innen, grüner Streifen hinter Randsteinen, Gras bis zur Linie samt Säumen
- [~] (Wände blau, dunkle Felder und Türkis gebaut; offen: Schrift Kurve 1, rote Enden, Reifenstapel) U2 Farben: Reifenstapel und Schutzwände blau, Enden rot; dunkle Asphaltfelder, Schrift HUNGARORING in Kurve 1
- [ ] U3 Boxengebäude neu (Foto 2025)
- [ ] U4 Haupttribüne neu (Foto 2025)
- [ ] U5 alter runder Turm: am Luftbild prüfen, sonst weg
- [ ] U6 fünf Brücken über die Strecke
- [ ] U7 übrige Tribünen: Sockel, Sitzfarben (blau, einzelne rotbraun), Hang
- [ ] U8 Umgebung: Waldhügel statt kahler Hänge, Dreieckspitze bei 3/4 der Runde
- [ ] U9 Selbstprüfliste, `klippd.js` und `klippf.js`, gemeldete Stellen ansehen, `FEHLER_SEITE []`
- [ ] U10 Kritiker einmal (Bot muss fertig sein), A-Funde beheben
- [ ] U11 Bilder an den Nutzer, KRITIK-UNGARN, KRITIK-OFFEN, UEBERSICHT, LEARNINGS, Vault

### Nachholliste (Nutzer 23.12.2026, 23:10: „was hast du noch ignoriert“)
- [ ] N1 `sicht.js` lief in der Cloud vor keiner Strecke: ab Ungarn vor dem Bauen, Ergebnis hier eintragen
- [ ] N2 `crowdEinzeln` gibt es nur in Spielberg: seitlich sichtbare Tribünen in Barcelona, Spa, Zandvoort, Monza, Ungarn umstellen (gemeinsam in `buildStand`)
- [ ] N3 `klippf.js` Zandvoort nachholen
- [ ] N4 Dreiecke und Zeichenaufrufe des Hintergrundbewuchses je Strecke vorher/nachher messen (Millisekunden in der Cloud wertlos)
- [ ] N5 nach der Glättung der Bodenstreifen (alle Strecken) alle 25 Strecken laden, Kurven im Gefälle in Spielberg, Spa, Barcelona, Monza ansehen
- [x] N6 Learnings vor jeder Etappe: jetzt über `@docs/LEARNINGS.md` in `CLAUDE.md` fest eingebunden, Vault gleicher Stand
- [x] N7 Chat-Notizen vom 23.12. nachgetragen

**Messwerte Ungarn (Luftbild 2025, Ursprung 47.58026 N, 19.245888 O, x Osten, z Süden):**
- Fahrtrichtung Nordwest; Boxen rechts, Haupttribüne links. Boxengebäude rund s -310 bis +10, etwa 27 m tief, Front etwa 25 m von der Mittellinie.
- Dach Haupttribüne: Ecken (206,178) (184,206) (-28,40) (-6,11), 272 x 35 m, weiß, zwei Reihen Solarfelder, hinten Stahlstreben.
- Boxenfoto: Erdgeschoss anthrazit mit braunen Torstürzen und Nummern, weißes Terrassenband mit Glasbrüstung, zwei Glasgeschosse, Lamellen, weit auskragendes helles Dach, dunkelrotes Feld mit weißem Schriftzug. Tribüne: weißes Dach, rote Sitze unten, graue oben, schräge graue Stützen, weiße Mauer mit Zaun davor.
- Reifenwände an den Kurvenaußenseiten blau, Endstücke rot. Türkisgrüne Fläche außen in Kurve 5 (340,-905), 11 (800,-140), 12 (530,185) und an der Schikane innen (563,-725).
- Dunkle Asphaltfelder: Kurve 1 mit Schrift (-285,-235), Kurve 2 Bogen (190,-90), Kurve 4 (350,-740), Kurve 8 (612,-500), Kurve 9 (750,-475), vor Kurve 12 (485,160).
- Fotos vom Umbau: planetf1.com und f1i.com (nur zum Vergleich, nicht ins Repo).

## Stand Cloud-Sitzung (23.12.2026, Branch `grafik-modelle`, nichts auf `main`)
- **Barcelona:** fertig umgebaut, Kritiker R12 durchgefallen, A-Funde behoben, nicht erneut geprüft.
- **Spa:** Runde 8 durchgefallen (6 A), alle sechs überarbeitet (`59a2813`), B7 bis B12 offen. Davor: alle Funde bis Runde 7 umgebaut (Fahrerlager, langer weißer Bau, Schieferhang unter dem offenen Rang, Betonsockel, Boxenausfahrt mit Wiese, Lacklinien glatt, grünes Band direkt vor der Tribüne). Klipp-Prüfung: 35 Meldungen, an den Stellen aus Fahrersicht bisher nichts sichtbar. Kritiker läuft.
- **Zandvoort:** vom Bot umgebaut und übernommen (Höhen aus Laserscan, Fahrbahn 2,65 bis 11,2 m, höchstens 7,2 % Steigung: Fahrgefühl kann sich leicht ändern). Kritiker Runde 3 durchgefallen (5 A), alle fünf überarbeitet, siehe `KRITIK-ZANDVOORT.md`; offen B6 bis B10. Erneute Prüfung steht aus.
- **Monza:** umgebaut, Kritiker R1 durchgefallen (6 A), alle überarbeitet, siehe `KRITIK-MONZA.md`; B7 bis B11 offen.
- **Ladeprüfung (`ladetest.js`, 23.12. abends):** alle 25 Strecken laden ohne Fehler. Die ersten Strecken der Liste (Zandvoort, Barcelona, Spa, Spielberg u. a.) liefen teils vor den letzten gemeinsamen Änderungen an Bäumen und Brückenschrift; beim nächsten Gesamtlauf mitprüfen. Davor: alle 25 Strecken am Endstand Barcelona ohne Fehler. Nach Spa/Zandvoort noch zu wiederholen (ZWALL-Sockel, `lam`, Bäume, `buildStand`, Zuschauer, Boxengebäude geändert).
- **Danach:** Ungarn, dann die übrigen; Branches wahrzeichen-A und -C übernehmen. Wochenverbrauch beim Nutzer erfragen (zuletzt 24 %, 23.12. 22:10 UTC; Nutzer: „arbeite weiter ohne ständig zu stoppen“), ab etwa 40 % keine neue Strecke, bei 50 % Halt.

## Gerade in Arbeit (22.12.2026, abends)
- Landschaft natürlich machen mit echtem Relief (`relief.json`, `fernRelief()`, `nahDem()`, `nahPassend()` gleicht das Raster großräumig an die Fahrbahn an). Angesehen und gut: rbr, bcn, bra, hun, zan, monza, sil, mad, suz, mex. Offen: Spa (Streckenprofil weicht stellenweise 34,7 m vom Höhenmodell ab, Messung `profvgl.js`), Austin mit neuem Boden ansehen, Montreal ansehen; Baku, Las Vegas, Melbourne ohne Kartendatei.
- Trockenes Gras in Weltkoordinaten statt eingebrannter Flecken (`TH.dryGrass` = Anteil 0–1), kein Karomuster mehr.
- Laub und Kiefern: `tools/baum/feiner.py` setzt aus den eigenen Aufnahmen feinere Büschel zusammen (Originale: Commit vor „Laub und Kiefern“).
- Yas-Hotel: Luftbild (`python tools/gelaende/luftbild.py yas 60 215 160 19`, in Spielkoordinaten eingepasst) zeigt einen T-förmigen Grundriss: Hafenflügel 144 m quer zur Strecke, Hauptbau westlich. Komplett danach neu gebaut (Tabellen `HA_`, `HB_` = Hüllen, `UA`, `UB`, `US` = Baukörper und Sockel, `OEF` = ovale Dachöffnungen mit Pool, `marinaP` = echte Kaikante). Bilder prüfen (naht.js: e0–e9, e8 = von oben), dann Kritiker. Fotos: Scratchpad/kritik_foto_yas. Offen: Bootsstege, Wasser zu glatt.
- Yas-Hotel: Kritiker Runde 4 (20:53) nur noch 2 örtliche A-Funde (Spalt am Hüllenübergang, Stützen), beide behoben, Runde 5 nötig (naht.js e0–e10). B offen: Netz an den Spitzen fächerförmig, Stümpfe der Geschossbänder, spitzes Ende des Vordachs, Sockelfugen, gezackte helle Streifen im Pflaster.
- Tribünenabgleich fertig: yas, rbr, spa, hun (21 echte), bcn (G und N gebogen), zan und monza passen. Werkzeuge: `grund.sh`, `luftbild.py` (richtet sich an der OSM-Rennstrecke aus). `STAND_KARTE`: [x, z, Winkel, Länge, Tiefe, Art 1 offen / 2 rotes Dach].
- Zandvoort: Dünen nach OSM und Luftbild (`relief.json` → `flaechen`, `flaechenLaden`, Maske im Boden-Shader `groundVar(..., fl)`, Teiche, Buschwerk). Verfahren auch für andere Strecken nutzbar (`tools/gelaende/wasser.py`).
- Kritik Nürburg (docs/KRITIK-NUERBURG.md) → Bot D (wzD, Branch wahrzeichen-D). Kritik Las Vegas (docs/KRITIK-VEGAS.md) → Bot E (wzE, Branch wahrzeichen-E). A, B, C laufen noch. Probe-Zusammenführung: A, B ohne Konflikt, C eine Stelle.
- **ElevenLabs läuft wieder (22.12. 21:24).** Angekommen und unter textures/ abgelegt: wz_mc, wz_nacht, wz_sgp, wz_baku, wz_vegas (je 82 Credits Listenpreis, Originale als PNG im Scratchpad/el). Einbau durch die Bots: A = mc, sgp, baku, nacht; E = vegas, nacht. Danach jedes betroffene Bauwerk neu rendern und Kritiker. Alte Bestellungen mit Fluss-Nummer tZOP7Ehg6tgewoQphfCV.
- **Fassadenblätter komplett (22.12. 21:38):** textures/wz_{mc,sgp,baku,nacht,vegas,sil_wing,bhr,jed,qat,mia,cota,mex,mad,chn,mtl,suz,mel,bra}.jpg, 18 Stück zu 82 Credits Listenpreis; gemessen nach den ersten fünf: 410 Credits (kein Rabatt sichtbar). Hinweise zu verzerrten Feldern stehen in den Nachrichten an die Bots: mia 3, mex 3, suz 1 und suz 3 nicht als Ganzes verwenden.
- **Laden je Strecke:** `wzLaden(key)`; ein Blatt muss in WZ_BILD bei jeder Strecke stehen, die es nutzt. `__build` ist jetzt async (Skripte: await).
- **Nachtfassaden:** FAC_NACHT im Stadt-Shader (Glastürme bei TH.night). Noch ansehen: sgp, jed, vegas.
- **Prüfskript** `tex.js`: listet je Strecke, welche Flächen gezeichnet (GEZ) oder einfarbig sind, nach Quadratmetern.
- **Zandvoort:** Boxengebäude an der Zielgeraden fehlt (Luftbild: 70 bis 290 m vor Start/Ziel, rechts), Ursache wird gemessen (`boxd.js`).
- **Testläufe:** run.sh hat eine faire Warteschlange (Ordner warte/), Läufe des Hauptbaums zuerst, zwei Plätze (drei waren zu viel für den Speicher).
- **Testbrowser:** Aufräumen läuft jetzt vor der Freigabe des Platzes (vorher im Hintergrund: ließ Browser hängen und beendete vermutlich Läufe am selben Port, daher die stillen Abbrüche). `waisen.ps1` schließt nur Testbrowser ohne laufendes probe.py; bei wenig freiem Speicher aufrufen.
- **Teiche:** Ufer entsteht jetzt aus dem Gelände (F.mulde in surfH, Wasserfläche reicht 13 m unter die Böschung); Suzuka-Seen hängen am selben Block. Zandvoort danach erneut ansehen.
- **Zusammenführung 22.12. 21:25:** Zwischenstände der Bots A, B, C sind in grafik-modelle (Marke `vor-zusammenfuehrung` davor). Spätere Commits der Bots einfach erneut mergen. D (Nürburg) und E (Las Vegas) folgen. Durchlauf `umf.js` über alle Strecken läuft; Ausgabe: [Häuser, {clip, bld-Überlappungen}, ...].
- **Fahrerlager** (`window.__lager` = [Lastzüge, Teamgebäude]): in Spa angesehen, gut. Steht nur auf Flächen, die die Bodenkarte als befestigt kennt.
- Echte Gebäude (`umfeld.json`) jetzt für alle außer bra, mel, sgp, baku, mc, vegas (dort eigene OSM-Bauten der Bots prüfen); Generator beginnt erst hinter dem äußersten Kartenhaus (`r`).
- **Bodenkarten** (`tools/gelaende/boden.py <strecke>` → Scratchpad/osm/boden_*.png, `boden_packen.py` → `boden.bin`): lernt aus OSM-Flächen die Farben des Luftbilds; Schotter, Wald, befestigt im Boden-Shader (`flaechenLaden(D, K)`), Bäume nur im echten Wald. Im Spiel angesehen: hun (sehr gut). Karten fertig: bcn hun monza rbr spa zan sil, übrige laufen. Danach packen und je Strecke ansehen.
- Umgebung wie in echt: Zweckbauten statt Wohnhäusern auf dem Streckengelände; `umfeld.json` jetzt auch yas, mad (Flachdach-Stil). Generator nahe der Strecke aus, sobald eine Strecke in `umfeld.json` steht. Offen: mia jed bhr qat mel sgp baku mex bra chn suz sil cota mtl (nach dem Zusammenführen).
- Höchstens 2 Browserläufe gleichzeitig (Arbeitsspeicher knapp). ElevenLabs-Wächter läuft im Hintergrund.
- **Yas-Hotel: Kritiker Runde 6 BESTANDEN (22.12. 21:15).** Offene B: Netz an den Spitzen fächerförmig, Stümpfe der Geschossbänder an der Röhre, spitzes Ende von Vordach/Terrasse, Sockelfugen, helle Zacken im Pflaster, Wege im Umfeld ohne Anschluss; Flimmern in Bewegung ungeprüft. Vergleichsbild an den Nutzer geschickt (Scratchpad/yas_vergleich.jpg).
- `luftbild.py` für ALLE Wahrzeichen nutzen: zeigt Fehler im Grundriss, die auf Fotos nicht auffallen (die drei Bots wissen Bescheid).
- Monaco: ferne Berge mit Fels/Macchia aus Fototexturen (`bergHook` auf `mcMountains`) fertig. Offen: Felsblock vor der Rascasse grob gekachelt.
- ElevenLabs: offizielle Störung seit 22.12. 15:44 Uhr (Bild, Flows, MCP nicht verfügbar). Vor einer Bestellung Status prüfen: `curl -s https://status.elevenlabs.io/api/v2/summary.json`. Yas-Glas kam an; Monaco, Hochhäuser, Singapur, Baku, Las Vegas, Banden fehlen (Texte: `tools/texturen/bestellungen.json`).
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

## Stand 22:49
- Hangtribünen: Spielberg fertig, Ungarn/Barcelona umgebaut, Spa neu (Endurance-Boxen, Boden nach Luftbild), Liste `docs/TRIBUENEN-HANG.md`.
- Neue Regel des Nutzers: Banden, Reifenstapel, Absperrungen ohne Stufen. Reifenstapel/Kunststoffblöcke werden geschert, `window.__bandenStufe` misst (hang.js); Bots sind informiert.
- Läuft: Messung aller Strecken, Barcelona „weißer Block“ (wer.js).

## Stand 23:07
- Spielberg Runde 2 beim Kritiker durchgefallen, danach gebaut: Glasbau Haupttribüne, Bäume nach Bodenkarte, Hangränge ohne Mauer, Wege Asphalt, Inseln unregelmäßig (Render läuft).
- Spa: Fahrerlager aus Luftbild, Kartbahn, grüne Farbfläche. Barcelona: Lackflächen, Hallen, nur Haupttribüne überdacht. Ungarn/Barcelona: Boxendächer mit Technik, Solarfelder.
- Neue Werkzeuge: zelte.py, wer.js, BODEN_KORR, MALFL, ZELTE, dachTechnik.
- Bots B, C, D, E zusammengeführt bis hier.

## Stand 23:18
- Läuft: `bnbsrpdy9` (stelle.js spa, rbr), `bekvel35f` (Ungarn-Tribünen, danach umf.js Schwebeprüfung hun rbr spa bcn), `bchmifgo2` (hang.js mex, yas).
- Danach: Bilder ansehen, Schwebeprüfung auswerten, Kritiker Spa Runde 5, Spielberg Runde 4, Ungarn und Barcelona neu; Streckenmeter der Kartbahn Spa finden (Ort −430/270) und ansehen; Banden der übrigen Strecken messen.
- Warteschlange ohne Vorrang (Bot C verhungerte). pruef.sh prüft jetzt auch Zugriffe vor der Anlage.

## Stand 23:26
- Bot E (Las Vegas) fertig und übernommen (LAS-VEGAS.md), Kritiker Runde 2 läuft. Himmel zu violett, Boden zu schwarz fällt schon mir auf.
- Ungarn: Tribünen ohne Stufe und in einer Flucht angesehen.

## Stand 23:36: Limit erreicht, Neustart 1:20 Uhr
- Wecker: CronCreate 1:20 Uhr (einmalig) und stündlich 2:41 bis morgens. Auftrag: durcharbeiten, bis alles fertig ist; `main` nur mit Go.
- Zuletzt gebaut, noch NICHT im Bild gesehen: Dschidda Nachtfarben, Las Vegas Umgebungslicht, Barcelona Haupttribüne und Anzeigeturm (Lauf b79nn6e7u, st0–st4), Spielberg Grashang/Asphalt/Wege (bg027en6u), graue Boxendächer, Kommandostände, Baumüberblendung (alle Strecken).
- Läufe prüfen: bekvel35f (umf.js hun rbr spa bcn), busarvkyd (hang.js vegas mc sgp baku), bg027en6u (rbr, danach umf zan monza), b79nn6e7u (bcn).
- Bots A–E: nach dem Limit mit SendMessage fortsetzen (IDs in der Zusammenfassung/CHAT-NOTIZEN), Zwischenstände mergen.
- Danach: Nachtfotos in tools/vorlagen/nacht (Singapur, Bahrain, Katar, Abu Dhabi) mit Spielbildern vergleichen; Bahrain fährt bei Nacht (Foto 28.02.2024, 20:42), im Spiel Dämmerung prüfen; Kritiker Spa 5, Spielberg 4, Barcelona 2, Ungarn 1; Monaco; Cockpit/Hände; Klippen, Löcher, Leistung.
- Bot-IDs: A ad0792b0fb2b2d3a0, B a6a4392f546978874, C a1f4bb708406d86c4, D a17cb5b61c3ee9634, E a3e82b8b0132d9d7d.

## Stand 01:33 (nach dem Limit)
- Alle fünf Bots laufen wieder. Neu von mir: Monza (Tribuna Centrale mit Rundturm, Boxengebäude mit geneigter Glasfront), Barcelona (Kontrollturm, Anzeigeturm gedreht), Zandvoort (nur Haupttribüne mit Dach), Abu Dhabi Abendstimmung nach Foto, neue Hände, Spa-Boxengebäude, Stirnböschungen an Hangtribünen, Fernwald mit Struktur.
- Läufe: b7v14xc6y (yas, rbr), b8fffzfez (spa, dann hd.js = Hände nah), bfywj0niq (hd.js mit alter Hand).
- Fotovorlagen: tools/vorlagen/{nacht,zan,monza,bcn,rbr,spa}.

## Nacht 23.12., Stand 01:57
- Eingebaut, Bilder stehen noch aus: Spa (Boxenausfahrt mit Rasen/Leitplanke/Zaun dahinter, Zeltdach, Felsböschung, Asphaltplatz mit Kieskurve, Fachwerkhaus, Baumgürtel), Spielberg (Mittelbau neu, Dach bis an den Mittelbau, Böschung hinten, Bergwald), Zandvoort (Bodenkarte Dünen, tools/gelaende/zan_duenen.py), Barcelona Runde 2 (offene Lackausläufe, Betonmauern, Terrassen), Abu Dhabi (Abendhimmel TH.abend, Licht gedämpft).
- Angesehen: Dschidda Nacht, Monza Zielgerade, Spielberg Hangtribüne.
- Kritiker: Spa Runde 5 und Spielberg Runde 4 durchgefallen (Funde in docs/KRITIK-*.md); Höhenstufen in beiden bestanden.
- Danach: neue Hände ansehen, Spa Runde 6, Spielberg Runde 5, Barcelona Runde 3, Zandvoort und Abu Dhabi zum ersten Mal zum Kritiker.
- 02:07: Handschuhe angesehen (Rückenfeld, Nähte, Falten): gut. Spielberg Mittelbau, Dachanschluss, Böschung, Bergwald angesehen: gut; danach Gras/heller Auslauf/türkise Streifen/Leitplanke Kurve 1/Zweckbau eingebaut (noch ansehen). Zandvoort Bodenkarte zweite Fassung (weniger Sand, noch ansehen). Las Vegas Runde 3 durchgefallen, Bot E arbeitet daran (docs/KRITIK-VEGAS-3.md). Spa-Ladefehler behoben, Lauf ausstehend.
- 02:08: Reliefbild Nürburg über ElevenLabs erzeugt (61 Credits gemessen, 119.450 frei), liegt bei Bot D. Spa-Bemalung geschwungen neu gebaut (noch ansehen).
- 02:35: Las Vegas Runde 3 von Bot E übernommen (ff16025), Kritiker Runde 4 läuft. Barcelona Runde 3: 13 von 19 Bereichen bestanden; Spa Runde 6: 7 A-Funde. Seitdem gebaut, noch NICHT angesehen: Spa Anschluss offene/überdachte Ränge ohne Versatz + Felsböschung, kleine Tribüne mit 5 Giebeln, mehr Fichten; Randsteinfelder 1,4 m (alle Strecken); Barcelona Glasband/Rippenwand, Boxengassen-Schichten, sattes Gras; Zandvoort grüner Randstreifen; Abu Dhabi gestreifte Ausläufe.
- Spielberg Gras nach Kurve 1, Zandvoort Dünen und Gebüsch, Abu Dhabi Himmel/Strahler/Horizont angesehen: gut.
- Offen Spa: Asphaltinseln rechts der Geraden (Abfrage schicht.js läuft), Boxengebäude hinten, Fahrerlager-Ebenen, Waldhügel, Boxenmauer, Reifenstapel hinter dem Raidillon.
- 02:38: Spa Anschluss der Ränge bündig, Randsteinfelder und Giebeldach angesehen: gut. Abu Dhabi angesehen (Streifen, Strahler): gut, Kritiker Runde 1 läuft. Las Vegas Runde 4 durchgefallen, Bot E arbeitet an docs/KRITIK-VEGAS-4.md.
- 03:00: angesehen und gut: Spielberg (Fichten, Fernwald, Wege, Gras nach Kurve 1), Spa (Ränge bündig, Platz, Leitplanke, Randsteine), Zandvoort (Gerüsttribünen, weiche Gummispur, Startbrücke), Barcelona (Glasband, Boxengasse), Autos in Monza (Lack, Reifen), Rennhandschuhe.
- Gebaut, noch ansehen: Zandvoort Kies nur außen, Spa rote Farbfelder, Barcelona Gras. Kritiker: Zandvoort Runde 1, Spielberg Runde 5, Abu Dhabi Runde 1, Las Vegas Runde 4, Spa Runde 6, Barcelona Runde 3 – alle noch mit A-Funden (docs/KRITIK-*.md).
- Abschlussprüfungen gestartet: Schwebeprüfung suz sil mel mtl, Bandenstufen chn mia bhr jed qat.
- 03:10: Nordschleife von Bot D übernommen (0bd7d81: Gelände aus amtlichem Laserscan, Burg, Ort, Kaiser-Wilhelm-Turm, Hotel, 107.000 Tafelbäume); neben den Fotos gut, Kritiker Runde 3 läuft. s1 liegt 153.000 Dreiecke über vorher -> Bot D entlastet und misst danach alle Strecken alt/neu (docs/LEISTUNG-VERGLEICH.md). Quellenhinweis „© GeoBasis-DE / LVermGeoRP 2026, dl-de/by-2-0“ behalten.
- 03:13: ElevenLabs gemessen: Bruchstein Nordschleife 61 Credits; Kontostand 2.373 von 121.659 verbraucht. Zwischen den beiden Bildern sind weitere 103 Credits abgegangen, die nach den Protokollen von keinem Bot dieser Sitzung stammen (BERICHTIGT 23.12.: es war Bot E mit zwei Bildern für Las Vegas, wz_vegas_laden und wz_vegas_leute; seine gemessenen 164 enthalten die 61 für den Bruchstein, also 103).

## NUTZUNGSLIMIT ERREICHT (23.12. 03:38) – hier weitermachen
1. Bilder ansehen, die fertig sind oder noch laufen (Scratchpad/neu/<strecke>): bcn_st0–4 (Gras an der Zielgeraden nach Bodenkarten-Korrektur), zan_st0–3 (lückenlose Blöcke, auslaufende Reifenstapel, graubraunes Gebüsch), spa (Keil am Anschluss, rote Farbfelder), nos (neuer Bruchstein wz_nos_stein).
2. hang.js auswerten: bhr jed qat nos, dazu zan spa nach dem Auslaufen der Stapelenden. Gemessen 0 m: chn, mia und alle früheren.
3. Danach Kritiker: Barcelona Runde 4, Zandvoort Runde 3, Spa Runde 7, Spielberg Runde 6. Funde stehen in docs/KRITIK-*.md.
4. Bots: Stände mit mb.sh holen (A mc/sgp/baku, B Golf + Abu Dhabi Umgebung, C Übersee, D Nordschleife + Leistungsvergleich docs/LEISTUNG-VERGLEICH.md, E Las Vegas Runde 4).
5. Offen: Monaco Gesamteindruck, Klipp-Prüfung und Bodenlöcher je Strecke, Leistung, Zusammenführen von origin/main, Version und sw.js, Vault-Notiz, Vorher/Nachher-Bilder, Freigabefrage. Nichts auf main ohne Go.
- 23.12. 06:22: Fortgesetzt. Bandenstufen 0 m gemessen: bhr, qat, nos (keine Reifenreihe), jed (keine), zan und spa auch nach dem Auslaufen der Stapelenden. Barcelona Gras und Zandvoort Blöcke angesehen: gut. A, D, E nach Durchsicht übernommen (s1 Nordschleife 1,23 Mio. Dreiecke/342 Aufrufe laut Bot D).
- 06:31: Spa Runde 7 umgebaut und angesehen (Boxenmauer, dunkle Boxenhäuser, Werbebrücke, gewölbte Dächer): sehr nah am Foto. Barcelona Runde 4 umgebaut, Kontrollturm/Wald/Stahlbogen angesehen: gut; Boxengassen-Bahnen, Gerüsttribünen, Fernberge noch ansehen. Offen Spa: Fahrerlager-Ebenen, Erdkeile, Platz rechts beleben, Reifenstapel Raidillon, Waldrücken.
- 06:48: Las Vegas von Bot E übernommen (2329084), alle zwölf Funde aus Runde 4 bearbeitet, Kritiker Runde 5 mit eigenen Originalfotos. Startbrücke: Flimmern zwischen Balken, Planen und Pfosten beseitigt.
- 06:54: Abu Dhabi von Bot B übernommen (9c81c25): Bodenkarte Wüstenstrecken, Hafen, Hafenhäuser, Boxen-Zeltdach, Horizont; Kritiker Runde 2 läuft. ACHTUNG Fahrverhalten: befestigte Flächen neben der Strecke zählen in yas, bhr, jed, qat jetzt als Auslauf statt Gras (noch nicht testgefahren, Bot B prüft). LEISTUNG: Austin 0,73 -> 1,54 Mio. und Mexiko 1,86 -> 2,49 Mio. Dreiecke, Bot B senkt.
- Monza und Ungarn bei Bot E, Monaco bei Bot A, Übersee bei Bot C, Leistungsvergleich bei Bot D.
- 07:03: Reifenstapel in drei Stufen (784/120/12 statt 1.168/12 Dreiecke je Element, aus dem Code gerechnet, noch nicht im Spiel gemessen; Wechsel bei 14 und 60 m) und Fernstufe für Parkautos (24 statt 176 ab 110 m). Feines Fernrelief für rbr und bcn drin, spa und hun laden. Prüfung trib.js läuft über alle Strecken (rbr: drei Tribünen schweben 3 bis 3,8 m).
- 07:13: Feines Fernrelief (288 x 31) in rbr, bcn, spa, hun, suz, bra, mex; offen: cota, mad, monza, mtl, sil, zan (Werkzeug: relief.py <key>:fein, dann relief_fein.py). Barcelona Bergketten angesehen: gut.
- Barcelona Kurve 10 nach Luftbild umgebaut (rotes Band außen; innen grün, schwarzer Asphalt, Sand, Mauer 21 m), Bild steht aus. Reifenstapel-Reihen unter 9 Elementen entfallen.
- Tribünenprüfung trib.js maß geneigte Tribünen falsch (Neigung und zusätzlicher Unterbau fehlten): berichtigt, frühere Werte für rbr und bcn sind ungültig, Wiederholung läuft. Echte Funde erst danach bewerten.
- Arbeitsspeicher war auf 0,5 GB gefallen (Testbrowser startete nicht), waisen.ps1 gab 2,3 GB frei: bei „Edge nicht erreichbar“ zuerst das laufen lassen.
- 07:27: NEU VOM NUTZER: höchstens drei Bots, Kritiker erst nach Behebung aller bekannten Funde, Ergebnisse sammeln (steht in CLAUDE.md). D und E sichern ihren Stand und hören auf; es bleiben A (Monaco, sgp, baku), B (Golf, mad, mex, cota und jetzt Leistung aller Strecken), C (Übersee, sil). Frei geworden: Monza, Ungarn (E) und Nordschleife-Reste (D), übernehme ich oder der nächste freie Bot.
- trib.js: rbr, spa, bcn, chn, mia, bhr keine schwebende Tribüne; bcn m 4132 in einer Fassung Boden 1,6 m in den Reihen, nachprüfen.
- 07:35: ALLE offenen Kritikerfunde stehen gesammelt in docs/KRITIK-OFFEN.md (Abhakliste, immer dort nachführen).
- 07:33: D und E fertig und übernommen (Monza: Zeitnahmetürme, Randsteine, Kies; Nordschleife: Straßensaum; beides nach dem Zusammenführen noch nicht im Spiel angesehen). Offenes: docs/MONZA-UNGARN.md, docs/KRITIK-NUERBURG.md. Leistung 4 von 25 Strecken gemessen, hoch +26 bis +71 %, Patch in docs/grafik/leistung-offen (nie gelaufen) an Bot B.
- Barcelona, Hinweise des Nutzers: Streben am Dachende, Haus hinter der Haupttribüne; geändert, Bilder laufen (bu7lajo1a, Kopien Scratchpad/bcn_st0-3).

## 23.12., Barcelona nach Runde 7
- Beide A-Funde behoben, Zweig wahrzeichen-B (Leistung) übernommen. Klipp-Prüfung Barcelona: 48 Funde (vorher 81), 2 davon „steckt in“, Stellen noch offen.
- Kritiker Runde 8 läuft (Mappe krit_bcn8 im Zwischenordner). Danach Spielberg.
- Offen aus Bot B: Klipp-Prüfung der übrigen Strecken nach dem Umbau, Abu Dhabi ungesehen (docs/ETAPPE-2-GOLF-AMERIKA.md).
- 23.12. 09:50: Wochenlimit bei 13 % (Woche begann 23.12. 03:00). Nutzer: Wochenlimit auf keinen Fall fürs Spiel aufbrauchen. Grenze 50 %, Regel in `CLAUDE.md`. KI-Server geprüft (Vault): kein Umzug, keine eigene Grafikkarte. Spielberg: Empfangsgebäude und Betriebshallen schwebten (Höhe doppelt addiert, `userData.fixed` fehlte), Sandflecken hinter Kurve 1 und am großen Kiesbett nach Luftbild ersetzt, Mauern dort weiter außen.

- 23.12. 10:33: Fahrertexturen, Autolack (Klarlack weich, weniger satt, Sichtcarbon, Fugen, Dreck nimmt mit Verschleiß zu), Reifen (glatt -> rau, Schrift matter), Halo im Cockpit unsichtbar vor dem Himmel, Spiegel mit Horizont. Angesehen in Spielberg: Ferrari, McLaren, Mercedes, F2. Offen: Kritiker, Nacht, Regen, Leistung alt/neu.

- 23.12. 10:59: Autos nach zwei Kritikerrunden überarbeitet (docs/KRITIK-Autos.md), Vergleichsbilder docs/bilder/autos_vorher_nachher_2312.jpg an den Nutzer geschickt. Barcelona R11 läuft (Mappe krit_bcn11). Woche 13 %.

- 23.12. 13:30: Spielberg R7 durchgefallen (4 A), alle vier überarbeitet, Kritiker R8 läuft (Mappe krit_rbr8). Danach Testversion vorbereiten und auf Go des Nutzers warten. Woche 15 %.

- 23.12. 14:00: R8-Funde (Mittelbau, Fichten, Tribünenende Kurve 1) überarbeitet; Frontflügelzacken waren nur die Testauflösung; Version 3.10 in index.html und sw.js. Erststart Spielberg lädt 65 MB. Nächster Schritt: Testversion hochladen, erst nach ausdrücklichem Go des Nutzers.

- 23.12.: Nutzer: Testversion erst, wenn ALLE Kriterien erfüllt sind. Offen: eigene statt Gratis-Texturen (acg_*, Poly Haven), Reifenmarkierung, Hände, Nasen-Schriftzug, Spielberg B/C, Kritiker Autos und Spielberg, Leistung nachmessen, Kart-Aufkleber ansehen. Alle übrigen 26 Strecken einmal geladen (Ergebnis Scratchpad/alle.txt).

- 23.12. (Nutzer): NUR die Testversion, nichts parallel: Spielberg, Autos, Cockpit, eigene Texturen, Kritiker, kurze Leistung. Andere Strecken erst nach dem Test des Nutzers, mit dessen Erkenntnissen. Ausnahme: Abstürze beim Laden. Keine APK nötig (Browser). Nordschleife zum Testen unter Extras freischalten (S.nos=true; Skript stelln.js), sonst startet Monza.

## 23.12.2026, 14:45
- Fertig: eigene Bodentexturen (`eigen_*`), Gratis-Texturen gelöscht; Fernberge Spielberg bewaldet (`fernBaeume`, 1 Zeichenaufruf, rund 11.000 Dreiecke, `FERN_WALD` für weitere Strecken); schwarzer Fleck und dunkle Fetzen im Gras (Nutzerfund, m 2600) behoben: verkehrt gewickelte Grasdreiecke werden in `groundVar` immer von oben beleuchtet, Sockel hinter der Begrenzung hat Grastextur.
- Läuft: Bot in `_bots/wzH` (Branch `haende`): Hände am Lenkrad, Nasen-Schriftzug, Sichtprüfung Kart, Showroom, Klassiker. Danach nach `grafik-modelle` übernehmen.
- Nutzer 14:25: zweiter Bot erlaubt, wo es Sinn ergibt, solange das Wochenlimit (50 %) im Blick bleibt. Messung 14:26: Woche 16 %, 5 Stunden 17 %.
- Nächstes: Restfunde Spielberg (Runde 8, B/C), Kritiker, Leistung, Durchtest, Bescheid.

## 23.12.2026, 15:00
- Nutzer: Außenschotter und Steine viel zu grob, Grasbüschel fehlen. Behoben: Grasrelief unter Asphalt/Kies der Bodenkarte aus, eigener Randbelag `eigen_rand`, Kies und Wiese feiner, Büschel auch auf offenen Wiesen (14.469 -> 28.503, Kosten praktisch gleich: 213 Aufrufe, 686.000 Dreiecke).
- Behoben aus Kritiker Runde 8: 4 (Mähbahnen, dezent), 7 (Verkleidung der Tribüne silbergrau in Feldern), 8 (Deckenuntersichten der Boxen hell), 10 (Randasphalt, Fetzen im Gras). Offen: 5, 6, 8 Balkone/Schmalseite, 9, 11, 12.
- klipp Spielberg: 5 Funde (4 Flimmern, 1 aus Fahrersicht unsichtbar).
- Nutzer 15:00: Reifen- und Bremsspuren auf die Ideallinie, nicht quer verteilt; gilt für alle Strecken. In Arbeit.
- Nutzer 15:00: alles laufend notieren, damit nach dem Komprimieren nichts verloren geht.
- Bot `haende`: Hände gesichert (0e2321a), Nasen-Schriftzug und Sichtprüfung laufen noch. Bilder vor dem Übernehmen selbst ansehen.
- 15:15 erledigt: Bremsspuren auf der Ideallinie (`BRE` = Anbremszonen, Paare im Radabstand aus der eigenen Fotospur, gemeinsamer Baustein für alle Strecken; Barcelonas Sonderlösung über die ganze Breite entfernt). Bilder Spielberg und Barcelona angesehen, keine Ladefehler.
- 15:20 erledigt: Fund 9 (Fichtenzweige ohne weiße Säume, `tools/textur/fichte_frei.py`), 11 (grüner Streifen läuft weich aus), Schattenkanten ohne Treppen, Randbelag neutral grau (Ursache: Asphalt der Bodenkarte war blaustichig, `fac` in `groundVar`), Learnings in `docs/LEARNINGS.md` und im Vault. Danach: Kritiker Runde 9 (Mappe krit_rbr9), Bot-Stand `haende` übernehmen, Leistung, Durchtest.

## 23.12.2026, 16:10: Spielberg nach Runde 9
- Commits a986f2f, 827a566 (Hände), 3698c81, aec3bd1 (Baumfotos, Bergwald), c699f08 (Baumfotos ab 28 m, Fahrbahn, Bremsspuren, Schatten), cdc68d6 (Mitteltribüne voll besetzt), 620baf5 (Schmutzsaum am Bandenfuß), danach Hangwiese grüner, Schattenkacheln laufen weich aus, Büschel lichten sich nach außen.
- Baumfotos `textures/wz_wald_*` (gebaut mit `tools/baum/waldbild.py`) sind der Baustein für alle Strecken.
- Nutzerfrage: Bäume drehen sich bereits zur Kamera; Zuschauer nicht (würden durch die Sitze ragen).
- Als Nächstes: Kritiker Spielberg Runde 10, Kritiker Autos, Leistung allein messen, Durchtest, Bescheid.

## 23.12.2026, 16:43: Weg zur Testversion
- Nutzer: Zuschauer der Mitteltribüne lagen flach -> jede Person einzeln (`crowdEinzeln`), aufrecht zur Kamera gedreht. Nutzer kritisiert außerdem, dass eine Tribüne zu lange gedauert hat: nur noch beheben, was beim Fahren auffällt, Rest aufschreiben.
- Spielberg Runde 10 (3 A): Rasen kurz gemäht wie Barcelona, Fototafel-Bäume bis 9 m heran (vorher ab 24 m grobe 3D-Äste), Höfe mit Sockel, Toren, Fensterläden, Hofbäumen; schwarze Schlitze im Hang m 2700 weg (Erdschürze).
- Autos (3 A): McLaren-Farbkante vor dem Cockpit gerade (`NASE_KANTE`). Frontflügel und Heckträger stecken im CAD-Modell, offen in KRITIK-Autos.
- Leistung Spielberg, allein gemessen am Surface, alt -> neu: Verfolger 7,8 -> 9,8 ms (197 -> 229 Aufrufe, 652.000 -> 739.000 Dreiecke), Cockpit 8,3 -> 12,1 ms (198 -> 232, 696.000 -> 856.000). Kein einzelner Verursacher (teuerste Gruppe Baumtafeln 0,6 bis 2,3 ms). Auf dem S26 nie gemessen.
- 16:55: Kritiker Runde 11: Werbetafel (Bäume hindurch) behoben, Graskante als Kleinigkeit eingestuft, kein weiterer Lauf. Rennen in Handygröße 892x412 durchgespielt (Menü, Showroom, Start, Fahrt), keine Fehler. Ladegröße Spielberg gemessen: 211 Dateien, 76,5 MB einschließlich Musik und Ton. Klipp-Prüfung 5 Stellen (vorher 9). Vergleichsbild `docs/bilder/spielberg_vorher_nachher_2312.jpg`. Nächster Schritt: Go des Nutzers zum Hochladen.
- 17:02: Nutzer: „lade hoch, ich teste“. Version 3.10 auf main (9c036f6), online bestätigt. Er testet nur Spielberg auf dem Handy. Weitere Strecken erst nach seiner Rückmeldung.
- Rückmeldung des Nutzers zu 3.10 (Spielberg, Handy): „Sieht schon mal sehr gut aus“, nach diesem Standard dürfen alle anderen Strecken eingebaut werden. Zu beheben: (1) schwarze Artefakte manchmal beim Boost, (2) Regen: schwarze Artefakte am Horizont und Artefakte in Kurve 1, beim Regen alles prüfen, (3) Rückspiegel noch deutlich unschärfer, (4) Laden dauert sehr lange; Frage: alles beim Update laden oder je Strecke bei Auswahl.
- Nutzer (23.12., nach 17:15): Sobald die Korrekturen eingeführt sind, nur noch in der Cloud weiterarbeiten, damit das Surface nicht dauernd laufen muss. Vorher: Prüfskripte ins Projekt legen und für die Cloud (Linux, ohne Edge) anpassen, Probelauf der Prüfbilder.
- Ursache schwarze Artefakte: ungültige Bildpunkte (NaN) am Horizont, sichtbar als schwarze Zacken auf dem Bergkamm (Fernwald); Boost-Unschärfe verschmiert sie.

## 23.12.2026, 18:05: Version 3.11 (lokal, wartet auf Go)
- Nutzer: „schreibe dann am Ende eine Übergabe und starte automatisch eine Cloud-Sitzung und mache dort automatisch weiter“ -> `docs/UEBERGABE-CLOUD.md`.
- Behoben: schwarze Artefakte beim Boost und am Horizont, Kurve 1 innen (Bande, nasser Asphalt, grüne Striche), Rückspiegel unschärfer. Regen mit Tropfen auf der Kamera als Entwurf fertig, Vorschaubild geschickt, Go steht aus.
- Laden: Rennstart Spielberg 16,3 -> 10,0 s (Surface, Browser ohne gespeicherte Shader), Streckenaufbau unverändert rund 5 s. Umstieg von 3.10 überträgt 6,8 statt 51,4 MB (ohne Komprimierung gemessen), weil nur geänderte Dateien kommen. Vor jedem Hochladen `python tools/dateiliste.py`.
- Prüfung Spielberg: ungültige Bildpunkte 0 (stark, leicht, trocken, ganze Runde), klipp 5 Funde wie bei 3.10.
- Eigener Fehler dabei gefunden und behoben: Fassaden der Wahrzeichen hatten einen Shaderfehler (nicht in 3.10 online, fiel in Spielberg nicht auf).
- Shaderprüfung im Starkregen: 23 Strecken aus dem Sammellauf ohne Fehler, Spa, Singapur, Las Vegas und Spielberg einzeln geprüft.
- Gischt hatte am Anstieg zu Kurve 3 waagerechte Schnittkanten auf der Straße (Bodenhöhe galt als eben). `SPRAY` folgt jetzt der Straßenhöhe unter jedem Teilchen; sechs Vergleichsbilder ohne Kante.

## 23.12.2026, abends: Cloud-Sitzung
- 3.11 ist online auf `main` (c32cad2), Freigabe des Nutzers nur für 3.11. Ab hier nur Branch `grafik-modelle`.
- Prüfwerkzeuge laufen unter Linux, Dauerbetrieb `dauer.sh`/`runde.sh` neu (docs/UEBERGABE-CLOUD.md). Als Nächstes: Barcelona, Funde aus Runde 11.

### Barcelona, Kurve 10 (Cloud, laufender Stand)
- Nutzer (23.12.): fragt nach, ob die Regeln weiter gelten und Fortschritte vor jedem Komprimieren notiert werden. Also: nach JEDEM Teilschritt hier eintragen, committen, `grafik-modelle` pushen; nicht erst am Ende einer Strecke.
- Eingebaut und im Bild gesehen: Gras gelblich-oliv (`dryGrass: .42`), Grasböschung vor den offenen Rängen (`userData.bank` in `standSchief`), innen keine einzelnen Kunststoffblöcke mehr an der Mauer.
- Eingebaut, Bilder stehen noch aus: Schichten der Kurve 10 um 3,5 cm angehoben (Grasfetzen im Kies), kein Streugut über dem Asphaltbogen, Grasbüschel trockener getönt, keine Buschgruppen hinter dem Zaun.
- Geprüft und fertig: Kurve 10, Punktkrone (lodTick nach Kamerasprung), Zelthallen, Tribünen an der Geraden auf Stahlgerüst, Bergkette nachgemessen. `klippd.js` (offene Strecke) nach Umbau: 37 Funde, alle nachgemessen: Kontaktflächen Rücken an Rücken im Boxengebäude, Innenflächen im Kontrollturm, Flächen über Augenhöhe nach oben, vier Gerüsttribünen am Hang (aus Fahrersicht unauffällig). `klippf.js`/`klippd.js` nach Änderung an `qc/klipp.js` mit `tools/pruefen/klippf_bauen.py` neu bauen. Büschel, Linien und Grassaum stehen jetzt im eingebackenen Schatten (alle Strecken). Kritikerlauf Barcelona Runde 12: durchgefallen mit 3 A am Boden; alle A behoben und im Bild geprüft, offen nur Nr. 5 und 11 (Zuschauer fern, nahe Bäume: gemeinsame Etappe). Kein zweiter Kritikerlauf (Vorgabe: einmal je Strecke). Shader-Prüfung aller Strecken läuft am Endstand. Danach: Spa (Hauptsitzung) und gleichzeitig Zandvoort (ein Bot, eigene Arbeitskopie, lokaler Branch `grafik-zandvoort`; Hauptsitzung übernimmt und pusht). Nutzer 23.12.: zweiter Bot erwünscht, damit es schneller geht; es bleibt bei höchstens einem Bot neben der Hauptsitzung, der Kritiker läuft, wenn der Bot fertig ist. Nutzer (23.12.): Ablauf samt Kritiker bleibt genau gleich.
- Danach: übrige R11-Funde (Baumkrone, Zeltbau, Haupttribüne, Tribüne an der Geraden, Kastenbauten, Balkongäste, Mauerfarbe, Bergkette), Selbstprüfliste, `klippf.js`, einmal Kritiker, Bilder an den Nutzer.
- Luftbild in Spielkoordinaten: `tools/gelaende/luftbild_cloud.py` (Barcelona: Ursprung 41.570034, 2.261221). Fotos von Wikimedia sind aus der Cloud derzeit gesperrt (429).
- Wochenverbrauch ist in der Cloud nicht ablesbar, daher sparsam.
- 23.12. 19:03 UTC: Wochenverbrauch 22 % (vom Nutzer abgelesen, in der Cloud nicht abfragbar). Barcelona fertig, Spa und Zandvoort beginnen. Plan: ab etwa 40 % ohne Bot und keine neue Strecke, bei 50 % sichern und aufhören. Nach Spa und Zandvoort den Nutzer erneut nach dem Wert fragen.
