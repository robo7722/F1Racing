# Neue Lehren aus Jeddah (25.12.2026, zum Übernehmen in `LEARNINGS.md`)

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
