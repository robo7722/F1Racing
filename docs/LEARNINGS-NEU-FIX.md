# Neue Learnings aus der Fundbehebung Baku und Interlagos (24.12.2026)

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
