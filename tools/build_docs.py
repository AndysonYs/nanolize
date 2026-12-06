#!/usr/bin/env python3
"""Build the documentation site of nanolize from its Markdown pages.

  docsite/content/**.md      the pages. Each starts with a few "key: value" lines between two lines of ---
                             (title, description; the first page also tagline and template: landing)
  docsite/content/assets/    pictures the pages show
  docsite/theme/docs.css|js  what makes the pages a site: three columns, a search, tabs, a theme switch
  docsite/design/            the project page's type and colour (type.css, colors.css, fonts/) and its mark (mark.js,
                             icon.png), copied from the project page so that the two sites are set alike

Beyond Markdown the pages use four blocks, each opened by a line ":::name" and closed by a line ":::":
  :::note  :::caution      an aside
  :::tabs                  parts headed by lines "== Label"; the reader's choice holds for every such block
  :::cards                 a list whose items are "- **Title**" and, under it, a text
  :::links                 a list whose items are "- [Title](page.md) a line about it"
Links between pages are written as relative paths to the .md files, so the sources also read on GitHub.

The project's name is written as the project page writes it. The sources say *nanolize* where the name
stands as a word in a text; the built pages set it in italic there (<i class="nz">: the serif's italic and bold in a
serif headline, the sans's italic in a text, slanted in the mono), write it in lower case where no markup can stand (a
title, a label, the search's index), and keep the name beside the mark upright. No page says "Nanolize".

Writes site-docs/: index.html, <group>/<page>/index.html, assets/ (site.css, site.js, search-index.js, fonts, pictures).
Every link inside the site is relative, so the folder can be served from any address.
usage: build_docs.py [--out=DIR] [--noindex]          needs markdown-it-py; runs nothing else
  --out=DIR    write the site there instead of site-docs/
  --noindex    for a preview copy: ask search engines to leave the pages out"""
import html, json, os, pathlib, re, shutil, sys
from markdown_it import MarkdownIt
from markdown_it.token import Token

HERE = pathlib.Path(__file__).resolve().parent.parent
ARGS = sys.argv[1:]
if not all(a == '--noindex' or a.startswith('--out=') for a in ARGS): sys.exit('usage: build_docs.py [--out=DIR] [--noindex]')
SRC, OUT = HERE / 'docsite', next((pathlib.Path(a[6:]).resolve() for a in ARGS if a.startswith('--out=')), HERE / 'site-docs')
CONTENT, DESIGN = SRC / 'content', SRC / 'design'
ROBOTS = '<meta name="robots" content="noindex, nofollow">\n' if '--noindex' in ARGS else ''
PROJECT, GITHUB = 'https://nvlabs.github.io/nanolize/', 'https://github.com/NVlabs/nanolize'
NAV = [
    ('Start here', ['getting-started/installation', 'getting-started/quick-start', 'getting-started/examples']),
    ('How it works', ['concepts/overview', 'concepts/scope', 'concepts/verification', 'concepts/delivery']),
    ('Guides', ['guides/run-page', 'guides/unattended', 'guides/keeping-code', 'guides/performance', 'guides/clusters', 'guides/housekeeping']),
    ('Reference', ['reference/options', 'reference/cli', 'reference/files', 'reference/documents']),
    ('Project', ['project/contributing', 'project/faq']),
]
ORDER = [s for _, group in NAV for s in group]
GROUP = {s: name for name, group in NAV for s in group}
LABELS = {'bash': 'Terminal', 'text': 'Conversation', 'json': 'JSON', 'bibtex': 'BibTeX'}
ICON = {
    'menu': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    'search': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>',
    'github': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.46-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.89 1.53 2.34 1.09 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.56-1.11-4.56-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.6 9.6 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.69-4.57 4.93.36.31.68.92.68 1.85v2.75c0 .27.18.58.69.48A10 10 0 0 0 12 2Z"/></svg>',
    'moon': '<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z"/></svg>',
    'sun': '<svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></svg>',
}
esc = html.escape
NAME = 'Nanolize'      # inside this script only: the name where it stands as a word. brand() writes it out; no page keeps this spelling
slugify = lambda s: re.sub(r'-+', '-', re.sub(r'[^\w\- ]', '', s.lower()).strip().replace(' ', '-'))


class Page:
    def __init__(self, slug):
        raw = (CONTENT / f'{slug}.md').read_text(); assert raw.startswith('---\n'), slug
        assert NAME not in raw, f'{slug}: the name is written *nanolize* in a text and nanolize in a fenced block'
        raw = raw.replace('*nanolize*', NAME)
        head, _, self.body = raw[4:].partition('\n---\n')
        unq = lambda v: v[1:-1] if len(v) > 1 and v[0] == v[-1] == '"' else v      # a value that starts with an asterisk is quoted
        self.meta = dict((k.strip(), unq(v.strip())) for k, v in (l.split(':', 1) for l in head.splitlines() if l.strip()))
        self.slug, self.title, self.description = slug, self.meta['title'], self.meta.get('description', self.meta.get('tagline', ''))
        self.url = '' if slug == 'index' else slug + '/'
        self.root = '' if slug == 'index' else '../' * (slug.count('/') + 1)
        self.toc, self.sections, self.ids = [], [], set()      # (level, id, text); [heading, id, [words]]; the ids given so far


PAGES = {s: Page(s) for s in ['index'] + ORDER}
on_disk = {str(p.relative_to(CONTENT))[:-3] for p in CONTENT.rglob('*.md')}
assert on_disk == set(PAGES), f'pages on disk and in the list differ: {sorted(on_disk ^ set(PAGES))}'


def resolve(href, page):
    """A link of a page, as the built site needs it. Returns (href, leaves the site)."""
    if href.startswith('#'): return href, False
    if re.match(r'^[a-z][a-z0-9+.-]*:', href): return href, href.startswith('http')
    path, _, frag = href.partition('#')
    rel = os.path.normpath(os.path.join(os.path.dirname(page.slug), path)).replace(os.sep, '/')
    if rel.endswith('.md'):
        assert rel[:-3] in PAGES, f'{page.slug}: a link to {href}, which is no page'
        url = PAGES[rel[:-3]].url
    else:
        assert rel.startswith('assets/') and (CONTENT / rel).is_file(), f'{page.slug}: a link to {href}, which is no file of the site'
        url = rel
    return page.root + url + ('#' + frag if frag else ''), False


md = MarkdownIt('commonmark', {'html': True}).enable('table')


def fence(self, tokens, idx, options, env):
    t = tokens[idx]; info = t.info.strip(); lang = info.split()[0] if info else 'text'
    m = re.search(r'title="([^"]+)"', info); label = m.group(1) if m else LABELS.get(lang, lang)
    lines = []
    for line in t.content.rstrip('\n').split('\n'):
        c = re.search(r'(?:^|(?<=\s))#(?:\s.*)?$', line) if lang in ('bash', 'text') else None      # a comment: said, not typed
        lines.append(esc(line[:c.start()]) + f'<span class="c">{esc(line[c.start():])}</span>' if c else esc(line))
    if lang == 'bibtex': lines = [re.sub(r'(?<=\{)nanolize(?= )', NAME, l) for l in lines]      # the name in the citation's title and author, as on the project page
    return (f'<figure class="code" data-lang="{esc(lang)}"><div class="bar"><span class="m">{esc(label)}</span>'
            f'<button type="button" class="copy">copy</button></div><pre><code>' + '\n'.join(lines) + '</code></pre></figure>\n')


md.add_render_rule('fence', fence)


def plain(inline):
    return ''.join(c.content for c in inline.children if c.type in ('text', 'code_inline')) if inline.children else inline.content


def render(text, page, top=False):
    """Markdown to HTML. top: the page's own text, whose headings go to "On this page" and whose words go to the search."""
    tokens = md.parse(text)
    for i, t in enumerate(tokens):
        if t.type == 'heading_open' and top:
            words = plain(tokens[i + 1]); hid = base = slugify(words); n = 1
            while hid in page.ids: n += 1; hid = f'{base}-{n}'
            page.ids.add(hid); t.attrSet('id', hid); level = int(t.tag[1])
            if level in (2, 3):
                page.toc.append((level, hid, words)); page.sections.append([words, hid, []])
                a = Token('html_inline', '', 0); a.content = f'<a class="anchor" href="#{hid}" aria-label="Link to this section">#</a>'
                tokens[i + 1].children.append(a)
        elif t.type == 'inline':
            for c in t.children or []:
                if c.type == 'link_open':
                    href, out = resolve(c.attrGet('href'), page); c.attrSet('href', href)
                    if out: c.attrSet('target', '_blank'); c.attrSet('rel', 'noopener')
                elif c.type == 'image':
                    c.attrSet('src', resolve(c.attrGet('src'), page)[0]); c.attrSet('loading', 'lazy')
            if top and tokens[i - 1].type != 'heading_open' and not t.content.startswith('@@BLOCK'): page.sections[-1][2].append(plain(t))
        elif t.type == 'fence' and top: page.sections[-1][2].append(t.content)
    out = md.renderer.render(tokens, md.options, {})
    return out.replace('<table>', '<div class="scroll"><table>').replace('</table>', '</table></div>')


def blocks(text):
    """Take the :::blocks out of a page's text. Returns the text with a mark where each stood, and the blocks."""
    out, found, lines, i, fenced = [], [], text.split('\n'), 0, False
    while i < len(lines):
        m = None if fenced else re.match(r'^:::(\w+)\s*$', lines[i])
        if m:
            inner, j, f2 = [], i + 1, False
            while f2 or lines[j].strip() != ':::':
                if lines[j].startswith('```'): f2 = not f2
                inner.append(lines[j]); j += 1
            found.append((m.group(1), inner)); out += ['', f'@@BLOCK{len(found) - 1}@@', '']; i = j + 1; continue
        if lines[i].startswith('```'): fenced = not fenced
        out.append(lines[i]); i += 1
    return '\n'.join(out), found


def block_html(kind, inner, page):
    words = page.sections[-1][2]
    if kind in ('note', 'caution'):
        words.append(' '.join(inner))
        return f'<aside class="aside {kind}"><p class="aside-title">{kind.capitalize()}</p>{render(chr(10).join(inner), page)}</aside>'
    if kind == 'tabs':
        parts = []
        for line in inner:
            m = re.match(r'^== (.+)$', line)
            if m: parts.append([m.group(1).strip(), []])
            else: assert parts or not line.strip(), f'{page.slug}: text in :::tabs before its first "== Label"'; parts and parts[-1][1].append(line)
        words.append(' '.join(l for _, ls in parts for l in ls))
        tabs = ''.join(f'<button type="button" role="tab" aria-selected="{"true" if k == 0 else "false"}"{"" if k == 0 else " tabindex=-1"}>{esc(label)}</button>' for k, (label, _) in enumerate(parts))
        panels = ''.join(f'<div class="tabpanel" role="tabpanel"{"" if k == 0 else " hidden"}>{render(chr(10).join(ls), page)}</div>' for k, (_, ls) in enumerate(parts))
        return f'<div class="tabs"><div class="tablist" role="tablist">{tabs}</div>{panels}</div>'
    if kind == 'cards':
        cards = []
        for line in inner:
            m = re.match(r'^- \*\*(.+)\*\*\s*$', line)
            if m: cards.append([m.group(1), []])
            elif line.strip(): cards[-1][1].append(line.strip())
        words.append(' '.join(t + '. ' + ' '.join(ls) for t, ls in cards))
        inline = lambda s: md.renderInline(s)
        return '<div class="cards">' + ''.join(f'<article class="card"><h3>{inline(t)}</h3><p>{inline(" ".join(ls))}</p></article>' for t, ls in cards) + '</div>'
    if kind == 'links':
        rows = [re.match(r'^- \[(.+?)\]\((.+?)\)\s*(.*)$', l) for l in inner if l.strip()]; assert all(rows), f'{page.slug}: a line of :::links is no link'
        return '<div class="links">' + ''.join(f'<a class="linkcard" href="{esc(resolve(m.group(2), page)[0])}"><b>{esc(m.group(1))}</b><span>{md.renderInline(m.group(3))}</span><i aria-hidden="true">&rarr;</i></a>' for m in rows) + '</div>'
    raise SystemExit(f'{page.slug}: no block is called :::{kind}')


def body_html(page):
    text, found = blocks(page.body)
    page.sections.append(['', '', [page.description]])
    out = render(text, page, top=True)
    # each block is rendered where its mark stands, with the section it stands in for the search: the marks are in order
    parts = re.split(r'<p>@@BLOCK(\d+)@@</p>\n?', out)
    assert len(parts) == 2 * len(found) + 1, page.slug
    sect = {}      # which section each mark stands in: the last heading before it
    heads = [m.start() for m in re.finditer(r'<h[23] id="', out)]
    for m in re.finditer(r'<p>@@BLOCK(\d+)@@</p>', out): sect[int(m.group(1))] = sum(1 for h in heads if h < m.start())
    html_out, sections = parts[0], page.sections
    for k in range(len(found)):
        page.sections = sections[:sect[k] + 1]; html_out += block_html(*found[k], page) + parts[2 * k + 2]
    page.sections = sections
    return html_out


def chrome(page):
    r = page.root
    side = ''
    for name, group in NAV:
        side += f'<h2 class="m">{esc(name)}</h2>' + ''.join(f'<a href="{r}{PAGES[s].url}"{" aria-current=page" if s == page.slug else ""}>{esc(PAGES[s].title)}</a>' for s in group)
    side += f'<div class="ext"><a href="{PROJECT}" target="_blank" rel="noopener">Project page</a><a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a></div>'
    top = f'''<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="top-in">
  <button type="button" class="icon-btn menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="side">{ICON['menu']}</button>
  <a class="mark" href="{r or './'}" aria-label="Nanolize documentation"><canvas class="cv" data-mark aria-hidden="true"></canvas><span class="wm">nanolize</span><span class="tag">Docs</span></a>
  <button type="button" class="search-btn" aria-label="Search">{ICON['search']}<span>Search</span><kbd>Ctrl K</kbd></button>
  <nav class="top-links" aria-label="Elsewhere"><a class="txt" href="{PROJECT}" target="_blank" rel="noopener">Project page</a><a class="icon-btn" href="{GITHUB}" target="_blank" rel="noopener" aria-label="GitHub">{ICON['github']}</a></nav>
  <button type="button" class="icon-btn theme-btn" aria-label="Switch between dark and light">{ICON['moon']}{ICON['sun']}</button>
</div></header>'''
    search = f'''<dialog class="search" id="search" aria-label="Search the documentation"><div class="field">{ICON['search']}<input type="text" inputmode="search" enterkeyhint="search" placeholder="Search the documentation" aria-label="Search" autocomplete="off" spellcheck="false"><kbd>Esc</kbd></div><div class="results"></div></dialog>'''
    foot = f'<footer class="foot"><span>Nanolize is released under the Apache 2.0 license.</span><a href="{PROJECT}" target="_blank" rel="noopener">Project page</a><a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a></footer>'
    return top, f'<aside class="side" id="side"><nav aria-label="Pages">{side}</nav></aside>', search, foot


def brand(doc):
    """The name as the project page writes it: in a text, <i class="nz">nanolize</i>; in a tag (a label), in the title
    and in a script, only in lower case."""
    out, data = [], 0
    for part in re.split(r'(<[^>]*>)', doc):
        if part.startswith('<'):
            data += 1 if re.match(r'<(script|title|style)\b', part) else -1 if re.match(r'</(script|title|style)\b', part) else 0
            out.append(part.replace(NAME, 'nanolize'))
        else: out.append(part.replace(NAME, 'nanolize') if data else re.sub(rf'\b{NAME}\b', '<i class="nz">nanolize</i>', part))
    doc = ''.join(out); assert NAME not in doc
    return doc


def page_html(page):
    top, side, search, foot = chrome(page); r = page.root; body = body_html(page)
    if page.meta.get('template') == 'landing':
        every = ''.join(f'<div><h3>{esc(name)}</h3><ul>' + ''.join(f'<li><a href="{PAGES[s].url}">{esc(PAGES[s].title)}</a></li>' for s in group) + '</ul></div>' for name, group in NAV)
        main = f'''<section class="hero"><canvas class="sky" aria-hidden="true"></canvas>
  <div><p class="m">Documentation</p><h1>Nanolize Code with Agents</h1><p class="tagline">{esc(page.meta['tagline'])}</p>
  <p class="acts"><a class="btn go" href="{PAGES['getting-started/quick-start'].url}">Quick start</a><a class="btn gh" href="{PAGES['concepts/overview'].url}">How it works</a><a class="btn gh" href="{PROJECT}" target="_blank" rel="noopener">Project page</a><a class="btn gh" href="{GITHUB}" target="_blank" rel="noopener">GitHub</a></p></div>
  <div class="big"><canvas data-mark data-intro aria-hidden="true"></canvas></div>
</section>
<div class="prose">{body}<h2 id="all-pages">All pages</h2><div class="allpages">{every}</div></div>'''
        title, toc, cls = 'Nanolize documentation', '', ' class="landing"'
    else:
        i = ORDER.index(page.slug); prev, nxt = (PAGES[ORDER[i - 1]] if i else None), (PAGES[ORDER[i + 1]] if i + 1 < len(ORDER) else None)
        pager = '<nav class="pager" aria-label="Previous and next page">' + (f'<a class="prev" href="{r}{prev.url}"><span class="m">Previous</span><b>{esc(prev.title)}</b></a>' if prev else '') + (f'<a class="next" href="{r}{nxt.url}"><span class="m">Next</span><b>{esc(nxt.title)}</b></a>' if nxt else '') + '</nav>'
        main = f'<p class="crumb m">{esc(GROUP[page.slug])}</p><h1>{esc(page.title)}</h1><p class="lede">{md.renderInline(page.description)}</p><div class="prose">{body}</div>{pager}'
        links = ''.join(f'<a href="#{hid}"{" class=sub" if level == 3 else ""}>{esc(words)}</a>' for level, hid, words in page.toc)
        toc = f'<aside class="toc" aria-label="On this page"><p class="m">On this page</p>{links}</aside>' if len(page.toc) > 1 else '<aside class="toc"></aside>'
        title, cls = f'{page.title} · Nanolize documentation', ''
    return f'''<!doctype html>
<html lang="en" data-theme="dark" data-root="{r}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{ROBOTS}<meta name="referrer" content="no-referrer">
<title>{esc(title)}</title>
<meta name="description" content="{esc(page.description)}">
<link rel="icon" type="image/png" href="{r}assets/icon.png">
<script>try{{var t=localStorage.getItem('nz-docs-theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="stylesheet" href="{r}assets/site.css">
<script src="{r}assets/site.js" defer></script>
</head>
<body{cls}>
{top}
<div class="shell">
{side}
<main class="doc" id="main"><article>
{main}
</article>
{foot}</main>
{toc}
</div>
{search}
</body>
</html>
'''


if OUT.exists():      # the site is made whole each time; a folder that is not an earlier build is left alone
    if any(OUT.iterdir()) and not (OUT / 'assets' / 'search-index.js').is_file(): sys.exit(f'{OUT} is not a build of this site: not replaced')
    shutil.rmtree(OUT)
(OUT / 'assets' / 'fonts').mkdir(parents=True)
index = []
for slug, page in PAGES.items():
    doc = brand(page_html(page))
    target = OUT / page.url / 'index.html'; target.parent.mkdir(parents=True, exist_ok=True); target.write_text(doc)
    for words, hid, texts in page.sections:
        x = re.sub(r'\s+', ' ', re.sub(r'[`*|]|^-{3,}|:::\w*|== ', ' ', ' '.join(texts))).strip()
        if words or x: index.append({'t': page.title.replace(NAME, 'nanolize'), 'h': words.replace(NAME, 'nanolize'), 'u': page.url + ('#' + hid if hid else ''), 'x': x[:900].replace(NAME, 'nanolize')})

css = ''.join((DESIGN / f).read_text() + '\n' for f in ('type.css', 'colors.css')) + (SRC / 'theme' / 'docs.css').read_text()
(OUT / 'assets' / 'site.css').write_text(css.replace(NAME, 'nanolize'))      # the design's own files name the project in their comments
(OUT / 'assets' / 'site.js').write_text((DESIGN / 'mark.js').read_text() + '\n' + (SRC / 'theme' / 'docs.js').read_text())
(OUT / 'assets' / 'search-index.js').write_text('window.__nzDocsIndex=' + json.dumps(index, ensure_ascii=False, separators=(',', ':')) + ';\n')
for f in sorted(set(re.findall(r'url\(fonts/([\w.-]+)\)', css)) | {'README.txt'}):      # the fonts the styles name, and their licence
    shutil.copyfile(DESIGN / 'fonts' / f, OUT / 'assets' / 'fonts' / f)
shutil.copyfile(DESIGN / 'icon.png', OUT / 'assets' / 'icon.png')
for f in sorted((CONTENT / 'assets').iterdir()): shutil.copyfile(f, OUT / 'assets' / f.name)

# nothing of the machine it was built on: the words to look for are the builder's own, in a file that is not given out
private = HERE / 'tools' / 'private-words.txt'
for f in OUT.rglob('*') if private.exists() else ():
    if f.is_file() and f.suffix in ('.html', '.css', '.js', '.txt'):
        t = f.read_text()
        for word in private.read_text().split():
            assert word not in t, (str(f.relative_to(OUT)), word)
for f in OUT.rglob('*'):
    if f.is_file() and f.suffix in ('.html', '.js', '.css'): assert NAME not in f.read_text(), f'{f.relative_to(OUT)} says {NAME}'
files = [f for f in OUT.rglob('*') if f.is_file()]
print(f'{len(PAGES)} pages, {len(index)} entries of the search, {len(files)} files, {sum(f.stat().st_size for f in files):,} bytes in {OUT.name}/' + ('' if ROBOTS else ' (may be indexed)'))
for slug, page in PAGES.items(): print(f'  {page.url or "(first page)":40} {len(page.toc):2} headings  {len(page.body.split()):4} words')
