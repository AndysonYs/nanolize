# *nanolize* documentation

The documentation site of *nanolize*: https://nvlabs.github.io/nanolize/doc

This branch (`doc`) holds the site's sources and the tools that build and check it. The code of *nanolize* is on the
repository's other branches, and the project page (https://nvlabs.github.io/nanolize/) on the branch `project-page`.

## What is here

| Path | Holds |
| --- | --- |
| `docsite/content/` | The pages, one Markdown file each, and their pictures in `assets/` |
| `docsite/theme/` | The site's own styles and script: three columns, a search, tabs, a theme switch |
| `docsite/design/` | The project page's type, colors, fonts and mark, so that the two sites are set alike |
| `tools/build_docs.py` | Builds the site into `site-docs/` |
| `tools/check_docs.py` | Checks what the pages say against a checkout of the code |
| `tools/try_docs.py`, `tools/try_name.py` | Open the built site in a browser and check how it behaves |

## Build

```bash
pip install markdown-it-py
python3 tools/build_docs.py
python3 -m http.server -d site-docs      # look at it at the address this prints
```

Every link inside the site is relative, so the folder can be served from any address.

## Change a page

- A page starts with `title:` and `description:` between two lines of `---`. A new page also needs its place in `NAV`
  at the top of `tools/build_docs.py`.
- Link to another page by the relative path of its `.md` file. Pictures are in `docsite/content/assets/`.
- Write the name as `*nanolize*` in a text and as `nanolize` in code. It has no capital anywhere.
- Beyond Markdown the pages use a few blocks, each opened by a line `:::name` and closed by a line `:::`: `note`,
  `caution`, `tabs`, `cards` and `links`. The header of `tools/build_docs.py` describes them.

## Check

```bash
# the pages against the code: commands, options, defaults, numbers
python3 tools/check_docs.py docsite/content path/to/nanolize

# the built site in a browser: every page, links, search, tabs, themes, a phone
pip install playwright && playwright install chromium
python3 tools/try_docs.py site-docs shots
```

`path/to/nanolize` is a checkout of the code that the pages describe. The check reads its documents and asks its
command line for `--help`; it changes nothing.

## Publish

GitHub Pages serves the branch `project-page`, and the documentation is its folder `doc/`. To publish, build the site
and replace that folder with the build:

```bash
python3 tools/build_docs.py
git worktree add ../project-page project-page
rm -rf ../project-page/doc && cp -r site-docs ../project-page/doc
cd ../project-page && git add doc && git commit -m "Update the documentation" && git push origin project-page
```

The pages are live about a minute later. Commit the sources on this branch as well, so that the two stay together.

## Fonts

The site serves its own fonts. They are licensed under the SIL Open Font License, see
`docsite/design/fonts/README.txt`.
