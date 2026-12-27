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
  },
};
