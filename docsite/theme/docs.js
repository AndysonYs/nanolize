/* What the documentation pages do: the theme, the menu on a narrow window, the place in "On this page", the copy
   buttons, the tabs (one choice for all of them, remembered), the search, and the night sky of the first page.
   Everything here is an addition: a page without this script still reads from top to bottom. */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement, ROOT = root.dataset.root || '';
  const keep = { get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} } };

  /* ---- theme: dark unless the reader chose light; the mark is drawn again in the theme's greens ---- */
  const themeBtn = $('.theme-btn');
  if (themeBtn) themeBtn.addEventListener('click', () => {
    const next = root.dataset.theme === 'light' ? 'dark' : 'light'; root.dataset.theme = next; keep.set('nz-docs-theme', next);
    dispatchEvent(new Event('resize'));
  });

  /* ---- the menu, where the list of pages is off the window ---- */
  const side = $('.side'), menuBtn = $('.menu-btn'); let scrim = null;
  const closeMenu = () => { if (!side) return; side.classList.remove('open'); menuBtn && menuBtn.setAttribute('aria-expanded', 'false'); if (scrim) { scrim.remove(); scrim = null; } };
  if (side && menuBtn) menuBtn.addEventListener('click', () => {
    if (side.classList.contains('open')) return closeMenu();
    side.classList.add('open'); menuBtn.setAttribute('aria-expanded', 'true');
    scrim = document.createElement('div'); scrim.className = 'scrim'; scrim.addEventListener('click', closeMenu); document.body.append(scrim);
    const cur = $('a[aria-current=page]', side); (cur || $('a', side)).focus({ preventScroll: true });
  });
  addEventListener('keydown', e => { if (e.key === 'Escape' && side && side.classList.contains('open')) { closeMenu(); menuBtn.focus(); } });
  const cur = side && $('a[aria-current=page]', side); if (cur && side.scrollHeight > side.clientHeight) side.scrollTop = cur.offsetTop - side.clientHeight / 2;

  /* ---- "On this page": the heading the reader is at ---- */
  const tocLinks = $$('.toc a');
  if (tocLinks.length) {
    const heads = tocLinks.map(a => document.getElementById(decodeURIComponent(a.hash.slice(1)))).filter(Boolean);
    let chosen = -1;      // a heading the reader went to by its link stays marked until they scroll by themselves: near the page's end it cannot reach the top
    const mark = () => {
      const line = 110; let on = 0;
      heads.forEach((h, i) => { if (h.getBoundingClientRect().top <= line) on = i; });
      if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) on = heads.length - 1;
      if (chosen >= 0) on = chosen;
      tocLinks.forEach((a, i) => a.classList.toggle('on', i === on));
    };
    tocLinks.forEach((a, i) => a.addEventListener('click', () => { chosen = i; mark(); }));
    for (const ev of ['wheel', 'touchmove', 'keydown']) addEventListener(ev, () => { chosen = -1; }, { passive: true });
    let tick = 0; addEventListener('scroll', () => { if (!tick) tick = requestAnimationFrame(() => { tick = 0; mark(); }); }, { passive: true }); mark();
  }

  /* ---- copy a block of code ---- */
  $$('.code .copy').forEach(b => b.addEventListener('click', async () => {
    const text = $('pre', b.closest('.code')).innerText.replace(/\n$/, '');
    try { await navigator.clipboard.writeText(text); b.textContent = 'copied'; } catch (e) { b.textContent = 'select and copy'; }
    setTimeout(() => { b.textContent = 'copy'; }, 1600);
  }));

  /* ---- tabs: choosing an agent in one place chooses it everywhere, and on the next page ---- */
  const pick = label => {
    $$('.tabs').forEach(t => {
      const tabs = $$('.tablist button', t), i = tabs.findIndex(b => b.textContent === label); if (i < 0) return;
      tabs.forEach((b, k) => { b.setAttribute('aria-selected', k === i); b.tabIndex = k === i ? 0 : -1; });
      $$(':scope > .tabpanel', t).forEach((p, k) => { p.hidden = k !== i; });
    });
  };
  $$('.tabs').forEach(t => {
    const tabs = $$('.tablist button', t);
    tabs.forEach((b, i) => {
      b.addEventListener('click', () => { const y = b.getBoundingClientRect().top; pick(b.textContent); keep.set('nz-docs-tab', b.textContent); scrollBy(0, b.getBoundingClientRect().top - y); });
      b.addEventListener('keydown', e => { const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (!d) return; e.preventDefault(); const n = tabs[(i + d + tabs.length) % tabs.length]; n.click(); n.focus(); });
    });
  });
  const saved = keep.get('nz-docs-tab'); if (saved) pick(saved);

  /* ---- search: the index is fetched when the search is first opened ---- */
  const dlg = $('#search'), input = dlg && $('input', dlg), list = dlg && $('.results', dlg); let index = null, loading = null, on = 0;
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const load = () => loading || (loading = new Promise(done => { const s = document.createElement('script'); s.src = ROOT + 'assets/search-index.js'; s.onload = () => { index = window.__nzDocsIndex || []; done(); }; s.onerror = () => { index = []; done(); }; document.head.append(s); }));
  const show = () => {
    const q = input.value.trim().toLowerCase(), terms = q.split(/\s+/).filter(Boolean);
    if (!terms.length) { list.innerHTML = '<p class="hint">Type to search the documentation. Try “unattended”, “carry” or “stop”.</p>'; return; }
    const hits = [];
    for (const e of index) {
      const t = e.t.toLowerCase(), h = e.h.toLowerCase(), x = e.x.toLowerCase(); let score = 0, ok = true;
      for (const w of terms) { const s = (h.includes(w) ? 8 : 0) + (t.includes(w) ? 5 : 0) + (x.includes(w) ? 1 : 0); if (!s) { ok = false; break; } score += s + (h.startsWith(w) || t.startsWith(w) ? 2 : 0); }
      if (ok) hits.push([score + (e.h ? 0 : 1), e]);      // of two equal finds, the page itself before one of its sections
    }
    hits.sort((a, b) => b[0] - a[0]); on = 0;
    const lit = s => { let out = esc(s); for (const w of terms) out = out.replace(new RegExp('(' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig'), '<mark>$1</mark>'); return out; };
    const cut = x => { const i = Math.max(0, x.toLowerCase().indexOf(terms[0]) - 50); return (i ? '… ' : '') + x.slice(i, i + 170); };
    list.innerHTML = hits.length ? hits.slice(0, 12).map(([, e], i) => `<a href="${ROOT}${e.u}"${i ? '' : ' class="on"'}><b>${lit(e.h || e.t)}${e.h ? ` <em>· ${esc(e.t)}</em>` : ''}</b><span>${lit(cut(e.x))}</span></a>`).join('') : `<p class="hint">Nothing found for “${esc(input.value.trim())}”.</p>`;
  };
  const open = () => { if (!dlg || dlg.open) return; closeMenu(); dlg.showModal(); input.value = ''; list.innerHTML = '<p class="hint">Loading…</p>'; load().then(show); input.focus(); };
  if (dlg) {
    $$('.search-btn').forEach(b => b.addEventListener('click', open));
    addEventListener('keydown', e => {
      if ((e.key === 'k' && (e.metaKey || e.ctrlKey)) || (e.key === '/' && !/^(INPUT|TEXTAREA)$/.test(document.activeElement.tagName) && !dlg.open)) { e.preventDefault(); open(); }
    });
    input.addEventListener('input', () => index && show());
    input.addEventListener('keydown', e => {
      const items = $$('a', list); if (!items.length) return;
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); on = (on + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length; items.forEach((a, i) => a.classList.toggle('on', i === on)); items[on].scrollIntoView({ block: 'nearest' }); }
      else if (e.key === 'Enter') { e.preventDefault(); location.href = items[on].href; }
    });
    dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
    list.addEventListener('click', e => { if (e.target.closest('a')) dlg.close(); });
    if (/Mac|iPhone|iPad/.test(navigator.platform)) $$('.search-btn kbd').forEach(k => { k.textContent = '⌘ K'; });
  }

  /* ---- the first page's night sky: the project page's stars, still ---- */
  const sky = $('.hero .sky');
  if (sky) {
    const draw = () => {
      const w = sky.clientWidth, h = sky.clientHeight, dpr = Math.min(devicePixelRatio || 1, 2); if (!w || !h) return;
      sky.width = w * dpr; sky.height = h * dpr; const c = sky.getContext('2d'); c.scale(dpr, dpr);
      let s = 20261129; const R = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
      const glow = c.createRadialGradient(w * .8, h * 1.2, 0, w * .8, h * 1.2, Math.max(w, h) * .8); glow.addColorStop(0, 'rgba(118,185,0,.16)'); glow.addColorStop(.55, 'rgba(118,185,0,.04)'); glow.addColorStop(1, 'rgba(118,185,0,0)');
      c.fillStyle = glow; c.fillRect(0, 0, w, h);
      const n = Math.round(w * h / 1100);
      for (let i = 0; i < n; i++) {
        const x = R() * w, y = R() * h, k = R(), big = k > .93, r = big ? .9 + R() * .7 : .35 + R() * .55, a = big ? .55 + R() * .4 : .12 + R() * .38, tint = ['230,236,255', '214,226,255', '255,244,232'][Math.floor(R() * 3)];
        if (big) { const g = c.createRadialGradient(x, y, 0, x, y, r * 6); g.addColorStop(0, `rgba(${tint},${a * .35})`); g.addColorStop(1, `rgba(${tint},0)`); c.fillStyle = g; c.beginPath(); c.arc(x, y, r * 6, 0, 6.2832); c.fill(); }
        c.fillStyle = `rgba(${tint},${a})`; c.beginPath(); c.arc(x, y, r, 0, 6.2832); c.fill();
      }
    };
    draw(); let wait; addEventListener('resize', () => { clearTimeout(wait); wait = setTimeout(draw, 200); });
  }
})();
