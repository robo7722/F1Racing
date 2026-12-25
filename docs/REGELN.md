# Alle Regeln auf einen Blick (Stand 23.12.2026) mit Stand Ungarn

Kurzfassung zum Abhaken. Der volle Wortlaut steht in `CLAUDE.md` und gilt bei Widerspruch. Diese Liste wird vor jedem Kritikerlauf für die Strecke komplett durchgegangen.
Zeichen: `[x]` in Ungarn erfüllt und am Bild oder durch Messung geprüft, `[~]` teilweise, `[ ]` noch offen, `–` Arbeitsregel.

## Aussehen
1. [x] Nur eigene Texturen, nichts gezeichnet, keine Gratis-Texturen; Ausnahmen in `AUSNAHMEN-TEXTUREN.md`. Ungarn 24.12. mit `tex.js` gemessen, nur vereinbarte Ausnahmen. Fund 23.12.: 14 Strecken verwiesen beim Asphalt auf gelöschte Gratis-Dateien, umgestellt, Ladeprüfung läuft.
2. [x] Gummi- und Bremsspuren auf der Ideallinie, kräftig nur in den Anbremszonen; gemeinsamer Baustein. Ungarn: Baustein aktiv, alle 16 Anbremszonen angesehen.
3. [x] Nichts klippt, flimmert, schwebt oder hat Lücken (`klippd.js`, `klippf.js` und Nahansicht). Ungarn 24.12.: 4 Meldungen übrig, alle angesehen und unauffällig (drei Tribünensockel, ein Kasten).
4. [x] Keine Stufen bei Tribünen, Banden, Reifenstapeln, Leitplanken, Zäunen, Mauern, Boxen.
5. [x] Jedes Bauwerk nach Originalfoto und Luftbild, nichts erfunden.
6. [x] Bauten sitzen im Gelände, keine Sockelwände, keine erfundenen Wälle.
7. [x] Hänge laufen natürlich aus (`hangNetz`, `hangFuss`).
8. [x] Natürliche Landschaft aus Höhendaten, keine Kugelhügel.
9. [~] Hintergrund nicht kahl, Bewuchs passend zur Region und fast kostenlos. Ungarn: Laubwald auf den fernen Hügeln neu, nahe Hänge offen, Kosten nicht gemessen.
10. [x] Nur echte Gebäude, Wald und Wiese an echter Lage, keine Zufallshäuser.
11. [x] Hinter den Banden kein Kies, keine Straßen, Wege oder Parkplätze; Ausnahme echtes Kiesbett und Fahrerlager.
12. [ ] Licht wie im Foto derselben Tageszeit, selbst leuchten nur echte Lichtquellen. Ungarn: Tribünen im Gegenlicht behoben, Vergleich mit Foto macht der Kritiker.
13. [x] Proportionen, vor allem Zuschauer zu Sitzen und Geländern; Einzelpersonen statt Fotostreifen.
14. [x] Nur bauen, was man beim Fahren sieht (`sicht.js` zuerst).
15. [x] Gemeinsame Bausteine statt Sonderlösungen; jede Korrektur daran gilt für alle Strecken.
16. – Neue Gestaltung zuerst als Bild zur Abnahme.
17. – Flüssig auf dem Galaxy S26, nicht deutlich mehr Leistung als vorher.

## Ablauf je Strecke (Prozess vom Red Bull Ring)
18. – Learnings und Funde lesen, `sicht.js`, Fotos und Luftbild, Punktliste.
19. – Bauen, jeden Punkt vergrößert neben dem Foto prüfen, erst dann abhaken.
20. – Selbstprüfliste, Klipp-Prüfung, Ladefehler; erst danach Kritiker.
21. – Kritiker bekommt nur Fotos und Spielbilder; wiederholen, bis kein A-Fund übrig ist. Funde sofort in die Kritiklisten.
22. – Bilder aus Spielkameras an den Nutzer, Offenes ehrlich dazu; Abnahme nur durch den Nutzer.

## Arbeitsweise
23. – Immer Deutsch.
24. – Durcharbeiten ohne Rückfrage; Halt nur bei 50 % Wochenverbrauch, vor `main`, bei neuer Gestaltung.
25. – Immer genau ein Bot neben der Hauptsitzung, nur beim Kritikerlauf keiner.
26. – Eine Strecke nach der anderen fertig machen.
27. – `AUFGABEN.md` ist die einzige führende Liste; neue Wünsche sofort eintragen.
28. – `LEARNINGS.md` nach jedem Komprimieren und vor jeder Strecke lesen; neue Fehler sofort eintragen.
29. – Nach jedem Teilschritt committen und Stand notieren.
30. – Nichts auf `main` ohne ausdrückliches Go für diese Version. Das ersetzt während des Grafik-Umbaus die ältere Regel, immer direkt auf `main` zu pushen.
31. – Wochenverbrauch schonen: ab 40 % keine neue Strecke, bei 50 % Schluss.
32. – ElevenLabs: Texturen ohne Nachfrage, bei knappem Guthaben melden; Töne über 200 Credits vorher fragen, Verbrauch nachmessen.
33. – OneDrive und Vault ohne Rückfrage nutzen, Vault je fertiger Strecke nachführen.
34. – Aufräumen: Testprofile, hängende Prozesse, alte Bilder; nur Eigenes löschen.
35. – Nichts Unfertiges ankündigen oder als fertig melden; messen statt vermuten.
36. – Repository ist öffentlich: keine persönlichen Angaben, keine Schlüssel.
37. – Keine kantigen Kurven: Ränder, Randsteine, Lackflächen, Bodenschrift und Asphaltkanten verlaufen glatt (Nutzer 24.12.2026); mit `ecken.js` messen und vergrößert ansehen.
38. – Keine Dreiecke im Gelände sehen: keine Facetten, keine durchstechenden Bodendreiecke, keine zackigen Übergänge (Nutzer 24.12.2026).
39. – Nachtstrecken: Was keine Lichtquelle ist, ist nie heller als die Fahrbahn (Nutzer 24.12.2026); mit `nachthell.py` messen.
40. – Weißabgleich: Fahrbahn, weiße Linien, Beton und Lampen ohne Farbstich (Nutzer 24.12.2026); mit `weiss.js` und `weiss.py` messen, mit Foto derselben Tageszeit vergleichen.
41. – Bewegte Umgebung, wo es sie in echt gibt; Lampen als Körper mit Linsen statt flacher Tafeln (Nutzer 24.12.2026).
42. – Mauern und Texturen: Relief und Textur richtig herum, eine Mauer aus einer Steinart, nichts steckt stückweise in Wänden (Nutzer 24.12.2026: „Achte auf solche Fehler“); Rundgang mit `rundgang.js`.
43. – Keine Dreiecke: weder im Gelände noch auf Mauern, Dächern und Fassaden Keile oder Facetten (Nutzer 24.12.2026: „KEINE DREIECKE“, alle Strecken); mit `dreiecke.js` messen und ansehen. Abnahmekriterium: ein sichtbarer Keil heißt nicht fertig.
44. – Boxengasse geschlossen: Ein- und Ausfahrt haben eine Absperrung ohne Lücke, man kommt nirgends hinein (Nutzer 25.12.2026, alle Strecken); mit `boxendicht.js` messen und Ein- und Ausfahrt selbst ansehen.
