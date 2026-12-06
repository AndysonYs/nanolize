/* The mark (design 25): candidate n-6-14 of logo/condense.html, "a fat letter condensing into a thin green one".
   A fat, dark, dusty n is the repository as it was; the thin green n inside it, a few stars joined by a line, is what
   nanolize keeps. Its still form (n-S6-14) is the fat letter half condensed: stardust round the thin letter. Its
   moving form (n-D6-14) is the dust falling in until only the thin letter is left.
   This file is that one candidate taken out of the page of candidates, which draws thirty-six marks and thirty
   variations with one script: the lower-case letter, the sixth way (stars joined, in stardust), its fourteenth
   variation (a line of 1.5, four stars and a bright one on the shoulder) and that variation's dust (the lighter one),
   on a dark ground, the fat letter in the dark green. What it draws is what that page draws, value for value: the
   same letter, the same numbers, the same random specks (the two were compared pixel by pixel when this was written).
   The mark is a <canvas data-mark> sized in em and drawn at the size it is shown, so one drawing serves the top bar
   and any larger showing. Where data-intro is set (the homepage) the moving form is played once when the page opens
   and the mark then rests in its still form; a visitor who asked for less motion gets the still form at once.
   Until the script has drawn, the canvas shows a picture of the still form (its background, in the style sheet). */
(() => {
  const BOX = 24, WT = 2.2, WF = 6.6, WO = 9.4;      // the box the letter is drawn in; the weights of the thin letter and of the fat one; where the fat one's haze ends
  const clamp = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t;
  const smooth = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
  const rng = s => () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const rgb = s => { s = s.trim(); if (s[0] === '#') { if (s.length === 4) s = '#' + s[1] + s[1] + s[2] + s[2] + s[3] + s[3]; return [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)); } return s.match(/[\d.]+/g).slice(0, 3).map(Number); };
  const mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];

  /* The letter: a stem to ya, an arch leaving it at yj and coming down into the right stem at yr. w(x, y) is the weight
     at which the letter first covers the point (x, y), so "w <= 6.6" is the fat letter and "w <= 2.2" the thin one.
     to(x, y) is the nearest point of its skeleton; core(c, w) draws it at weight w. */
  const T = (() => {
    const xl = 6.2, xr = 17.8, ya = 6.3, yj = 11.8, yr = 12.3, xm = xl + (xr - xl) * .53, pts = [];
    const c1 = [[xl, yj], [xl, yj - (yj - ya) * .66], [xm - (xm - xl) * .6, ya], [xm, ya]], c2 = [[xm, ya], [xm + (xr - xm) * .62, ya], [xr, yr - (yr - ya) * .64], [xr, yr]];
    for (const [p0, p1, p2, p3] of [c1, c2]) for (let i = 0; i <= 26; i++) { const t = i / 26, u = 1 - t; pts.push([u * u * u * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t * t * t * p3[0], u * u * u * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t * t * t * p3[1]]); }
    const near = (x, y) => {                            // the nearest point of the arch, and how far
      let best = 1e9, bx = 0, by = 0;
      for (let i = 1; i < pts.length; i++) { const [ax, ay] = pts[i - 1], ex = pts[i][0] - ax, ey = pts[i][1] - ay, t = clamp(((x - ax) * ex + (y - ay) * ey) / (ex * ex + ey * ey || 1)), px = ax + ex * t, py = ay + ey * t, d = (x - px) ** 2 + (y - py) ** 2; if (d < best) { best = d; bx = px; by = py; } }
      return [bx, by, Math.sqrt(best)];
    };
    const G = 96, cell = BOX / G, grid = new Float32Array((G + 1) * (G + 1));   // the distance to the arch, kept on a grid
    for (let j = 0; j <= G; j++) for (let i = 0; i <= G; i++) grid[j * (G + 1) + i] = near(i * cell, j * cell)[2];
    const arch = (x, y) => {
      const fx = clamp(x / cell, 0, G - 1e-4), fy = clamp(y / cell, 0, G - 1e-4), i = fx | 0, j = fy | 0, u = fx - i, v = fy - j, k = j * (G + 1) + i;
      return (grid[k] * (1 - u) + grid[k + 1] * u) * (1 - v) + (grid[k + G + 1] * (1 - u) + grid[k + G + 2] * u) * v;
    };
    return {
      xl, xr, ya, pts,
      w(x, y) {
        const over = y > 20 ? y - 20 : 0, yy = y > 20 ? 20 : y;
        return Math.max(Math.min(2 * Math.max(Math.abs(x - xl), ya - yy), yy >= yr ? 2 * Math.abs(x - xr) : 1e9, 2 * arch(x, yy)), WT + 2 * over);
      },
      to(x, y) {
        const ly = clamp(y, ya, 20), ry = clamp(y, yr, 20), a = Math.hypot(x - xl, y - ly), b = Math.hypot(x - xr, y - ry), n = near(x, y);
        return a <= b && a <= n[2] ? [xl, ly] : b <= n[2] ? [xr, ry] : [n[0], n[1]];
      },
      arc(c) { c.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]); },
      core(c, w) {
        c.save(); c.beginPath(); c.rect(-6, -6, 36, 26 + (w - WT) / 2); c.clip();          // the foot is cut flat
        c.lineWidth = w; c.lineCap = 'square'; c.lineJoin = 'round'; c.beginPath(); c.moveTo(xl, 20 + w); c.lineTo(xl, ya);
        c.moveTo(xl, yj); c.bezierCurveTo(c1[1][0], c1[1][1], c1[2][0], c1[2][1], c1[3][0], c1[3][1]); c.bezierCurveTo(c2[1][0], c2[1][1], c2[2][0], c2[2][1], c2[3][0], c2[3][1]); c.lineTo(xr, 20 + w);
        c.stroke(); c.restore();
      },
    };
  })();
  /* How the dust is spread about the letter: near is how close a point is to the thin letter (1 on it, 0 far off), and
     how strongly the dust shows there in the still picture; dens is how much of it there is; fat is the fat letter,
     soft at its edge. */
  const edge = w => w <= WF ? 1 : w < WO ? Math.pow(1 - (w - WF) / (WO - WF), 1.5) : 0;
  const body = w => w <= WT ? 1 : w <= WF ? lerp(1, .6, (w - WT) / (WF - WT)) : .6 * edge(w);
  const near = (x, y) => 1 - clamp((T.w(x, y) - WT) / (WO - WT));
  const dens = (x, y) => body(T.w(x, y));
  const fat = (x, y) => { const w = T.w(x, y); return w <= WF ? 1 : w < WO - .5 ? Math.pow(1 - (w - WF) / (WO - .5 - WF), 1.3) : 0; };

  /* One drawing of the mark, into the context c at px pixels a side from the context's origin. moving: the moving
     form (its dust is another draw of the random specks than the still form's). Returns what paints it:
     still(a) the still form; dust(a) and core(a) its two parts, the dust and the thin letter; paint(p, a) the moving
     form at progress p, from the fat letter (0) to the thin one alone (1). */
  function make(c, px, moving, { green, lime }) {
    const sc = px / BOX, ink = rgb('#4C7614'), gray = .95;      // the fat letter's colour on a dark ground, and how strongly it is laid on
    const R = rng(977 + 6 * 131 + 1 * 17 + (moving ? 7 : 0) + 14 * 1009);      // the candidate's own seed: the sixth way, a letter of one character, the fourteenth variation
    const LUT = Array.from({ length: 13 }, (_, i) => { const m = mix(ink, green, i / 12); return `rgb(${m[0] | 0},${m[1] | 0},${m[2] | 0})`; });
    const col = m => LUT[Math.round(clamp(m) * 12)], hue = g => smooth(.74, .96, g);
    const dot = (x, y, r) => { c.beginPath(); c.arc(x * sc, y * sc, Math.max(r * sc, .55), 0, 6.2832); c.fill(); };
    const letter = (w, a, colour) => { if (a <= 0) return; c.globalAlpha = a; c.fillStyle = c.strokeStyle = colour; c.save(); c.scale(sc, sc); T.core(c, w); c.restore(); };
    const G1 = LUT[12], G2 = `rgb(${lime[0]},${lime[1]},${lime[2]})`;      // the green and the bright green
    const star = (x, y, s) => { c.beginPath(); c.moveTo(x, y - s); c.quadraticCurveTo(x + .14 * s, y - .14 * s, x + s, y); c.quadraticCurveTo(x + .14 * s, y + .14 * s, x, y + s); c.quadraticCurveTo(x - .14 * s, y + .14 * s, x - s, y); c.quadraticCurveTo(x - .14 * s, y - .14 * s, x, y - s); c.fill(); };
    const disc = (x, y, r) => { c.beginPath(); c.arc(x, y, r, 0, 6.2832); c.fill(); };
    /* the thin letter: one line up the stem and over the arch, four stars on it and a bright one on the shoulder */
    const { xl, xr, ya, pts } = T, top = [xl, ya - .5], fl = [xl, 20], fr = [xr, 20], sh = pts[37];
    const thin = () => {
      c.strokeStyle = G1; c.lineWidth = 1.5; c.lineCap = c.lineJoin = 'round'; c.beginPath(); c.moveTo(xl, 20); c.lineTo(top[0], top[1]); T.arc(c); c.lineTo(xr, 20); c.stroke();
      c.fillStyle = G2; for (const [q, r] of [[top, 1.15], [pts[53], 1.15], [fl, 1.1], [fr, 1.1]]) disc(q[0], q[1], r);
      c.fillStyle = G2; star(sh[0], sh[1], 2.4);
    };
    const core = a => { if (a <= 0) return; c.save(); c.globalAlpha = a; c.scale(sc, sc); thin(); c.restore(); };
    const haze = (w, a) => letter(w, a * gray, LUT[0]);      // a faint flat letter under the specks, so the fat letter holds together
    const fading = (p, ga) => haze(lerp(WF, WT, smooth(.08, .8, p)), ga * .2 * (1 - smooth(.45, .85, p)));
    /* specks: where each one starts, and where on the thin letter it lands; the outermost set off first */
    const born = (x, y, jitter = .38) => {
      const [tx0, ty0] = T.to(x, y), a = R() * 6.2832, r = Math.sqrt(R()) * WT * jitter, tx = tx0 + Math.cos(a) * r, ty = ty0 + Math.sin(a) * r;
      const dist = Math.hypot(tx - x, ty - y) || 1e-3, far = clamp(dist / 6);
      return { x, y, tx, ty, dist, k: R(), u: near(x, y), g: near(x, y), ux: (tx - x) / dist, uy: (ty - y) / dist, s: .03 + .46 * (1 - far) + .1 * R(), d: .3 + .14 * far };
    };
    const specks = (n, accept) => { const out = []; let guard = 0; while (out.length < n && guard++ < n * 80) { const x = R() * BOX, y = R() * BOX; if (R() < accept(x, y)) out.push(born(x, y)); } return out; };
    const count = f => Math.round(clamp(px * 4.6, 130, 1150) * f), size = .78;
    const S = moving ? null : specks(count(1.25), dens), D = moving ? specks(count(1.3), fat) : null;
    const rest = ga => { for (const s of S) { c.globalAlpha = Math.min(1, ga * gray * lerp(.3, .95, Math.pow(s.u, 1.1))); c.fillStyle = col(hue(s.g)); dot(s.x, s.y, lerp(.24, .11, s.u) * (.7 + .6 * s.k) * size); } };
    const fly = (p, ga) => {
      for (const d of D) {
        const q = (p - d.s) / d.d; if (q >= 1) { d.on = 0; continue; }
        const e = q <= 0 ? 0 : Math.pow(q, 1.6), sw = Math.sin(Math.PI * e) * d.dist * .2 * (d.k < .5 ? 1 : -1);
        d.cx = lerp(d.x, d.tx, e) - d.uy * sw; d.cy = lerp(d.y, d.ty, e) + d.ux * sw; d.e = e; d.on = 1 - smooth(.8, 1, q);
      }
      for (const d of D) { if (!d.on) continue; c.globalAlpha = Math.min(1, ga * gray * .9 * d.on); c.fillStyle = col(smooth(.3, .95, d.e)); dot(d.cx, d.cy, lerp(.19, .12, d.e) * (.75 + .5 * d.k) * size); }
    };
    const dust = ga => { haze(WF, ga * .13 * .8); haze(WT + (WF - WT) * .545, ga * .1 * .8); rest(ga); };
    return { dust, core, still: ga => { dust(ga); core(ga); }, paint: (p, ga) => { fading(p, ga); core(ga * smooth(.3, .94, p)); fly(p, ga); } };
  }

  /* ---- every mark of the page ---- */
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const mount = cv => {
    const size = cv.clientWidth; if (!size) return;
    const px = Math.round(size * Math.min(window.devicePixelRatio || 1, 3)), c = cv.getContext('2d'), st = getComputedStyle(cv); cv.width = cv.height = px;
    const colours = { green: rgb(st.getPropertyValue('--green-f')), lime: rgb(st.getPropertyValue('--lime')) };
    const S = make(c, px, false, colours), wipe = () => { c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.clearRect(0, 0, px, px); };
    const rest = () => { wipe(); S.still(1); cv.classList.add('live'); };
    if (calm || !cv.hasAttribute('data-intro') || cv._played) return rest();
    /* once, when the page opens: the fat letter stands for a moment, its dust falls in over three seconds until only
       the thin letter is left, and after a second the dust of the still form comes up round it, where the mark rests */
    cv._played = true; const D = make(c, px, true, colours), t0 = performance.now();
    const frame = now => {
      const t = (now - t0) / 1000; if (t >= 5.6 || !cv.isConnected || cv.width !== px) return cv.width === px ? rest() : null;
      wipe(); if (t < 4.7) D.paint(clamp((t - .7) / 3), 1); else { S.dust(smooth(4.7, 5.6, t)); S.core(1); }
      cv.classList.add('live'); requestAnimationFrame(frame);
    };
    requestAnimationFrame(frame);
  };
  const all = () => document.querySelectorAll('canvas[data-mark]').forEach(mount);
  all();
  let wait; addEventListener('resize', () => { clearTimeout(wait); wait = setTimeout(all, 180); });      // another size, or another screen: drawn again at the size it now has
  window.__nanolizeMark = { make, rgb };      // for the check against the page of candidates, and for making the pictures (the browser-tab icon, the picture shown before the script)
})();
