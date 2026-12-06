/* The demos that can be handled (design 21). One script for the homepage and for a repository's own page: both carry
   the same frames, and this is put into each of them when the site is built (dev/versions.py, the mark live-js).
   Nothing here is needed to read a frame: without it the pictures stand at their middle, the first question stands
   answered, and the two frames that run code show the figures they showed before.
     [data-swp]   two renders of one view under a line that can be dragged (an <input type=range> over the picture,
                  so it also answers to the keyboard); buttons choose the method and the view (nerfstudio), or the
                  model and the photograph (detectron2, where the page also counts the pixels in which the two differ).
     [data-chat]  recorded questions and the two programs' recorded answers, written out side by side, word by word.
     [data-rx]    the same small React app twice, on the original react package and on the rewritten one. What is done
                  in one is done in the other, and after each step the two documents are compared.
     [data-rea]   the header reader, the original's and the rewritten one, run here on a sample or on a file of the
                  visitor's own (read in this window, sent nowhere), their answers side by side.
     [data-vid]   the original's video and the nano's, of the same prompts and seed, in one film (design 24; until then
                  two films kept in step by this script, which a phone played in jerks). It starts by itself when
                  it is seen and stops when it is not. At its end it is followed by the next mode's, until a visitor
                  chooses a mode.
     [data-io]    the same input given to the original and to the nano code (design 26): the answers that were
                  recorded for it, side by side, the inputs taking turns until a visitor chooses one.
   [data-rea] and [data-rx] load their code when their frame is first seen: results/<name>/img/*.js, built from the two trees. */
(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const seen = (el, fn) => new IntersectionObserver(es => es.forEach(e => fn(e.isIntersecting)), { threshold: .15 }).observe(el);
  const first = (el, fn) => { const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); fn(); } }, { rootMargin: '200px' }); io.observe(el.parentElement); };      // the frame's half: the part itself is not shown until its code is there
  const load = src => new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.appendChild(s); });
  const press = (all, one) => all.forEach(b => b.setAttribute('aria-pressed', b === one));
  const n = v => v.toLocaleString('en-US');

  /* ---- two renders under a line ---- */
  $$('[data-swp]').forEach(root => {
    const view = root.querySelector('.swp-view'), range = view.querySelector('input'), at = root.dataset.swp, psnr = JSON.parse(root.dataset.psnr), alt = JSON.parse(root.dataset.alt);
    const ms = $$('button[data-m]', root), vs = $$('button[data-v]', root); let m = ms[0].dataset.m, v = vs[0].dataset.v;
    const hold = () => view.classList.remove('auto');
    range.addEventListener('input', () => { hold(); view.style.setProperty('--x', range.value + '%'); });
    range.addEventListener('pointerdown', hold); range.addEventListener('keydown', hold);
    root.addEventListener('click', e => { const b = e.target.closest('button[data-m],button[data-v]'); if (!b) return;
      if (b.dataset.m) { m = b.dataset.m; press(ms, b); } else { v = b.dataset.v; press(vs, b); }
      const p = psnr[m + '-' + v] || psnr[m];      // the figures and names of this method on this view, or of the method on every view
      $$('img[data-k]', root).forEach(i => { i.src = i.dataset.per === 'v' ? `${at}${v}-${i.dataset.k}.webp` : `${at}${m}-${v}-${i.dataset.k}.webp`; i.alt = alt[i.dataset.k].replace('%m', p[2]).replace('%p', p[3] || ''); });      // data-per="v": a picture of the view alone, the same for every method
      root.querySelector('[data-p=o]').textContent = p[0]; root.querySelector('[data-p=n]').textContent = p[1]; });
    /* canvas[data-diff] (detectron2): the pixels in which the two pictures under the line differ, white on black, and
       how many they are, counted here from the pictures as this page shows them. Where the browser will not let a
       page read its pictures (a page opened from a file), the count the experiment found stays. */
    const cv = root.querySelector('canvas[data-diff]'), told = root.querySelector('[data-d]'), none = root.querySelector('[data-same]'), pair = ['orig', 'nano'].map(k => view.querySelector(`img[data-k=${k}]`));
    const diff = () => { const [a, b] = pair; if (!(a.complete && b.complete && a.naturalWidth && a.naturalWidth === b.naturalWidth && a.naturalHeight === b.naturalHeight)) return;
      try { const w = a.naturalWidth, h = a.naturalHeight, px = i => { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.drawImage(i, 0, 0); return g.getImageData(0, 0, w, h).data; };
        const p = px(a), q = px(b); cv.width = w; cv.height = h; const g = cv.getContext('2d'), out = g.createImageData(w, h), o = out.data; let d = 0;
        for (let k = 0; k < p.length; k += 4) { const x = p[k] !== q[k] || p[k + 1] !== q[k + 1] || p[k + 2] !== q[k + 2]; if (x) d++; o[k] = o[k + 1] = o[k + 2] = x ? 255 : 0; o[k + 3] = 255; }
        g.putImageData(out, 0, 0); told.textContent = `${n(d)} of ${n(w * h)}`; none.hidden = d > 0; } catch (e) {} };
    if (cv) { pair.forEach(i => i.addEventListener('load', diff)); diff(); }
    if (!still) view.classList.add('auto');
  });

  /* ---- recorded answers, written out ---- */
  $$('[data-chat]').forEach(root => {
    const turns = JSON.parse(root.dataset.chat), at = root.dataset.at, q = root.querySelector('[data-q]'), pic = root.querySelector('.chat-q img'), who = root.querySelector('[data-who]'),
      a = $$('[data-a]', root), s = $$('[data-s]', root), tabs = $$('.seg button', root);
    let i = 0, timer = 0, on = false, begun = false;
    const show = (k, whole) => { i = k; const t = turns[k], words = t.a.match(/\S+\s*/g); let c = whole ? words.length : 0; clearTimeout(timer);
      q.textContent = t.q; who.textContent = t.who; pic.hidden = !t.img; if (t.img) { pic.src = at + t.img; pic.alt = t.alt; }
      s.forEach((el, j) => { el.textContent = t.speed[j]; }); press(tabs, tabs[k]); root.classList.remove('done');
      const step = () => { const text = words.slice(0, c).join(''); a.forEach(p => { p.textContent = text; });
        if (c < words.length) { c++; timer = setTimeout(step, 64); } else { root.classList.add('done'); if (!still && on) timer = setTimeout(() => show((i + 1) % turns.length), 3800); } };
      step(); };
    tabs.forEach((b, k) => b.addEventListener('click', () => show(k, still)));
    seen(root, vis => { on = vis; if (still) return; clearTimeout(timer); if (vis) { if (begun) timer = setTimeout(() => show((i + 1) % turns.length), 1600); else { begun = true; show(0); } } });
  });

  /* ---- the same input, given to the original and to the nano code (design 26) ----
     What each answered was recorded (nanolize-exp/lang-verify) and is in the block as JSON: for each input its text
     (i), a line on what is asked (w), the original's answer (o) and, only where it differs, the nano code's (n). An
     answer that moves (a progress bar, text as it is generated) has its frames (f, and g where the nano code's
     differ), which are played in both halves in step. The inputs take turns while the block is seen, until a
     visitor chooses one. */
  $$('[data-io]').forEach(root => {
    const data = JSON.parse(root.querySelector('script[type="application/json"]').textContent), picks = $$('.io-pick button', root);
    const inp = root.querySelector('.io-in pre'), what = root.querySelector('.io-in em'), outs = $$('.ab pre', root), eq = root.querySelector('.eq'), said = eq.querySelector('span');
    let at = 0, timer = 0, frame = 0, chosen = false, on = false, playing = false;      // playing: an answer that moves is on its way
    const put = (a, b) => { outs[0].textContent = a; outs[1].textContent = b; };
    const show = (i, whole) => {
      at = i; clearTimeout(frame); const c = data[i], nano = 'n' in c ? c.n : c.o, same = c.o === nano; press(picks, picks[i]);
      inp.textContent = c.i; what.textContent = c.w; inp.scrollTop = 0; outs.forEach(p => { p.scrollTop = 0; });
      const done = () => { playing = false; put(c.o, nano); eq.className = 'eq m ' + (same ? 'ok' : 'bad'); said.textContent = same ? 'identical, byte for byte' : 'the two answers differ'; };
      if (!c.f || whole) return done();
      let k = 0; playing = true; eq.className = 'eq m'; said.textContent = 'running on both';
      const step = () => { put(c.f[k], (c.g || c.f)[k]); frame = setTimeout(++k < c.f.length ? step : done, c.ms); }; step();
    };
    const turn = () => { clearTimeout(timer); if (chosen || still || !on || data.length < 2) return; const c = data[at];
      timer = setTimeout(() => { show((at + 1) % data.length); turn(); }, c.f ? c.f.length * c.ms + 2600 : 4200); };
    picks.forEach((b, i) => b.addEventListener('click', () => { chosen = true; clearTimeout(timer); show(i, still); }));
    seen(root, vis => { on = vis; clearTimeout(timer); if (still) return;      // seen again: the input it stood at is shown from its beginning, unless it is moving already
      if (vis) { if (!playing) show(at); turn(); } else { clearTimeout(frame); playing = false; } });
  });

  /* ---- the original's video and the nano's, one film ---- */
  $$('[data-vid]').forEach(root => {
    const at = root.dataset.vid, modes = JSON.parse(root.dataset.modes), v = root.querySelector('video'), tabs = $$('.seg button', root), line = root.querySelector('.vid-line'), range = line.querySelector('input'),
      play = root.querySelector('.vid-play'), clock = root.querySelector('[data-t]'), which = root.querySelector('[data-w]'), said = root.querySelector('[data-q]'), db = root.querySelector('[data-db]'), box = root.closest('.case');
    const mmss = t => `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, '0')}`;
    let k = 0, want = !still, vis = false, got = '', raf = 0, part = -1, chosen = false, from = 0;      // chosen: a visitor picked the mode, so it is played again and again
    v.removeAttribute('controls'); v.muted = true; $$('source', v).forEach(el => el.remove());      // the script's own line and button stand for the browser's controls
    /* The film has two shapes: the two videos side by side, and one above the other (lighter) where the frame is as
       narrow as a phone's. Which one is the frame's width, as in the style sheet's container rule. */
    const shape = () => root.clientWidth && root.clientWidth < 470 ? 'tall' : 'wide';
    const len = () => v.duration || modes[k].s;
    const busy = on => { root.classList.toggle('loading', on); if (box) box.toggleAttribute('data-busy', on); };      // the homepage's turns wait for a panel that says so
    const paint = () => { const m = modes[k], t = Math.min(v.currentTime || from, len()), p = m.cuts.filter(c => c <= t + .01).length;
      line.style.setProperty('--t', 100 * t / len() + '%'); range.value = Math.round(1000 * t / len()); clock.textContent = `${mmss(t)} / ${mmss(m.s)}`;
      if (p !== part) { part = p; which.textContent = m.said.length > 1 ? `prompt ${p + 1} of ${m.said.length}` : 'one prompt'; said.textContent = m.said[p]; } };
    const fetch1 = () => { const sh = shape(); if (got === sh) return; got = sh; v.preload = 'auto'; v.src = `${at}${modes[k].k}-${sh}.mp4`; v.load(); };
    /* The film is told to play at once: a phone's browser fetches nothing before that. Where the browser will not
       start a film by itself (a phone saving power), the button is left to the visitor. */
    const start = () => v.play().catch(e => { if (e && e.name === 'NotAllowedError' && want) { want = false; run(); } });
    const run = () => { cancelAnimationFrame(raf); root.classList.toggle('playing', want); play.setAttribute('aria-label', want ? 'Pause' : 'Play');
      if (!(want && vis)) { v.pause(); busy(false); paint(); return; }
      fetch1(); if (v.paused) { busy(v.readyState < 3); start(); }
      const step = () => { paint(); raf = requestAnimationFrame(step); }; step(); };
    const set = (j, t) => { k = j; got = ''; part = -1; from = t || 0; const m = modes[j], sh = shape(); press(tabs, tabs[j]); db.textContent = m.db; line.style.setProperty('--s', m.s);
      $$('i', line).forEach(el => el.remove()); m.cuts.forEach(c => { const el = document.createElement('i'); el.style.setProperty('--at', 100 * c / m.s + '%'); line.insertBefore(el, range); });
      root.dataset.shape = sh; v.pause(); v.removeAttribute('src'); v.poster = `${at}${m.k}-${sh}.webp`; v.setAttribute('aria-label', m.alt); v.load(); run(); };
    const toggle = () => { want = !want; run(); };
    v.addEventListener('loadedmetadata', () => { if (from) { v.currentTime = from; from = 0; } });
    v.addEventListener('waiting', () => { if (want && vis) busy(true); });
    ['playing', 'canplay', 'seeked'].forEach(type => v.addEventListener(type, () => { if (v.readyState > 2) busy(false); }));
    v.addEventListener('ended', () => { if (!chosen && modes.length > 1) set((k + 1) % modes.length); else { v.currentTime = 0; if (want && vis) start(); } });
    tabs.forEach((el, j) => el.addEventListener('click', () => { want = true; chosen = true; set(j); }));
    play.addEventListener('click', toggle); v.addEventListener('click', toggle);
    range.addEventListener('input', () => { fetch1(); const t = range.value / 1000 * len(); if (v.readyState) v.currentTime = t; else from = t; paint(); });
    seen(root, x => { vis = x; run(); });
    if (window.ResizeObserver) new ResizeObserver(() => { if (root.dataset.shape !== shape()) set(k, v.currentTime); }).observe(root);      // the frame went from wide to narrow or back: the film's other shape, at the same moment
    set(0);
  });

  /* ---- one app on two react packages ---- */
  $$('[data-rx]').forEach(root => first(root, () => {
    const at = root.dataset.rx, panes = $$('.rxl-app', root), eq = root.querySelector('.eq'), say = eq.querySelector('span');
    Promise.all([load(at + 'react-orig.js'), load(at + 'react-nano.js')]).then(async () => {
      const R = window.__nanolizeReact, libs = [R.orig, R.nano];
      await Promise.all(libs.map((lib, k) => lib.mount(panes[k])));
      root.classList.add('on');
      let steps = 0;
      const check = async () => { await Promise.all(libs.map((lib, k) => lib.settled(panes[k]))); const same = panes[0].innerHTML === panes[1].innerHTML; eq.className = 'eq m ' + (same ? 'ok' : 'bad');
        say.textContent = same ? (steps ? `the two documents are identical after ${n(steps)} ${steps === 1 ? 'action' : 'actions'}` : 'the two documents are identical') : 'the two documents differ'; };
      /* what a visitor does in one app (the bundle says it: a letter typed, a task added or ticked, a filter chosen) is done in the other through that app's own handlers */
      libs.forEach((lib, k) => lib.onAction(panes[k], action => { libs[1 - k].act(panes[1 - k], action); if (action.type !== 'draft') steps++; check(); }));
      check();
    }).catch(() => {});      // the frame keeps the figures it had
  }));

  /* ---- the header reader, here ---- */
  $$('[data-rea]').forEach(root => first(root, () => {
    const at = root.dataset.rea, pick = root.querySelector('.rl-pick'), hex = root.querySelector('.rl-hex code'), name = root.querySelector('.rl-hex span'),
      outs = $$('.ab [data-o]', root), eq = root.querySelector('.eq'), say = eq.querySelector('span'), file = root.querySelector('input[type=file]'), drop = root.querySelector('.rl-drop');
    const words = r => r.says || ['not read', String(r.error || '')];      // what each bundle's driver says of its own tree's answers: a headline and the line under it
    Promise.all([load(at + 'rea-orig.js'), load(at + 'rea-nano.js'), load(at + 'rea-samples.js')]).then(() => {
      const R = window.__nanolizeRea, libs = [R.orig, R.nano], samples = R.samples; let timer = 0, k = -1, hands = false;
      const read = (bytes, size, label) => { const res = libs.map(lib => { try { return lib.read(bytes, size, 'x64'); } catch (err) { return { ok: false, error: 'the reader threw: ' + err.message }; } });
        hex.textContent = [...bytes.slice(0, 16)].map(b => b.toString(16).padStart(2, '0').toUpperCase()).join(' '); name.textContent = `${label} · ${n(size)} bytes`;
        res.forEach((r, j) => { const [a, b] = words(r); outs[j].querySelector('b').textContent = a; outs[j].querySelector('span:not(.k)').textContent = b; outs[j].classList.toggle('no', !r.ok); });
        const same = JSON.stringify(res[0]) === JSON.stringify(res[1]); eq.className = 'eq m ' + (same ? 'ok' : 'bad'); say.textContent = same ? 'the two answers are identical, field for field' : 'the two answers differ'; };
      const heads = samples.map(s => Uint8Array.from(atob(s.head), c => c.charCodeAt(0)));
      const chips = samples.map((s, j) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = s.name.replace(/^jq-|\.exe$/g, ''); b.title = `${s.name}: ${s.label}`; b.setAttribute('aria-pressed', 'false'); pick.insertBefore(b, drop);
        b.addEventListener('click', () => { hands = true; clearTimeout(timer); go(j); }); return b; });
      const go = j => { k = j; press(chips, chips[j]); read(heads[j], samples[j].size, samples[j].name); };
      const own = async f => { if (!f) return; hands = true; clearTimeout(timer); press(chips, null); const bytes = new Uint8Array(await f.slice(0, 1 << 24).arrayBuffer()); read(bytes, f.size, 'your file'); };
      file.addEventListener('change', () => own(file.files[0]));
      ['dragenter', 'dragover'].forEach(t => root.addEventListener(t, e => { e.preventDefault(); drop.classList.add('over'); }));
      ['dragleave', 'drop'].forEach(t => root.addEventListener(t, e => { e.preventDefault(); drop.classList.remove('over'); }));
      root.addEventListener('drop', e => own(e.dataTransfer.files[0]));
      const turn = () => { go((k + 1) % samples.length); if (!still && !hands) timer = setTimeout(turn, 2600); };
      root.classList.add('on'); go(0);
      if (!still) seen(root, vis => { clearTimeout(timer); if (vis && !hands) timer = setTimeout(turn, 2600); });
    }).catch(() => {});      // the frame keeps the figure it had
  }));
})();
