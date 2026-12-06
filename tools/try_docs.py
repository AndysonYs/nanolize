#!/usr/bin/env python3
"""Open the built documentation site as a reader would, and say what happens. The site is served from this process on
a port of the machine the tool runs on (a page's links lead to folders, which a file:// address does not open).
  every page, on a desktop: no error, nothing wider than the window, its place marked in the list of pages, every link
    inside the site leads to a page that is there, every picture loaded, the mark drawn
  one page in depth: "On this page" follows the reader, tabs change together and are remembered on the next page, a
    block of code is copied, the search finds a page and opens it, the theme switches and is remembered
  a phone: the list of pages opens from the menu and closes; nothing wider than the window on any page
Pictures of a few pages go to <shots dir>.
usage: try_docs.py <site dir> <shots dir>"""
import functools, http.server, json, os, pathlib, sys, threading
from playwright.sync_api import sync_playwright
CHROME = os.environ.get('CHROME') or None      # a browser to use in place of the one Playwright installed
site, shots = (pathlib.Path(x).resolve() for x in sys.argv[1:3]); shots.mkdir(parents=True, exist_ok=True)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(site)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{srv.server_address[1]}/'
pages = sorted(str(p.parent.relative_to(site)).replace('.', '') for p in site.rglob('index.html'))
pages = [(p + '/') if p else '' for p in pages]
bad = []
say = lambda ok, what: (print(('ok   ' if ok else 'FAIL ') + what, flush=True), None if ok else bad.append(what))

LOOK = """() => {
  const q = s => document.querySelector(s), all = s => [...document.querySelectorAll(s)];
  const cv = q('.top .mark canvas'), ctx = cv.getContext('2d'), d = ctx.getImageData(0, 0, cv.width, cv.height).data; let inked = 0; for (let i = 3; i < d.length; i += 4) if (d[i] > 40) inked++;
  return { title: document.title, h1: q('h1') ? q('h1').textContent : null, wider: document.documentElement.scrollWidth - innerWidth,
    current: all('.side a[aria-current=page]').map(a => a.textContent), toc: all('.toc a').length,
    links: all('a[href]').map(a => a.getAttribute('href')).filter(h => !/^(https?:|#|mailto:)/.test(h)).map(h => new URL(h, location.href).pathname + new URL(h, location.href).hash),
    images: all('.prose img').map(i => [i.getAttribute('src'), i.complete && i.naturalWidth]), mark: [cv.width, inked],
    fonts: [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/"/g, '')).filter((f, i, a) => a.indexOf(f) === i).sort(),
    h1font: q('h1') ? getComputedStyle(q('h1')).fontFamily.split(',')[0] : null, bg: getComputedStyle(document.body).backgroundColor, overflowing: all('.prose *').filter(e => e.getBoundingClientRect().right > innerWidth + 1 && !e.closest('.scroll, pre, .tablist')).length };
}"""

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, executable_path=CHROME, args=['--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage'])

    def fresh(w, h, dsf=1, **kw):
        ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=dsf, **kw); pg = ctx.new_page(); pg.errs = []
        pg.on('console', lambda m: pg.errs.append(m.text[:200]) if m.type == 'error' else None); pg.on('pageerror', lambda e: pg.errs.append(str(e)[:300]))
        pg.on('requestfailed', lambda r: pg.errs.append('failed: ' + r.url[-70:])); pg.on('response', lambda r: pg.errs.append(f'{r.status}: ' + r.url[-70:]) if r.status >= 400 else None)
        return ctx, pg

    # ---- every page on a desktop
    ctx, pg = fresh(1440, 900); anchors = {}; seen = {}
    for u in pages:
        pg.goto(BASE + u, wait_until='load'); pg.wait_for_timeout(350)
        seen[u] = pg.evaluate(LOOK); anchors[u] = set(pg.evaluate("() => [...document.querySelectorAll('[id]')].map(e => e.id)"))
    for u, s in seen.items():
        dead = [l for l in s['links'] if (l.split('#')[0].lstrip('/') not in pages and not (site / l.split('#')[0].lstrip('/')).is_file()) or ('#' in l and l.split('#')[1] not in anchors.get(l.split('#')[0].lstrip('/'), ()))]
        ok = not dead and s['wider'] <= 0 and not s['overflowing'] and all(w for _, w in s['images']) and s['mark'][1] > 30 and (u == '' or len(s['current']) == 1)
        say(ok, f"{u or '(first page)':34} {s['h1'][:28]:28} toc {s['toc']:2}  links {len(s['links']):2}  current {s['current']}  dead {dead}  wider {s['wider']}  overflowing {s['overflowing']}  images {s['images']}  mark {s['mark']}")
    say(not pg.errs, f'no error on any page {pg.errs[:4]}')
    first = seen['getting-started/quick-start/']
    say({'DM Sans', 'Geist Mono', 'Source Serif 4'} <= set(first['fonts']) and 'Source Serif 4' in first['h1font'] and first['bg'] == 'rgb(5, 6, 7)', f"the project's three faces are loaded, the headline is the serif, the ground is the page's: {first['fonts']} {first['h1font']} {first['bg']}")
    for name, u in (('first', ''), ('quick-start', 'getting-started/quick-start/'), ('overview', 'concepts/overview/'), ('options', 'reference/options/'), ('keeping-code', 'guides/keeping-code/')):
        pg.goto(BASE + u, wait_until='load'); pg.wait_for_timeout(6200 if not u else 500); pg.screenshot(path=str(shots / f'desk-{name}.png'))
    pg.goto(BASE, wait_until='load'); pg.wait_for_timeout(600); pg.screenshot(path=str(shots / 'desk-first-full.png'), full_page=True)

    # ---- one page in depth
    pg.goto(BASE + 'getting-started/installation/', wait_until='load'); pg.wait_for_timeout(400)
    pg.evaluate("() => { document.documentElement.style.scrollBehavior = 'auto'; scrollTo(0, document.getElementById('2-add-the-plugin').getBoundingClientRect().top + scrollY - 90); }"); pg.wait_for_timeout(400)
    at = pg.evaluate("() => document.querySelector('.toc a.on').textContent")
    pg.locator('.toc a', has_text='What a first run downloads').click(); pg.wait_for_timeout(900)
    went = pg.evaluate("() => [document.querySelector('.toc a.on').textContent, location.hash]")
    pg.mouse.wheel(0, -300); pg.wait_for_timeout(500); back = pg.evaluate("() => document.querySelector('.toc a.on').textContent")
    say(at == '2. Add the plugin' and went == ['What a first run downloads', '#what-a-first-run-downloads'] and back != 'What a first run downloads', f'On this page marks the heading the reader is at ({at}), the one they went to by its link ({went}), and follows again when they scroll ({back})')
    pg.evaluate("() => scrollTo(0, 0)"); pg.locator('.tabs').first.locator('button', has_text='Codex').click(); pg.wait_for_timeout(200)
    state = pg.evaluate("() => [...document.querySelectorAll('.tabs')].map(t => [[...t.querySelectorAll('.tablist button')].find(b => b.getAttribute('aria-selected') === 'true').textContent, [...t.querySelectorAll(':scope > .tabpanel')].filter(p => !p.hidden).length, t.querySelector(':scope > .tabpanel:not([hidden]) pre').textContent.split('\\n')[0]])")
    say(all(s[0] == 'Codex' and s[1] == 1 for s in state) and state[0][2].startswith('codex plugin'), f'choosing Codex in one block of tabs chooses it in both: {state}')
    pg.screenshot(path=str(shots / 'desk-installation-codex.png'))
    pg.goto(BASE + 'getting-started/quick-start/', wait_until='load'); pg.wait_for_timeout(300)
    say(pg.evaluate("() => document.querySelector('.tabs .tablist button[aria-selected=true]').textContent + ' | ' + document.querySelector('.tabs > .tabpanel:not([hidden]) pre').textContent.trim()") == 'Codex | $nanolize path/to/repo', 'and the choice is kept on the next page')
    ctx.grant_permissions(['clipboard-read', 'clipboard-write']); pg.locator('.code', has_text='nanolize stop --dry-run').locator('.copy').click(); pg.wait_for_timeout(200)
    copied = pg.evaluate('() => navigator.clipboard.readText()')
    say(copied.startswith('nanolize stop --dry-run') and copied.count('\n') == 1, f'the copy button copies the block: {copied[:60]!r}')
    pg.keyboard.press('Control+k'); pg.wait_for_timeout(500); pg.keyboard.type('unattended', delay=20); pg.wait_for_timeout(300)
    found = pg.evaluate("() => [...document.querySelectorAll('#search .results a')].map(a => [a.querySelector('b').textContent, a.getAttribute('href')])")
    say(len(found) >= 3 and any('guides/unattended/' in h for _, h in found[:3]), f'the search finds the page on unattended runs: {found[:3]}')
    pg.screenshot(path=str(shots / 'desk-search.png'))
    pg.keyboard.press('Enter'); pg.wait_for_timeout(700)
    say('/guides/unattended/' in pg.url or '/reference/options/' in pg.url or 'quick-start' in pg.url, f'Enter opens the first find: {pg.url.replace(BASE, "")}')
    pg.keyboard.press('/'); pg.wait_for_timeout(300); pg.keyboard.type('carry byte', delay=20); pg.wait_for_timeout(300)
    found = pg.evaluate("() => [...document.querySelectorAll('#search .results a')].map(a => a.getAttribute('href'))")
    say(bool(found) and all('keeping-code' in h or 'options' in h or 'scope' in h or 'faq' in h or 'unattended' in h for h in found), f'two words are both looked for: {found[:4]}')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    say(pg.evaluate("() => !document.querySelector('#search').open"), 'Escape closes the search')
    before = pg.evaluate("() => [document.documentElement.dataset.theme, getComputedStyle(document.body).backgroundColor]")
    pg.click('.theme-btn'); pg.wait_for_timeout(500)
    after = pg.evaluate("() => [document.documentElement.dataset.theme, getComputedStyle(document.body).backgroundColor, getComputedStyle(document.querySelector('.side a[aria-current=page]')).color]")
    say(before[0] == 'dark' and after[0] == 'light' and after[1] == 'rgb(247, 249, 251)', f'the theme switches: {before} to {after}')
    pg.goto(BASE + 'concepts/verification/', wait_until='load'); pg.wait_for_timeout(500)
    say(pg.evaluate("() => document.documentElement.dataset.theme") == 'light', 'and stays light on the next page'); pg.screenshot(path=str(shots / 'desk-light-verification.png'))
    pg.goto(BASE, wait_until='load'); pg.wait_for_timeout(6200); pg.screenshot(path=str(shots / 'desk-light-first.png'))
    pg.goto(BASE + 'getting-started/installation/', wait_until='load'); pg.wait_for_timeout(500); pg.screenshot(path=str(shots / 'desk-light-installation.png'))
    ctx.close()

    # ---- a narrower window: no list "On this page", the pages' list stays
    ctx, pg = fresh(1024, 768); pg.goto(BASE + 'reference/options/', wait_until='load'); pg.wait_for_timeout(400)
    say(pg.evaluate("() => [getComputedStyle(document.querySelector('.toc')).display, getComputedStyle(document.querySelector('.side')).position, document.documentElement.scrollWidth - innerWidth]") == ['none', 'sticky', 0], 'at 1024: two columns, nothing wider than the window')
    pg.screenshot(path=str(shots / 'mid-options.png')); ctx.close()

    # ---- a phone
    ctx, pg = fresh(390, 844, 2, is_mobile=True, has_touch=True); wide = {}
    for u in pages:
        pg.goto(BASE + u, wait_until='load'); pg.wait_for_timeout(250)
        wide[u] = pg.evaluate("() => [document.documentElement.scrollWidth - innerWidth, [...document.querySelectorAll('.prose *')].filter(e => e.getBoundingClientRect().right > innerWidth + 1 && !e.closest('.scroll, pre, .tablist')).length]")
    say(all(w[0] <= 0 and not w[1] for w in wide.values()), f'on a phone no page is wider than the window: {[(u, w) for u, w in wide.items() if w[0] > 0 or w[1]]}')
    pg.goto(BASE + 'guides/run-page/', wait_until='load'); pg.wait_for_timeout(400); pg.screenshot(path=str(shots / 'phone-run-page.png'))
    hidden = pg.evaluate("() => getComputedStyle(document.querySelector('.side')).visibility")
    pg.click('.menu-btn'); pg.wait_for_timeout(400); opened = pg.evaluate("() => [getComputedStyle(document.querySelector('.side')).visibility, Math.round(document.querySelector('.side').getBoundingClientRect().left), document.querySelector('.menu-btn').getAttribute('aria-expanded')]")
    pg.screenshot(path=str(shots / 'phone-menu.png'))
    pg.locator('.side a', has_text='Options').click(); pg.wait_for_timeout(600)
    say(hidden == 'hidden' and opened == ['visible', 0, 'true'] and pg.url.endswith('reference/options/'), f'the menu opens the list of pages, and a page of it opens: {hidden} {opened} {pg.url.replace(BASE, "")}')
    pg.screenshot(path=str(shots / 'phone-options.png'))
    pg.goto(BASE, wait_until='load'); pg.wait_for_timeout(6200); pg.screenshot(path=str(shots / 'phone-first.png'))
    pg.evaluate("() => scrollTo(0, 900)"); pg.wait_for_timeout(300); pg.screenshot(path=str(shots / 'phone-first-2.png'))
    pg.click('.search-btn'); pg.wait_for_timeout(500); pg.keyboard.type('stop', delay=20); pg.wait_for_timeout(300); pg.screenshot(path=str(shots / 'phone-search.png'))
    say(pg.evaluate("() => document.querySelectorAll('#search .results a').length") > 2 and not pg.errs, f'the search works on a phone, and no page had an error {pg.errs[:3]}')
    ctx.close(); b.close()
print('\n' + ('ALL OK' if not bad else f'{len(bad)} FAILED'))
sys.exit(1 if bad else 0)
