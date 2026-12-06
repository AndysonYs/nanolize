"""Build the project page, in place: the repository's root is what GitHub Pages serves.

usage: python3 dev/versions.py
writes index.html (the page) and results/<name>/index.html (one page for each repository).

The page is the shared page in src/base.html plus the parts of its first screen in src/star/ (meta.json, theme.css,
hero.html, hero.js). It is one self-contained file: its fonts are embedded, nothing is loaded from anywhere else.
build/<name>.html is the page before the document head is added (dev/build.py adds it).
The page's type is the type design's (design/type.css): its tokens are put into the page where src/base.html says
/*@type*/, and the font files the page embeds are the design's own (see FACES below).
The result pages (src/results/): one page for each repository that has a folder there with a meta.json. A result page
is the frame src/results/page.html (top bar, foot, script) round the folder's body.html; meta.json gives its title,
its description and the sections its top bar links to ("nav": [[anchor, label], ...]). It is set in the page's own
rules: the whole stylesheet of src/base.html, the first screen's colours, then src/results/results.css for what only
these pages have.

What the pages show beside themselves is not built and is kept where it is served from, in one copy:
results/<name>/img/ (the pictures, films and demo scripts of that repository's page, which the project page's section
"repos" loads too) and film/ (the film, in three sizes). The build checks that the files a page names outright are
there; a name that a script puts together is not seen.

meta.json: {"title": browser title, "theme": browser chrome colour, "replace": [[old, new], ...],
            "label", "order": its name and place on a switch between first screens (there is one, so no switch)}
            each old text in "replace" must occur exactly once in the shared page"""
import base64, json, pathlib, re, shutil, subprocess, sys
root = pathlib.Path(__file__).resolve().parent.parent
src = root / 'src'
metas = {d.name: json.loads((d / 'meta.json').read_text()) for d in src.iterdir() if (d / 'meta.json').exists()}
names = sorted(metas, key=lambda n: (metas[n].get('order', 9), n))
assert len(names) == 1, f'one first screen is built here (src/star); found {names}'
# Only used while there is more than one version to compare.
SWITCH_CSS = '''
/* ---------- version switch (review aid, shown only while there is more than one version) ---------- */
.vs{display:flex;align-items:center;gap:2px;padding:3px;border-radius:999px;box-shadow:inset 0 0 0 1px rgba(var(--hi),.16);font-size:var(--text-4);line-height:1;color:var(--ink-2);white-space:nowrap}
.vs span{padding:0 6px 0 11px;color:var(--ink-3)}
.vs a{padding:8px 13px;border-radius:999px}
.vs a:hover{color:var(--ink)}
.vs a[aria-current]{background:rgba(var(--hi),.15);color:var(--ink)}
@media (max-width:759px){.vs span{display:none}.nav .wrap{gap:12px}}
'''
# The type design keeps seven font files (design/fonts). The homepage embeds the three it has letters for: the
# Latin range of each family, upright. Embedded, a file costs its size and a third more (base64) on every visit, so
# the other four stay out: the page has no letter of the extended-Latin range (the two -ext files of the sans and
# the mono are 31 and 15 KB, the serif's 101 KB) and sets nothing in italic (130 KB). The build says so if that
# changes. src/fonts holds the three under the short names the page refers to; they are
# copies of the design's files and are refreshed here whenever those change.
FACES = {'source-serif-4-latin-opsz-normal.woff2': 'source-serif-4-latin.woff2',     # design/fonts name: src/fonts name
         'dm-sans-latin-opsz-normal.woff2': 'dm-sans-latin.woff2',
         'geist-mono-latin-wght-normal.woff2': 'geist-mono-latin.woff2'}
for theirs, ours in FACES.items():
    font = (root / 'design' / 'fonts' / theirs).read_bytes()
    if not (src / 'fonts' / ours).exists() or (src / 'fonts' / ours).read_bytes() != font:
        (src / 'fonts' / ours).write_bytes(font); print(f'src/fonts/{ours} refreshed from design/fonts/{theirs}')
def type_design():
    """design/type.css as the homepage takes it: the @font-face rules of the three files it embeds, pointed at
    src/fonts, then the tokens (:root) and font-synthesis, word for word. The roles at the end of type.css (.t-hero,
    .t-label, ...) are left out: the page's own rules say which role each text has, with the tokens."""
    css = (root / 'design' / 'type.css').read_text(); css = css[css.index('@font-face'):css.index('/* ----- roles')]
    out, ranges = ['/* Type: the tokens of the type design, put here from design/type.css when the page is built, and its three\n'
                   '   Latin font files, embedded. To change a family, a size, a line height or a letter spacing, change it there. */'], []
    for line in css.splitlines():
        if line.startswith('@font-face'):
            name = re.search(r'url\(fonts/([^)]+)\)', line).group(1)
            if name not in FACES: continue
            line = line.replace(f'url(fonts/{name})', f'url(../fonts/{FACES[name]})')
            ranges = [tuple(int(v, 16) for v in (r.split('-') * 2)[:2]) for r in re.search(r'unicode-range:([^}]+)', line).group(1).replace('U+', '').split(',')]
        out.append(line)
    assert len([l for l in out if l.startswith('@font-face')]) == len(FACES), 'design/type.css no longer has a rule for each of FACES'
    return '\n'.join(out).strip(), ranges
def foreign(page, ranges):
    """The letters of the page that the embedded files do not have (they would fall to a system font)."""
    return sorted({c for c in re.sub(r'url\(data:[^)]*\)', '', page) if ord(c) > 126 and not any(a <= ord(c) <= b for a, b in ranges)})
def embedded(page, at='../fonts/'):
    """Put the font files into the page itself, so it works from any address and waits on no other host."""
    for path in sorted((src / 'fonts').glob('*.woff2')):
        ref = f'url({at}{path.name})'
        if page.count(ref) == 0 and path.name not in FACES.values(): continue      # design 32: an italic face cut to the name's letters; a page that does not set the name in italic has no rule for it
        assert page.count(ref) == 1, (ref, page.count(ref))
        page = page.replace(ref, 'url(data:font/woff2;base64,' + base64.b64encode(path.read_bytes()).decode() + ')')
    return page
MARK_JS = (src / 'mark.js').read_text().rstrip()                                                # the mark (design 25): drawn by this script, here and in every result page
MARK_STILL = 'data:image/png;base64,' + base64.b64encode((src / 'mark' / 'still.png').read_bytes()).decode()
for name in (sys.argv[1:] or names):
    d, meta = src / name, metas[name]
    page = (src / 'base.html').read_text()
    def put(mark, text):
        global page
        assert page.count(mark) == 1, (mark, page.count(mark)); page = page.replace(mark, text)
    for old, new in meta.get('replace', []): put(old, new)
    several = len(names) > 1
    CUR = ' aria-current="page"'
    links = ''.join('<a href="../%s/"%s>%s</a>' % (n, CUR if n == name else '', metas[n]['label']) for n in names)
    put('<!--@title-->', meta['title'])
    css, ranges = type_design(); put('/*@type*/', css)
    put('/*@css*/', (d / 'theme.css').read_text().strip() + ('\n' + SWITCH_CSS.strip() if several else ''))
    put('<!--@hero-->', (d / 'hero.html').read_text().rstrip())
    put('/*@hero-js*/', (d / 'hero.js').read_text().rstrip())
    put('/*@mark-js*/', MARK_JS); put('@MARK-STILL@', MARK_STILL)      # the mark: its script, and the picture of its still form shown before the script has drawn
    put('/*@live-js*/', (src / 'results' / 'live.js').read_text().rstrip())      # the demos that can be handled: one script, here and in every result page
    put('    <!--@switch-->\n', '    <div class="vs" role="navigation" aria-label="Versions"><span>Versions</span>' + links + '</div>\n' if several else '')
    odd = foreign(page, ranges)
    if odd: print(f'NOTE: {name} has letters outside the embedded Latin files, shown in a system font: {" ".join(odd[:40])}  (embed the -ext files too: FACES in dev/versions.py)')
    if re.search(r'font-style:\s*(italic|oblique)', re.sub(r'@font-face\{[^}]*\}|\.nz\{[^}]*\}', '', page)): print(      # design 32: the name's own italic (.nz) has its two faces; anything else in italic would have none
        f'NOTE: {name} asks for italic text, and no italic file is embedded (font-synthesis is none: it would come out upright)')
    page = embedded(page)
    (root / 'build').mkdir(exist_ok=True)
    # The page refers to the result pages, their pictures and the film as results/... and film/...: it is built at the root.
    (root / 'build' / f'{name}.html').write_text(page)
    subprocess.run([sys.executable, str(root / 'dev' / 'build.py'), f'build/{name}.html', 'index.html', meta['title'], meta.get('theme', '#050607')], check=True)
    home = page
def served(page, at, name):
    """The files a page names outright beside itself (film/..., results/<name>/img/..., img/...) are in the repository."""
    for ref in sorted(set(re.findall(r'["\'(=,]((?:film|results/[\w.-]+/img|img)/[\w.@%+-]+\.[A-Za-z0-9]+)', page))):
        assert (at / ref).is_file(), f'{name} names {ref}, which is not in the repository'
served(home, root, 'index.html')
results = src / 'results'                                                                       # a page for each repository
if (results / 'page.html').exists():
    base = (src / 'base.html').read_text()
    shared = base[base.index('<style>') + len('<style>'):base.index('/*@css*/')]              # the homepage's rules, /*@type*/ and all
    colours = re.search(r':root\{[^}]*\}', (src / names[0] / 'theme.css').read_text()).group(0)  # the first version's green
    css, ranges = type_design()
    for d in sorted(p for p in results.iterdir() if (p / 'meta.json').exists()):
        meta = json.loads((d / 'meta.json').read_text())
        page = (results / 'page.html').read_text()
        for mark, text in (('<!--@title-->', meta['title']), ('/*@shared*/', shared.strip().replace('@MARK-STILL@', MARK_STILL) + '\n' + colours), ('/*@mark-js*/', MARK_JS),
                           ('/*@results-css*/', (results / 'results.css').read_text().strip()),
                           ('<!--@body-->', (d / 'body.html').read_text().rstrip()), ('/*@type*/', css), ('/*@live-js*/', (results / 'live.js').read_text().rstrip()),
                           ('<!--@nav-->', ''.join(f'<a href="#{anchor}">{label}</a>' for anchor, label in meta['nav']))):
            assert page.count(mark) == 1, (d.name, mark, page.count(mark)); page = page.replace(mark, text)
        odd = foreign(page, ranges)
        if odd: print(f'NOTE: results/{d.name} has letters outside the embedded Latin files, shown in a system font: {" ".join(odd[:40])}')
        (root / 'build' / f'results-{d.name}.html').write_text(embedded(page))
        subprocess.run([sys.executable, str(root / 'dev' / 'build.py'), f'build/results-{d.name}.html', f'results/{d.name}/index.html',
                        meta['title'], meta.get('theme', '#050607'), meta['description']], check=True)
        served(page, root / 'results' / d.name, f'results/{d.name}/index.html')
    for d in sorted(p for p in (root / 'results').iterdir() if p.is_dir() and not (results / p.name / 'meta.json').exists()):
        print(f'NOTE: results/{d.name}/ has no source in src/results/{d.name}/ (a page that is no longer built: remove the folder)')
