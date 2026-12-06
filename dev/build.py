"""Build a standalone page from a page fragment: the document head round it.
usage: python3 dev/build.py <fragment> <out> [title=nanolize] [theme-color=#050607] [description]      (dev/versions.py calls this)
The description is the page's own (a result page says what it reports); without one it is the project page's.
Every page sends no referrer (REFERRER below). Until 12-06 it also asked search engines not to index it."""
import base64, pathlib, re
import sys
root = pathlib.Path(__file__).resolve().parent.parent
SRC = sys.argv[1]                                                  # page fragment to build
OUT = sys.argv[2]                                                  # where the standalone page goes
TITLE = sys.argv[3] if len(sys.argv) > 3 else 'nanolize'
THEME = sys.argv[4] if len(sys.argv) > 4 else '#050607'      # browser chrome colour; a light version passes its own
src = (root / SRC).read_text()
cut = src.index('</style>') + len('</style>')
head, body = src[:cut], src[cut:]
head = re.sub(r'<title>.*?</title>\s*', '', head, count=1)
head = re.sub(r'<meta name="claude:[^>]*>\s*', '', head)
# The browser-tab icon is the mark's still form on a tile of the page's ground, so that it also shows on a light tab
# bar: src/mark/icon.png, 64 pixels a side, made with the mark's own drawing.
icon = 'data:image/png;base64,' + base64.b64encode((root / 'src' / 'mark' / 'icon.png').read_bytes()).decode()
desc = sys.argv[5] if len(sys.argv) > 5 else 'nanolize rewrites a repository from scratch into a nano one. Half the tokens, and preserve all (selected) behaviors.'
REFERRER = '<meta name="referrer" content="no-referrer">'
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
{REFERRER}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{TITLE}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="{THEME}">
<link rel="icon" href="{icon}">
<style>:root{{padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
{head.strip()}
</head>
<body>
{body.strip()}
</body>
</html>
'''
(root / OUT).parent.mkdir(parents=True, exist_ok=True)
(root / OUT).write_text(page)
(root / '.nojekyll').write_text('')      # GitHub Pages serves the files as they are
print(OUT, len(page), 'bytes')
