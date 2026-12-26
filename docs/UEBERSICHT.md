# Übersicht Grafik-Umbau: was erledigt ist, was ansteht

**Führende Aufgabenliste: `AUFGABEN.md`.** Diese Datei zeigt nur den Status je Strecke. Wird nach jedem Schritt aktualisiert (Nutzer 22.12.2026, gegen 21:45: „Verliere nicht den Überblick“). Einzelheiten: ARBEITSSTAND.md (Technik), OFFENE-PUNKTE.md (Wünsche und Ideen), WAHRZEICHEN.md (Einzelliste), CHAT-NOTIZEN.md (Aussagen des Nutzers).
Zeichen: ✅ fertig und angesehen · 🔶 gebaut, Prüfung fehlt · 🔧 in Arbeit · ⬜ offen
Stand: 22.12.2026, 23:09 Uhr. Alles nur auf dem Branch `grafik-modelle`, nichts auf `main`.

**Stand 24.12.2026:** vorerst fertig sind Spielberg, Ungarn, Barcelona, Spa, Zandvoort, Monza, Silverstone, Shanghai, Suzuka, Melbourne, Interlagos, Baku, Monaco, Montréal, Singapur (15 von 25). Bei Widerspruch gilt `AUFGABEN.md`, nicht die Tabellen unten.

## ALTE TAFEL bis zur Testversion 3.10 (nicht mehr führend; aktuell ist `AUFGABEN.md`) – 23.12.2026, 10:00
**Welche Datei wofür:** KRITIK-OFFEN.md = Abhakliste aller Funde je Strecke · OFFENE-PUNKTE.md = Wünsche des Nutzers A bis D · ARBEITSSTAND.md = Technik und Verlauf. Neue Punkte sofort dort eintragen, nie nur im Chat.

**Grenze (Nutzer 23.12.):** „50% des Wochenlimits dürfen wir nutzen“, „plane deine weitere arbeit so ein damit duz es bis 50% schaffst“. Stand 09:50: 13 %, Neustart 30.12. Höchstens EIN Bot.

**Neue Reihenfolge (Nutzer 23.12.2026, 11:28; Woche bei 14 %):** Erst alles außerhalb der Strecken und Spielberg als erste fertige Strecke, dann Bescheid geben, auf ausdrückliches Go Testversion hochladen (Nutzer testet auf dem Handy). Die übrigen Strecken kommen erst danach.

| Nr. | Schritt vor der Testversion | fertig spätestens bei | Stand |
|---|---|---|---|
| 1 | Spielberg: Hügel weich, Straßen/Wege/Kies hinter den Banden weg (gilt für alle Strecken) | 16 % | ✅ eingebaut, angesehen |
| 2 | Alle per Code gezeichneten Flächen durch eigene Texturen ersetzen (ElevenLabs, keine Kostenabfrage mehr nötig), bis auf die vereinbarten Ausnahmen | 21 % | ✅ bis auf Kleinteile (KRITIK-OFFEN) |
| 3 | Autos: Spiegelung (auch das eigene Heck in den Spiegeln), Lack-/Reifen-/Glas-Shader, Cockpit, Hände, Fahrer | 26 % | 🔶 |
| 4 | Leistung, nur kurz: eine Messung auf Spielberg, Unsichtbares nicht zeichnen oder löschen. Der gründliche Leistungslauf (Feinabstimmung, Rendertechnik) kommt ganz zum Schluss, wenn alle Strecken stehen (Nutzer 23.12.) | 28 % | ✅ docs/LEISTUNG-GRAFIK.md, Cockpit noch 4–5 ms teurer |
| 5 | Spielberg: restliche Funde, Kritiker R7, A-Funde beheben | 34 % | ✅ R7 (4 A) und R8 (3 A) durchgefallen, alle A-Funde überarbeitet und selbst angesehen; dritter Kritikerlauf nicht gemacht; B/C-Funde offen |
| 6 | Testversion vorbereiten (Version, sw.js, Prüfung), Nutzer Bescheid geben, auf Go warten | 36 % | ✅ v3.10, Durchtest 23.12. 16:55, wartet auf Go |
| danach | Barcelona (R11-Funde), Spa, Zandvoort, Monza, Ungarn, dann die übrigen; Stände A und C übernehmen | 50 % | ⬜ |

**Regeln dazu:** Zahlen sind geplante Obergrenzen, keine Messwerte. Nach jedem Schritt `get_usage` und die Tafel nachführen. Ist ein Budget verbraucht: Rest in KRITIK-OFFEN.md stehen lassen und weiter zum nächsten Schritt. Reicht es nicht, wird Schritt 7 gekürzt, nie Schritt 8. Je Strecke höchstens zwei Kritikerläufe. Der gründliche Umbau der übrigen Strecken (früher Etappe 2) passt nicht hinein; darüber entscheidet der Nutzer nach Schritt 8.

## Stand 23.12.2026, 07:21 (gilt vor den älteren Tabellen darunter)
**Vorerst fertig (Stand Spielberg, 24.12.2026): Spielberg (abgenommen), Ungarn, Barcelona, Spa, Zandvoort. Endabnahme durch den Nutzer im Spiel.**

Vom Kritiker geprüft (Stand 23.12.): 7 von 25 Strecken, keine ganz bestanden. Barcelona Runde 5 (13 von 20 Bereichen), Spielberg Runde 6 (8 von 13), Abu Dhabi Runde 2 (12 bestanden, 5 A-Funde), Las Vegas Runde 5 (Bellagio, Caesars, Cosmopolitan, Venetian, Paris-Ballon, Eiffelturm, Horseshoe bestanden), Spa Runde 7, Zandvoort Runde 2, Nordschleife Runde 3.

**Stand 25.12.: 21 von 25 vorerst fertig** (Katar, Jeddah, Spielberg, Ungarn, Barcelona, Spa, Zandvoort, Monza, Silverstone, Shanghai, Suzuka, Baku, Interlagos, Melbourne, Monaco, Montréal, Singapur, Abu Dhabi, Las Vegas, Bahrain, Nordschleife). Führend ist `AUFGABEN.md`.
Noch nicht als Ganzes geprüft: die übrigen 18 Strecken, dazu Fahrer, Reifen, Lenkrad, Cockpit und Hände.
Leistung (Bot D, 4 Strecken, vor dem Umbau der Reifenstapel): Dreiecke hoch +58 %, niedrig +46 %; Nachmessung läuft.
Dem Nutzer um diese Zeit Zusammenfassung mit zwei Bildblättern geschickt.

## Je Strecke
| Strecke | Gelände/Boden | Echte Häuser | Fahrerlager | Fotoblatt da | Fotoblatt eingebaut | Kritiker bestanden | Zuständig |
|---|---|---|---|---|---|---|---|
| Spa | ✅ | ✅ | ✅ | – | – | ⬜ | ich |
| Barcelona | ✅ | ✅ | ✅ | – | – | ⬜ | ich |
| Ungarn | ✅ | ✅ | 🔶 | – | – | ⬜ | ich |
| Spielberg | ✅ | ✅ | 🔶 | – | – | ⬜ | ich |
| Monza | ✅ | ✅ | ✅ | ✅ | ✅ | R2 behoben, vorerst fertig 24.12. | Nutzer im Spiel |
| Zandvoort | ✅ Dünen, Teiche | ✅ | 🔶 Ziellinie 125 m vor, Boxen ansehen | – | – | ⬜ | ich |
| Abu Dhabi | ✅ | ✅ | – | ✅ yasglas | ✅ | Hotel ✅, Rest ⬜ | ich |
| Monaco | ✅ | ✅ | – | ✅ wz_mc | ✅ 24.12. | ⬜ | Bot, Branch `grafik-n` |
| Singapur | ⬜ Höhen | OSM der Bots | – | ✅ wz_sgp, wz_nacht | 🔶 | ⬜ | Bot A |
| Baku | ⬜ Höhen | OSM der Bots | – | ✅ wz_baku | 🔶 | ⬜ | Bot A |
| Bahrain | ✅ | ✅ | – | ✅ | ✅ | ✅ | vorerst fertig 25.12. |
| Jeddah | ✅ | ✅ | – | ✅ | ✅ | ✅ | vorerst fertig 25.12. |
| Katar | ✅ | ✅ | – | ✅ | ✅ | ✅ | vorerst fertig 25.12. |
| Miami | ⬜ | ✅ | – | ✅ wz_mia | 🔶 | ⬜ | Bot B |
| Austin | 🔶 4 Klipp-Funde | ✅ | 🔶 | ✅ wz_cota | 🔶 | Haupttribüne ✅ | Bot B |
| Mexiko | 🔶 | ✅ | 🔶 | ✅ wz_mex | 🔶 | ⬜ | Bot B |
| Madrid | 🔶 4 Klipp-Funde | ✅ | 🔶 | ✅ wz_mad | 🔶 | ⬜ | Bot B |
| Silverstone | ✅ | ✅ | ✅ | ✅ | ✅ | R1 behoben, vorerst fertig 24.12. | Nutzer im Spiel |
| Shanghai | ✅ 24.12. | ✅ | – | ✅ wz_chn | ✅ Runde 1, alle Funde behoben | vorerst fertig 24.12. | Bot, Branch `grafik-d` |
| Montréal | ✅ 24.12. | ✅ | – | ✅ wz_mtl | ✅ Funde behoben | ⬜ | vorerst fertig |
| Suzuka | ✅ 24.12. | ✅ | ✅ | ✅ wz_suz | ✅ vorerst fertig 24.12. | ⬜ | Bot, Branch `grafik-f` |
| Melbourne | ⬜ Höhen | OSM der Bots | – | ✅ wz_mel | 🔶 | ⬜ | Bot C |
| Interlagos | ✅ | 🔶 geholt | 🔶 | ✅ wz_bra | 🔶 | ⬜ | Bot C |
| Nürburgring | 🔶 Laserscan-Gelände | ⬜ | – | ✅ wz_nos | 🔶 | ⬜ | Bot D |
| Las Vegas | ⬜ | OSM der Bots | – | ✅ wz_vegas, wz_nacht | 🔧 (eingesetzt) | High Roller ✅ | Bot E, Sphere bleibt |

## Aktueller Stand (25.12.2026, ersetzt die älteren Tabellen darüber und darunter)
| Stand | Strecken |
|---|---|
| vorerst fertig (21 von 25) | Katar, Jeddah, Spielberg, Ungarn, Barcelona, Spa, Zandvoort, Monza, Silverstone, Shanghai, Suzuka, Baku, Interlagos, Melbourne, Monaco, Montréal, Singapur, Abu Dhabi, Las Vegas, Bahrain, Nordschleife |
| umgebaut, noch nicht fertig | Miami (Kritikerfunde bis auf MI11 behoben, Prüfläufe laufen 26.12.), Austin (Selbstprüfung läuft 26.12., Kritiker steht aus) |
| noch nicht fertig umgebaut | Mexiko (Bot baut), Madrid |

## Kritiker-Prüfliste (gleiche Kriterien für alles; ⬜ ungeprüft, ❌ durchgefallen, ✅ bestanden)
| Strecke | Wahrzeichen | Gebäude, Boxen | Tribünen, Zuschauer | Boden, Übergänge | Landschaft, Bäume | Banden, Zäune | Licht, Himmel |
|---|---|---|---|---|---|---|---|
| Spa (Runde 8 am 23.12.: 6 A, alle überarbeitet, siehe KRITIK-SPA.md; Spalten: Stand Runde 4) | ❌ | ❌ | ❌ (3 Blöcke, behoben) | ❌ (Bemalung ✅) | ❌ (Bäume ✅) | ✅ | ✅ |
| Barcelona (Runde 1, KRITIK-BARCELONA.md) | ❌ | ❌ | ✅ (B offen) | ❌ | ❌ | ❌ | ✅ (B offen) |
| Ungarn | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Spielberg (Runde 3, KRITIK-SPIELBERG.md; danach umgebaut, Runde 4 offen) | ❌ Mittelbau | ❌ | ✅ (ohne Stufen) | ❌ | ❌ (Bäume ✅) | ✅ | ✅ |
| Monza | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Zandvoort (Runde 3 am 23.12.: 5 A, alle überarbeitet, siehe KRITIK-ZANDVOORT.md) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Abu Dhabi | Hotel ✅, Rest ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Monaco | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Singapur | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Baku | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Bahrain | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Jeddah | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Katar | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Miami | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Austin | ❌ (Tribüne ✅) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Mexiko | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Madrid | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Silverstone | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Shanghai | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Montréal | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Suzuka | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Melbourne | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Interlagos | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Nürburgring | ❌ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Las Vegas (neu gebaut, vorerst fertig 25.12.) | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| **Überall gleich** | Autos ❌ | Fahrer ⬜ | Reifen ⬜ | Lenkrad ⬜ | Cockpit ⬜ | Hände ⬜ | Regen, Nacht ⬜ |

## Ohne Stufen (Nutzer 22.12.2026: Tribünen, Banden, Reifenstapel, Absperrungen)
- Tribünen: `standSchief`, Abgleich mit Fotos in TRIBUENEN-HANG.md. ✅ Spielberg, Ungarn (23:26 angesehen) · 🔶 Spa, Barcelona, Suzuka umgebaut · ⬜ Interlagos (Bot C), Madrid, Austin, Mexiko (Bot B)
- Reifenstapel/Blöcke gemessen, größte Stufe 0,000 m: Spa, Spielberg, Barcelona, Ungarn, Zandvoort, Interlagos, Suzuka, Austin, Madrid; Montréal, Monza, Silverstone, Melbourne im Spiel eben; Mexiko und Abu Dhabi ebenfalls 0,000 m; Las Vegas, Singapur 0,000 m; Monaco und Baku ohne Reifenreihen; Nordschleife und übrige Golfstrecken noch zu messen
- Schwebende Gebäude (gültige Prüfung, Testkiste erkannt): 0 in Spa, Spielberg, Barcelona, Ungarn, Zandvoort, Monza (23.12., Lauf vor 1:20 Uhr)
- Leitplanken, Mauern, Zäune: durchgehende Linienzüge, bauartbedingt stufenlos

## Je Thema
**A. Umgebung und Wahrzeichen**
- ✅ Stadtgenerator nahe der Strecke aus, echte Häuser aus der Karte (18 Strecken)
- ✅ 18 Fassadenblätter und 1 Landschaftsblatt von ElevenLabs
- ✅ Fassadenbilder werden nur für die gewählte Strecke geladen
- 🔶 Normal Maps aus den Fassadenfotos (Monaco, Singapur, Baku; Monaco-Bilder laufen gerade)
- 🔶 Glastürme bei Nacht aus Fotos
- 🔧 Ferne Berge und Landschaft mit Luftbild-Textur (landschaft.jpg) statt kahler Farbe
- 🔧 Einfarbige Bauteile (Boxen, Tribünen) bekommen automatisch Fotostruktur
- ⬜ Normal Maps auch für die Bauten der Bots B und C und für Las Vegas
- 🔶 Bots A bis E um 22:20 zusammengeführt (Zwischenstände); B meldet offen: Moschee Jeddah steht auf Landzunge statt Pfählen, Madrid Außentribünen zu niedrig, Miami Unterbau leer, Lusail Club zu flach, Stirnseite Bahrain-Tribüne, runde Asphaltflächen am Foro und Palacio
- ⬜ Danach JEDES Wahrzeichen neu rendern, neben das Foto legen, Kritiker
- ⬜ Interlagos: Häuser aus der Karte holen; Wüstenboden Bahrain, Jeddah, Katar

- 🔶 Bodentexturen und Übergänge: Saum, entrümpelte Bodenkarte, Gras nur auf Wiese, Fahrphysik passend; in Spa und Barcelona angesehen. Danach auf JEDER Strecke vom Kritiker prüfen lassen, aus der Luft und aus Fahrersicht

- 🔧 (erster Fund behoben: Tafelrückseiten in Spa bis 56 m hoch) Keine schwebenden Gebäude (Nutzer 22.12.): automatische Prüfung `schwebt` läuft bei jedem Streckenlauf mit (umf.js); Feld `testkiste` muss „erkannt“ melden, sonst ist das Ergebnis wertlos. Alle Ergebnisse vor 22:12 Uhr gelten nicht (Prüfung war fehlerhaft)

- 🔧 Tribünen ohne Stufen (Nutzer, dringend): gebaut, auf allen Strecken ansehen
- 🔧 Tribünen an Eau Rouge nach Originalfoto
- 🔧 Boxenanlage Zandvoort (fehlte ganz, weil die Haarnadel im Weg war)

**B. Licht und Farbe**
- 🔧 Autolack (Wolken in der Spiegelung eingebaut, ansehen) · ⬜ Farben und Licht je Strecke am Foto · 🔶 Nachtlicht (Laub, flache Häuser behoben; Lichtwolken ferner Masten offen) · ⬜ Himmel und Wolken · ✅ Laubkronen aus Fotos (Spa angesehen, sehr gut), 🔶 Unterholz am Waldrand

**C. Übrige Flächen**
- ✅ Boxen innen, Lack, Reifen, Banden, Zaun, Gras, Publikum haben Fototexturen (Endkontrolle offen)
- ⬜ Restliche gezeichnete Flächen (Messung `tools/pruefen/tex.js`): Schilder, Werbeplanen, Yachten
- ⬜ Monaco: Felsblock vor der Rascasse, Gesamteindruck
- ⬜ Endkontrolle: Banden, Reifenstapel, Zuschauer, Boxengasse, Fahrer, Reifen, Lenkrad, Cockpit

**D. Zum Schluss**
- ⬜ Hände und Daumen · ⬜ Bodenlöcher · ⬜ Klipp-Prüfung aller Strecken · ⬜ Leistung (Galaxy S26, Regen, Nacht, niedrige Stufe) · ⬜ origin/main zusammenführen, Version, sw.js · ⬜ Notizen im Vault, Vorher/Nachher-Bilder, Freigabe

## ElevenLabs
22 Blätter am 22.12. ab 21:24 bestellt und erhalten. Gemessen um 22:13: 1.804 Credits, also 82 je Blatt (Rabatt nicht wirksam); rund 119.500 frei.
