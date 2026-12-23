const ev = window.__stkEval;
ev(String.raw`S.track='rbr'; S.sound=false; S.music=false; window.__X=[]; { const gl = renderer.getContext(), lp = gl.linkProgram.bind(gl), gi = gl.getProgramInfoLog.bind(gl); let ph = 'vor'; const born = new Map();
 gl.linkProgram = p => { born.set(p, ph); lp(p); }; gl.getProgramInfoLog = p => { const t = performance.now(), r = gi(p), dt = performance.now() - t; const pr = renderer.info.programs.find(x => x.program === p); const st = new Error().stack.split('\n').map(z => z.trim().split(' ')[1]).filter(z => z && !/render|setProgram|onFirst|WebGL|^http|getUniforms/i.test(z)).slice(0, 9).join('<');
   window.__X.push([Math.round(dt), ph + '<' + born.get(p), pr ? pr.type + '|' + pr.name + '|' + pr.cacheKey.slice(0, 30).replace(/\s+/g, ' ') + '…' + pr.cacheKey.slice(-110) + '|' + gl.getAttachedShaders(p).map(x => gl.getShaderSource(x).length) : '?', st]); return r; };
 for (const n of ['shaderAnstossen','precompile','warmUpTrack','warmCams','buildTrack']) eval(n+' = (f => function(...a) { const o = ph; ph = n; try { return f.apply(this, a); } finally { ph = o; } })('+n+')'); } 1`);
await window.__race(window.__build('rbr'), 'f1');
return JSON.stringify(ev(String.raw`(() => { const X = window.__X; return [X.filter(x => /warmCams<warmCams|shaderAnstossen<sh|precompile<pre/.test(x[1]) && x[0] > 60).map(x => (x[3] = x[3] || "", x))]; })()`));
