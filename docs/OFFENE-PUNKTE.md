# Offene Punkte Grafik-Umbau (Stand 22.12.2026, aus allen Nachrichten des Nutzers zusammengetragen)

Reihenfolge vom Nutzer: A zuerst, dann B, dann C, D zum Schluss. Haken erst nach Vergleich mit dem Originalfoto und bestandenem Kritiker.

## A. Wahrzeichen und Gebäude nah an der Strecke (jetzt)
- [ ] ElevenLabs-Bilder abholen und einbauen (8 bestellt, Dienst gestört)
- [ ] Alle Wahrzeichen aller Strecken von Grund auf neu, mit neuen Texturen (Einzelliste: WAHRZEICHEN.md); Sphere bleibt
- [ ] Alle Gebäude am Streckenrand neu, nicht nur Wahrzeichen
- [ ] Yas-Hotel: Dachglas, Brückenschale, Fenster mit echten Texturen, bläuliches Leuchten in der Dämmerung, Brücke ohne Klippen
- [ ] Las Vegas: Hoteltürme wirklich modellieren, Schilder und Schriften als Texturen, Sockelbauten
- [ ] Boxengebäude aller Strecken nach den echten Gebäuden, ohne Stufen im Gefälle (Technik fertig, Kontrolle je Strecke)
- [ ] Tribünen aller Strecken: Lage, Form, Größe, Dach, Blickrichtung mit Luftbild abgleichen; sitzen im Gelände; keine Büsche darin; besonders Abu Dhabi
- [ ] Sobald ElevenLabs wieder läuft (Wächter fragt alle 3 Minuten die Statusseite ab): fehlende Bilder bestellen (`tools/texturen/bestellungen.json`), einbauen und JEDES betroffene Bauwerk erneut rendern und vom Kritiker prüfen lassen (Nutzer 22.12. 21:08)
- [ ] Stadtgenerator in Streckennähe (unter rund 450 m) auf ALLEN Strecken abschalten und durch echte Gebäude ersetzen (Nutzer 22.12. 21:00); fertig: rbr, spa, monza, hun, bcn, zan; offen: yas, mad, mia, jed, bhr, qat, mel, sgp, baku, mex, bra und übrige (nach dem Zusammenführen der Bots)
- [~] (Waldstrecken fertig, Wüstenstrecken offen) Bodenkarte aus dem Luftbild (`boden.py`): Asphalt, Schotter, Wald, Wiese je Strecke; Bäume nur im echten Wald
- [~] (Baustein fertig, Spa gut; übrige ansehen) Fahrerlager hinter den Boxen (Barcelona, Ungarn, Spa, Monza, Spielberg, Zandvoort): Asphalt, Lastzüge, Motorhomes statt Wiese mit Häuschen; Höfe/Lastzüge von Bot B nach dem Zusammenführen übernehmen
- [ ] Boxen Barcelona/Ungarn: Form der Obergeschosse noch mit Fotos abgleichen (Glasräume und Rückwand fertig)
- [ ] Ungeklärt: Miami eine Tribüne evtl. auf Auslauffläche, Katar zwei echte Tribünen fehlen
- [ ] Höhenprofile und Neigung: Red Bull Ring ersetzt, Fahrgefühl und Rundenzeiten dort testen; übrige Strecken nachmessen (Singapur, Baku, Melbourne, Bahrain, Las Vegas noch offen)
- [ ] Arbeit der drei Bots prüfen und zusammenführen

## B. Autolack, Farben, Licht, Bäume
- [ ] Autolack mit Klarlack und Spiegelung; das Auto darf nicht aus dem Bild herausstechen
- [~] (Las Vegas, Dschidda, Abu Dhabi nach Nacht-/Abendfotos neu, Spielberg Asphalt neutral; Bahrain Bot B, Singapur Bot A) Farben und Licht insgesamt (Red Bull Ring zu dunkel, Himmel Dschidda zu hell/blau)
- [~] (Lichtkegel weg, Lilastich weg; je Strecke ansehen) Nachtstrecken: keine Textur leuchtet von selbst, nur echte Lichtquellen
- [ ] Bäume neu, Büsche; ~~Waldflächen an der Nordschleife (große Blatt-Klumpen)~~ (23.12.: einzelne Bäume nach Karte), Kreismuster in den Kiefern
- [ ] Himmel und Wolken
- [~] (fast fertig, siehe ARBEITSSTAND) Unnatürliche Landschaft ersetzen: runde Grashügel in Zandvoort, klumpige Berge und schwarzer Horizontstreifen in Barcelona und Ungarn, sägezahnartige Hügelkette in Spa, Berge am Red Bull Ring
- [ ] Beleuchtung je Strecke mit Originalfoto derselben Tageszeit abgleichen

## C. Übrige Flächen und Modelle
- [ ] Monaco: grüner Berg, Häuser im Hintergrund schlauer lösen, Gesamteindruck hochwertiger, Steinmauer ohne Versatz
- [ ] Alle alten, kostenlosen und per Code gezeichneten Texturen ersetzen (Werbung, Banden, Schilder, Fassaden, Asphalt, Kies, Gras); nichts mehr zeichnen, keine hässlichen Gratis-Texturen
- [ ] Normal Maps bzw. Tiefe überall, wo sie wenig Leistung kosten, auch an Fenstern
- [ ] Banden, Leitplanken, Zäune, Pfosten, Werbung: Endkontrolle, Pfosten nicht durch Werbung
- [ ] Reifenstapel und Aufprallblöcke, Streckenposten, Kameratürme: Endkontrolle
- [ ] Gras und Übergänge (Patchwork-Eindruck)
- [~] (Tiefe durch Schatten der Vorderreihe, Kritiker Spielberg bestanden) Zuschauer auf den Tribünen
- [ ] Boxengasse und Garagen
- [ ] Fahrer: Anzug, Helm, Texturen
- [ ] Zufallshäuser: abwechslungsreich, je Region passend, nicht flach; Straßen und Boden drumherum (Graskreise am Golf entfernt)
- [ ] Reifen: Schrift scharf, Flanke nicht flach, Verschleiß glatt nach rau (gebaut, Endkontrolle)
- [ ] Lenkrad und Innencockpit: nichts verzerrt, Knöpfe gerade (gebaut, Endkontrolle)

## D. Zum Schluss
- [~] (01:33: neue anatomische Hände eingebaut, tools/fahrer/neue_hand.py; im Cockpit ansehen) Hände und Daumen neu modellieren, natürlicher Griff am Lenkrad
- [ ] Bodenlöcher auf allen Strecken suchen und schließen (Silverstone, Spa, Abu Dhabi)
- [ ] Klipp-Prüfung und Gelände-Prüfung auf allen Strecken
- [ ] Gesamteindruck aus einem Guss
- [ ] Leistung: nicht deutlich mehr als vorher, flüssig auf dem Galaxy S26, Einsparungen suchen; Regen, Nacht, niedrige Grafikstufe
- [ ] Zwischenstände von origin/main zusammenführen, Versionsnummer, Dateiliste in sw.js
- [ ] Notizen (docs, Obsidian-Vault), Vorher/Nachher-Bilder, Credit-Verbrauch nachmessen, Freigabe für main

## Dauerregeln
Immer neben dem Originalfoto prüfen, nichts schätzen; Kritiker vor jedem Bild; nichts klippt; Testdaten nach jedem Lauf löschen; regelmäßig ElevenLabs prüfen; bei Credit-Bedarf Bescheid geben.

# Umsetzungsideen je Punkt
(Z = dem Nutzer im Chat so zugesagt; N = am 22.12. abends ergänzt)

- **Monaco (Z):** nahe der Strecke echte, detaillierte Häuser; dahinter am Hang gestaffelte Häusergruppen mit Foto-Fassaden statt vieler einzelner Klötze; der Berg mit Fels, Macchia und Terrassenmauern aus Fototexturen auf dem echten Geländeverlauf; etwas Dunst für die Tiefe. Vorher Entwurf als Bild zeigen. Technik: `bergHook` ist geschrieben, muss noch auf das Bergmaterial (`mcMountains`).
- **Autolack (Z):** echte Klarlackschicht mit weichen Spiegelungen von Himmel und Strecke, weniger grelle Farben, sichtbares Carbon, dunklere Fugen, leichter Schmutz. Nur beim eigenen Auto die volle Stufe, Gegner einfacher (N).
- **Hände und Daumen (Z):** Daumen mit Ballen, Gelenken und Kuppe, liegt richtig am Griff an, die ganze Hand umfasst das Lenkrad glaubwürdig; passend zum neuen Griff und Quersteg.
- **Boxengebäude (Z):** Baukörper und Lage bleiben wie das echte Gebäude, Fronten, Farben, Obergeschoss und Dach nach Fotos; nichts verbiegen, nur damit eine Textur passt.
- **Tiefe ohne viel Leistung (Z):** Normal Maps aus den Fototexturen; Räume hinter Glas im Shader statt Modell (`zimmerGlas`, am Yas-Hotel im Einsatz), auch für Hochhäuser und Boxen nutzen.
- **Gelände (N):** echtes Höhenraster wie am Red Bull Ring (`tools/gelaende/raster.py`) auch für Spa, Nordschleife-Umgebung, Austin, Ungarn, Interlagos, Suzuka; Umgebung (Häuser, Wege, Wälder) aus der Karte wie in Spielberg.
- **Bäume und Wälder (N):** nah weiter 3D, fern fotografierte Waldränder und Luftbild-Kronen statt Blatt-Klumpen; Kronen auflockern, Helligkeit an das Licht der Strecke angleichen.
- **Farben und Licht (N):** je Strecke Belichtung und Farbton an einem Originalfoto ausrichten (Spielbild und Foto nebeneinander, mittlere Helligkeit messen).
- **Nachtlicht (Z):** nur Fenster, LEDs, Leuchtschilder leuchten; alle übrigen Texturen nehmen nur Szenenlicht an; Kontrolle auf jeder Nachtstrecke, Schwarzwert messen (N).
- **Tribünen (Z/N):** Umriss aus der Karte, Dach und Blickrichtung aus dem Luftbild, Höhe aus Schattenlänge oder Foto-Kamera (`kamera.py`), Sitzfarben aus dem Foto.
- **Zuschauer (Z):** 2D-Fotofiguren, sechs Reihenvarianten; auf leeren Plätzen Sitzfarben sichtbar lassen (N).
- **Straßen und Boden um Zufallshäuser (N):** Pflaster und Straßenzüge je Region statt frei stehender Klötze.
- **Leistung (Z):** Kleinteile zusammenfassen, ferne Bauten vereinfachen, Autoteile mit weniger Materialkopien (in Monza rund 420 von 522 Materialien sind Kopien); alt gegen neu je Strecke einzeln messen.
- **Texturen (Z):** Atlanten mit vier frontalen Aufnahmen je Bild, eigene Fassaden je Region; keine Gratis-Texturen, die schlecht aussehen.
- (allg) Nacht: Lichtscheine ferner Masten stapeln sich zu weißer Wolke (Jeddah u0/u2); Lichtfleck auf dem Wasser (Jeddah, Singapur)
- [~] Banden, Reifenstapel und Absperrungen ohne Stufen (Nutzer 22.12.): umgebaut; gemessen spa 3.586, rbr 2.566, bcn 2.959 Übergänge, größte Stufe 0,000 m; übrige Strecken laufen

## Hintergrund bewalden, alle Strecken (Nutzer 23.12.2026)

- [ ] Spielberg (vor der Testversion)
- [ ] alle übrigen Strecken (erst nach dem Nutzertest, je Strecke beim Umbau mit abhaken)

Regel und Bauweise: `docs/STRECKEN-ANLEITUNG.md`, Abschnitt „Hintergrund nicht kahl“.
