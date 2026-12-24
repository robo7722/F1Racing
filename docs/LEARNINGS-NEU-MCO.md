# Neue Lehren aus Monaco (24.12.2026, zum Übernehmen in LEARNINGS.md)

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
