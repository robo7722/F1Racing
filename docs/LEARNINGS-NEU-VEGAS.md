# Neue Lehren aus Las Vegas (25.12.2026), zum Übernehmen in `LEARNINGS.md`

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
