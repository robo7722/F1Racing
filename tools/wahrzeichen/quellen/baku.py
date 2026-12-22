rep('const BAKU_SEA = ',rd('data_baku.js')+'const BAKU_SEA = ')
i=s.index("    // ---- Altbau-Fassaden, Altstadt (Kalkstein) und Plattenbauten nach OSM-Grundrissen"); j=s.index("    function steelB()",i); s=s[:i]+s[j:]
i=s.index("    // ---- Icherisheher: Festungsmauer mit Zinnen"); j=s.index("    // ---- Hügel hinter der Stadt",i); s=s[:i]+s[j:]
i=s.index("    // ---- Flame Towers: drei flammenförmige Hochhäuser"); j=s.index("    // ---- Baku-Fernsehturm",i); s=s[:i]+rd('baku.js')+s[j:]
DEM=[round(h+23.5) for h in json.load(open('wzA_dem.json'))]
rep("const BAKU_SEA = ","/* echte Geländehöhen rund um Baku: Copernicus-DEM 90 m (über open-meteo.com), 160-m-Raster ab (-3200, -2800), 42 Spalten, +23,5 m wie das Streckenprofil */\nconst BAKU_DEM = "+json.dumps(DEM,separators=(',',':'))+";\nconst BAKU_SEA = ")
i=s.index("    const gau = (x, z, cx, cz, sx, sz = sx) =>"); j=s.index("    { const x0 = -3200, x1 = 3400, z0 = -2800",i)
s=s[:i]+"    const hillH = (x, z) => { const u = Math.max(0, Math.min(40.999, (x + 3200) / 160)), v = Math.max(0, Math.min(35.999, (z + 2800) / 160)), a = Math.floor(u), b = Math.floor(v), f = u - a, g = v - b, q = (i, k) => BAKU_DEM[k * 42 + i], h = (q(a, b) * (1 - f) + q(a + 1, b) * f) * (1 - g) + (q(a, b + 1) * (1 - f) + q(a + 1, b + 1) * f) * g, t = Math.max(0, Math.min(1, (h - 26) / 26)); return h * t * t * (3 - 2 * t); };   /* Stadtgebiet unter ~26 m bleibt der flache Stadtboden, darüber die echte Höhe (vorher erfundene Glockenhügel) */\n"+s[j:]
