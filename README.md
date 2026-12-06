# *nanolize* project page

The project page of *nanolize*: https://nvlabs.github.io/nanolize/

This branch (`project-page`) holds the page's sources and the built page. GitHub Pages serves the branch's root as it
is (Settings, Pages: deploy from the branch `project-page`, folder `/`).

The folder `doc/` is the built documentation site, https://nvlabs.github.io/nanolize/doc. Its sources are on the branch
`doc`, whose README says how to build it and how to replace this folder. Nothing else on this branch reads it.

## Change the page

1. Edit the sources (the table below says which file holds what).
2. Build: `python3 dev/versions.py`. It needs Python 3 and no package, and writes `index.html` and
   `results/<repository>/index.html`.
3. Look at it: `python3 -m http.server` in the branch's root, then open `http://localhost:8000/`.
4. Commit the sources and the built pages together and push `project-page`. The page is live about half a minute
   later.

`index.html` and `results/*/index.html` are written by the build: a change made in them by hand is gone with the
next build.

## What is where

| Path | What it is |
| --- | --- |
| `src/base.html` | The whole page: the top bar, usage, the method, the repositories, downstream tasks, the film, the citation. Every colour is a variable. |
| `src/star/` | The first screen: `hero.html` (its structure), `hero.js` (its animation), `theme.css` (the colours and its layout), `meta.json` (the browser title). |
| `src/mark.js`, `src/mark/` | The mark in the top bar: the script that draws it, the picture shown before the script has drawn, and the browser-tab icon. |
| `src/results/` | The page of each repository: `page.html` (the frame), `results.css` (what only these pages have), `live.js` (the demos that can be handled), and a folder for each repository with `meta.json` and `body.html`. |
| `src/fonts/`, `design/` | The three families the page embeds, and the type design they come from: `design/type.css` holds the families, sizes, line heights and letter spacings; `design/fonts/` holds the font files. |
| `dev/versions.py`, `dev/build.py` | The build. Its first lines say what it reads and writes. |
| `index.html`, `results/<repository>/index.html` | The built pages. Each is one self-contained file: its styles, scripts and fonts are inside it. |
| `results/<repository>/img/` | The pictures, films and demo scripts of that repository's page. They are not built: the one copy is here, where it is served from. |
| `img/` | The pictures the homepage shows beside itself: the two QR codes of the Community section. |
| `film/` | The film of the page (100 seconds), in three sizes (1080p, 720p, 480p). The page takes the size that fits the window and the connection; `film/README.md` says how the files are encoded. |

## Notes

- Every page sends no referrer: the line is `REFERRER` in `dev/build.py`. Search engines may index the pages.
- `img/` holds the two QR codes of the Community section (Discord, WeChat). The WeChat group's code is valid for
  seven days from the day it was made: replace `img/wechat-qr.png` with the new one when it runs out.
- The fonts (Source Serif 4, DM Sans, Geist Mono) are under the SIL Open Font License 1.1; see `design/fonts/README.txt`.
