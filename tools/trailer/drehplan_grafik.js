// Drehplan „Grafik-Update“ (27.12.2026): 30 s Vorher/Nachher-Trailer. Jede Einstellung wird zweimal gerechnet:
// in der Fassung vor den Umbauten (v3.09, Commit 8752c44) und in der aktuellen. Gleiche Kamera, gleiche Aufstellung.
// Streckenmeter zählen in der aktuellen Fassung (TR.ref rechnet für die alte um, siehe studio_spiel.js).
// wisch = Sekunde, in der die Überblendung beginnt (gerechnet werden alt: 0 … wisch+1,3 s, neu: ab wisch).
const TAKT = 2.182;   // ein Takt der Musik (110 BPM)
const raffer = t => Math.max(0, Math.min(1, (t - 2.3) / 1.0));   // weich in den Zeitraffer
module.exports = {
  fps: 30, groesse: [1920, 804],
  szenen: {
    // Abu Dhabi: Jachthafen und Hotel, Dämmerung → Nacht im Zeitraffer
    g1_yas: { dauer: TAKT * 4, wisch: 1.1, ao: true, quer: 1.6, zeitlupe: t => 1 + 3 * raffer(t), mb: t => t > 2.6 ? 3 : 1, verschluss: 0.8,
      vor: `window.__abend = 0; TR.feld(3560, 0, Array.from({ length: 14 }, (_, k) => [-48 * (k + 1), k % 2 ? 1.8 : -1.8, 0.95]));
        TR.je = t => { const u = Math.max(0, Math.min(1, (t - 2.3) / 5.9)); window.__abend = Math.round(u * 240) / 240; }; TR.sim(20, 33.3);`,
      kams: [{ a: { von: { s: 3900, lat: -25, h: 21 }, auf: { s: 4420, lat: 0, h: 9 }, fov: 50 }, b: { von: { s: 4040, lat: -24, h: 16 }, auf: { s: 4420, lat: 0, h: 9 }, fov: 45 }, ease: 'lin' }] },
    // Spa: Auffahrt Eau Rouge
    g2_spa: { dauer: TAKT * 2, wisch: 1.1, ao: true, quer: 1.6,
      vor: `TR.feld(800, 0, [[14, 1.6], [28, -1.6], [44, 0.4], [-14, -1.5], [-28, 1.4]]); TR.sim(20, 33.3);`,
      kams: [{ a: { von: { s: 896, lat: 6, h: 4 }, auf: { s: 1160, lat: 0, h: 10 }, fov: 47 }, b: { von: { s: 930, lat: 4.5, h: 4.8 }, auf: { s: 1180, lat: 0, h: 12 }, fov: 40 }, ease: 'lin' }] },
    // Singapur bei Nacht: an der National Gallery entlang, Kamera steigt
    g3_sgp: { dauer: TAKT * 1.5, wisch: 0.8, ao: true, quer: 1.6,
      vor: `TR.feld(2370, 0, [[-12, 2.4], [-25, -2], [-38, 2.2], [-52, -1.2], [16, 1.8]]); TR.sim(20, 33.3);`,
      kams: [{ a: { von: [1.6, 1.3, 9], auf: [0, 1.2, -14], fov: 46 }, b: { von: [1.4, 5.6, 15], auf: [0, 2.6, -30], fov: 54 }, ease: 'lin', speed: 0.3 }] },
    // Singapur im Starkregen, Zeitlupe (Studio mit wetter 'heavy')
    g5_regen: { dauer: TAKT * 1.5, wisch: 0.8, ao: true, zeitlupe: 0.5, glatt: false,
      vor: `TR.feld(4530, 0, [[-11, 2.4], [-23, -2.0], [-36, 1.8], [14, 1.6]]); TR.sim(40, 33.3);`,
      kams: [{ a: { von: [1.9, 0.5, 7.4], auf: [0, 0.6, 0], fov: 35 }, b: { von: [1.2, 0.45, 6.2], auf: [0, 0.6, 0], fov: 33 }, ease: 'lin' }] },
    // Las Vegas: über den Strip, Kamera fährt vor dem Feld her
    g4_vegas: { dauer: TAKT * 1.5, wisch: 0.8, ao: true, quer: 1.6,
      vor: `TR.feld(4170, 1.5, [[-16, -2, 0.9], [-33, 2, 0.9], [20, -2.2, 0.9], [38, 1.6, 0.9]]); TR.sim(20, 33.3);`,
      kams: [{ a: { von: [0.6, 1.5, 11], auf: [0, 2.2, -30], fov: 52 }, b: { von: [0.2, 4.8, 15], auf: [0, 4, -34], fov: 58 }, ease: 'lin', speed: 0.3 }] },
    // Monaco: am Hafen entlang
    g6_monaco: { dauer: TAKT * 1.5, wisch: 0.8, ao: true, quer: 1.6,
      vor: `TR.feld(2370, 0, [[-14, 1.4], [-27, -1.4], [15, 1.2], [30, -1]]); TR.sim(20, 33.3);`,
      kams: [{ a: { von: [1.2, 3.4, 12.5], auf: [0, 1.8, -30], fov: 52 }, b: { von: [1.0, 4.6, 13.5], auf: [0, 2.2, -30], fov: 55 }, ease: 'lin', speed: 0.3 }] },
    /* ---------- zweite Fassung (nach Rückmeldung des Nutzers) ---------- */
    // Monaco: Häuser vor dem Berg
    h1_monaco: { dauer: TAKT * 2.5, wisch: 1.5, ao: true, quer: 1.6,
      vor: `TR.feld(2760, 0, [[-14, 1.4], [-27, -1.4], [15, 1.2], [30, -1]]); TR.sim(20, 33.3);`,
      kams: [{ a: { von: { s: 2850, lat: 9, h: 20 }, auf: { s: 3100, lat: -40, h: 31 }, fov: 56 }, b: { von: { s: 2900, lat: 2, h: 23 }, auf: { s: 3140, lat: -46, h: 35 }, fov: 50 }, ease: 'lin' }] },
    // Las Vegas: der Strip
    h2_vegas: { dauer: TAKT * 2.5, wisch: 1.5, ao: true, quer: 1.6,
      vor: `TR.feld(4070, 1.5, [[-16, -2, 0.9], [-33, 2, 0.9], [20, -2.2, 0.9], [38, 1.6, 0.9]]); TR.sim(20, 33.3);`,
      kams: [{ a: { von: [0.6, 1.6, 12], auf: [0, 2.5, -30], fov: 52 }, b: { von: [0.2, 7, 18], auf: [0, 5, -36], fov: 60 }, ease: 'lin', speed: 0.3 }] },
    // Red Bull Ring im Regen, Cockpit
    h3_rbr: { dauer: TAKT * 2.5, wisch: 1.5, seite: true, ao: false, quer: 1.6,
      vor: `TR.feld(2400, 0, [[14, 1.6], [28, -1.5], [44, 0.5]]); S.cam = 2; window.__camFix = null; TR.sim(50, 33.3);`, kams: [{ a: { cam: 2 } }] },
    // Singapur: Zieltribüne
    h5_ziel: { dauer: TAKT * 2.5, wisch: 1.5, ao: true, quer: 1.6,
      vor: `TR.feld(-80, 0, [[14, 1.4], [28, -1.4], [-15, 1.2]]); TR.sim(12, 33.3);`,
      kams: [{ a: { von: { s: 40, lat: 8, h: 7 }, auf: { s: -80, lat: -16, h: 8 }, fov: 58 }, b: { von: { s: 5, lat: 6, h: 8 }, auf: { s: -110, lat: -14, h: 8 }, fov: 58 }, ease: 'lin' }] },
    // Wahrzeichen: Suzuka (Riesenrad)
    w1_suz: { dauer: TAKT * 1.5, wisch: 1.5, ao: true, quer: 1.6,
      vor: `TR.feld(5500, 0, [[14, 1.4], [28, -1.4], [-15, 1.2]]); TR.sim(12, 33.3);`,
      kams: [{ a: { von: { s: 5550, lat: 4, h: 16 }, auf: { s: 20, lat: -80, h: 22 }, fov: 62 }, b: { von: { s: 5610, lat: 2, h: 14 }, auf: { s: 70, lat: -80, h: 23 }, fov: 60 }, ease: 'lin' }] },
    // Wahrzeichen: Turm in Austin (Weltkoordinaten, Höhe gilt für die neue Fassung; im Vorher-Stand liegt die Strecke bei y = 166 statt 12, dort alle Kamerahöhen um 154 anheben)
    w2_cot: { dauer: TAKT * 1.5, wisch: 1.5, ao: true, quer: 1.6,
      vor: `TR.feld(4300, 0, [[14, 1.4], [28, -1.4], [-15, 1.2]]); TR.sim(12, 33.3);`,
      kams: [{ a: { von: [208, 34, -146, 1], auf: [168, 48, -276, 1], fov: 55 }, b: { von: [262, 36, -184, 1], auf: [168, 48, -276, 1], fov: 55 }, ease: 'lin' }] },
    // Wahrzeichen: Baku, Altstadtmauer und Flame Towers
    w3_bak: { dauer: TAKT * 2, ao: true, quer: 1.6,
      vor: `TR.feld(2760, 0, [[14, 1.4], [28, -1.4]]); TR.sim(8, 33.3);`,
      kams: [{ a: { von: { s: 2830, lat: 0, h: 11 }, auf: { s: 2960, lat: 0, h: 9 }, fov: 62 }, b: { von: { s: 2900, lat: 0, h: 8 }, auf: { s: 3030, lat: 0, h: 8 }, fov: 58 }, ease: 'lin' }] },
    // ---------- dritte Fassung ---------- Monaco: Hafenpanorama mit Stadt und Berg
    i1_monaco: { dauer: TAKT * 3, ao: true, quer: 1.6,
      vor: `TR.feld(2760, 0, [[14, 1.4], [28, -1.4], [-15, 1.2]]); TR.sim(15, 33.3);`,
      kams: [{ a: { von: { s: 2700, lat: -60, h: 60 }, auf: { s: 200, lat: 60, h: 30 }, fov: 58 }, b: { von: { s: 2730, lat: -40, h: 52 }, auf: { s: 230, lat: 60, h: 28 }, fov: 54 }, ease: 'lin' }] },
    // Singapur: Marina Bay Sands hinter der beleuchteten Strecke (Weltkoordinaten)
    i4_mbs: { dauer: TAKT * 3, ao: true, quer: 1.6,
      vor: `TR.feld(4200, 0, [[14, 1.4], [34, -1.4], [52, 1], [-20, -1.2], [-48, 1.2], [-80, -1]]); TR.sim(14, 33.3);`,
      kams: [{ a: { von: { s: 4200, lat: 0, h: 20 }, auf: [280, 58, 760, 1], fov: 50 }, b: { von: { s: 4222, lat: -2, h: 17 }, auf: [285, 62, 765, 1], fov: 46 }, ease: 'lin' }] },
    // Las Vegas: feste Kamera auf dem Strip, das Feld fährt durch
    i2_strip: { dauer: TAKT * 3, ao: true, quer: 1.6,
      vor: `TR.feld(4150, 0, [[16, 1.6], [-32, -2], [-78, 2], [-130, -1.6], [-190, 1.8], [-260, -1.4]]); TR.sim(10, 33.3);`,
      kams: [{ a: { von: { s: 4250, lat: 0, h: 9 }, auf: { s: 4400, lat: 0, h: 10 }, fov: 62 } }] },
    // Miami: Marina
    i5_miami: { dauer: TAKT * 2, ao: true, quer: 1.6,
      vor: `TR.feld(1230, 0, [[14, 1.4], [28, -1.4], [-15, 1.2]]); TR.sim(10, 33.3);`,
      kams: [{ a: { von: { s: 1290, lat: 0, h: 17 }, auf: { s: 1430, lat: -4, h: 5 }, fov: 64 }, b: { von: { s: 1330, lat: 0, h: 13 }, auf: { s: 1470, lat: -6, h: 4 }, fov: 64 }, ease: 'lin' }] },
    // Austin: Turm von der Seite, näher (Weltkoordinaten; die Höhe gilt für die neue Fassung, im Vorher-Stand +154)
    i6_cot: { dauer: TAKT * 2.5, ao: true, quer: 1.6,
      vor: `TR.feld(4300, 0, [[14, 1.4], [28, -1.4], [-15, 1.2]]); TR.sim(12, 33.3);`,
      kams: [{ a: { von: [122, 26, -166, 1], auf: [170, 52, -276, 1], fov: 60 }, b: { von: [84, 30, -200, 1], auf: [170, 52, -276, 1], fov: 60 }, ease: 'lin' }] },
    // Red Bull Ring: letzte Kurven im Regen, Cockpit
    i8_rbr: { dauer: TAKT * 3, seite: true, ao: false, quer: 1.6,
      vor: `TR.feld(3600, 0, [[16, 1.6], [34, -1.5], [52, 0.5]]); S.cam = 2; window.__camFix = null; TR.sim(40, 33.3);`, kams: [{ a: { cam: 2 } }] },
    // Spa: neue Vegetation
    h4_spa: { dauer: TAKT * 3, ao: true, quer: 1.6,
      vor: `TR.feld(3150, 0, [[14, 1.4], [28, -1.4], [-15, 1.2]]); TR.sim(20, 33.3);`,
      kams: [{ a: { von: { s: 3170, lat: 0, h: 15 }, auf: { s: 3390, lat: 0, h: 2 }, fov: 56 }, b: { von: { s: 3290, lat: 2, h: 8 }, auf: { s: 3500, lat: 0, h: 3 }, fov: 56 }, ease: 'lin' }] },
  },
};
