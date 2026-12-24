# Neue Learnings aus Monaco, Kritikerfunde MK1 bis MK12 (24.12.2026)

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
