#!/usr/bin/env python3
"""Look at the project's name on built pages: as the project page sets it.
  no page says "Nanolize" (text, labels, title, description)
  the name beside the mark is "nanolize", upright and bold, in the sans, and is not a .nz
  every .nz is the word "nanolize" in italic: in a serif headline the serif's italic and bold, in a text the sans's
    italic at the text's weight, in the mono the mono slanted by the browser
The site is served from this process (a page's links lead to folders). Pictures go to <shots dir>.
usage: try_name.py <site dir> <shots dir> <page> [<page> ...]      a page is a path under the site; "" is the first page"""
import functools, http.server, json, os, pathlib, sys, threading
from playwright.sync_api import sync_playwright
CHROME = os.environ.get('CHROME') or None      # a browser to use in place of the one Playwright installed
site, shots = (pathlib.Path(x).resolve() for x in sys.argv[1:3]); pages = sys.argv[3:] or ['']; shots.mkdir(parents=True, exist_ok=True)
bad = []
say = lambda ok, what: (print(('ok   ' if ok else 'FAIL ') + what, flush=True), None if ok else bad.append(what))
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(site)); handler.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler); threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{srv.server_address[1]}/'
LOOK = """() => { const fam = e => getComputedStyle(e).fontFamily.split(',')[0].replace(/"/g, '').trim(), st = e => getComputedStyle(e);
  const html = document.documentElement.outerHTML;
  return { capital: (html.match(/Nanolize/g) || []).length, title: document.title, desc: (document.querySelector('meta[name=description]') || {}).content || '',
    wm: [...document.querySelectorAll('.mark .wm, .wm, .wordmark')].map(e => ({ text: e.textContent.trim(), style: st(e).fontStyle, family: fam(e), weight: st(e).fontWeight, nz: !!e.querySelector('.nz') || e.classList.contains('nz') })),
    nz: [...document.querySelectorAll('.nz')].map(e => { const h = e.closest('h1, h2, h3, h4'); return { text: e.textContent, style: st(e).fontStyle, family: fam(e), weight: st(e).fontWeight,
      head: h ? h.tagName : '', headFamily: h ? fam(h) : '', around: h ? st(h).fontWeight : st(e.parentElement).fontWeight, shown: e.getClientRects().length > 0 }; }),
    faces: [...document.fonts].filter(f => f.style === 'italic' && f.status === 'loaded').map(f => f.family.replace(/"/g, '')), wider: document.documentElement.scrollWidth - innerWidth }; }"""
with sync_playwright() as p:
    b = p.chromium.launch(headless=True, executable_path=CHROME, args=['--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage'])
    for w, h, kw, tag in ((1440, 900, {}, 'desk'), (390, 844, {'is_mobile': True, 'has_touch': True}, 'phone')):
        pg = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, **kw).new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        for path in pages:
            pg.goto(base + path, wait_until='load'); pg.wait_for_timeout(900)
            pg.evaluate("() => Promise.all([document.fonts.load('italic 700 30px \"Source Serif 4\"', 'nanolize'), document.fonts.load('italic 400 18px \"DM Sans\"', 'nanolize')])"); pg.wait_for_timeout(400)
            s = pg.evaluate(LOOK); name = f"{tag} {path or '(first page)'}"
            say(s['capital'] == 0 and 'Nanolize' not in s['title'] + s['desc'], f"{name}: nowhere Nanolize; title {s['title']!r}")
            say(len(s['wm']) >= 1 and all(x == {'text': 'nanolize', 'style': 'normal', 'family': 'DM Sans', 'weight': '700', 'nz': False} for x in s['wm']), f"{name}: the name beside the mark is upright, bold, in the sans: {s['wm'][:1]}")
            nz = s['nz']; serif = [z for z in nz if z['head'] and z['headFamily'] == 'Source Serif 4']; mono = [z for z in nz if z['family'] == 'Geist Mono']; sans = [z for z in nz if z['family'] == 'DM Sans']
            say(all(z['text'] == 'nanolize' and z['style'] == 'italic' for z in nz) and len(serif) + len(mono) + len(sans) == len(nz), f"{name}: {len(nz)} times the name in italic ({len(serif)} in a serif headline, {len(sans)} in the sans, {len(mono)} in the mono)")
            say(all(z['family'] == 'Source Serif 4' and z['weight'] == '700' for z in serif) and all(z['weight'] == z['around'] for z in sans), f"{name}: in a serif headline it is the serif's italic and bold; in the sans it has the weight of the text around it {sorted(set((z['family'], z['weight']) for z in nz))}")
            say({'DM Sans'} | ({'Source Serif 4'} if serif else set()) <= set(s['faces']) or not sans, f"{name}: the italic faces are real ones: {sorted(set(s['faces']))}")
            say(s['wider'] <= 0 and not errs, f"{name}: no wider than the window, no error {errs[:1]}")
            pg.screenshot(path=str(shots / f"{tag}-{(path.strip('/') or 'first').replace('/', '-').replace('.html', '')}.png"))
    b.close()
print('\n' + ('ALL OK' if not bad else f'{len(bad)} FAILED'))
sys.exit(1 if bad else 0)
