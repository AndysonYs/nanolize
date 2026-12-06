---
title: Contributing
description: Set up a development checkout, run the tests, and open a pull request.
---

Contributions are welcome.

## 1. Set up

Create your own [fork](https://github.com/NVlabs/nanolize/fork) of the project, clone it, and install it in a development environment:

```bash
git clone git@github.com:YOUR_NAME/nanolize.git
cd nanolize && python3 -m venv .venv && . .venv/bin/activate
python -m pip install -e .
```

## 2. Run the tests

Run the tests before you push:

```bash
python -m unittest discover -s tests -v
node --test tests/*.test.cjs tests/*.test.mjs
```

`python scripts/run_tests.py` runs the same unit tests in parallel, and accepts module, class and test names.

Two demos run analysis and verification on small sample projects. They need no model, GPU or network, so they are quick checks of a change:

```bash
python examples/run_demo.py
python examples/run_capability_demo.py
```

## 3. If you changed a prompt

Every agent's prompts are entries of one catalog, `src/nanolize/prompts/prompts.json`. After an edit, format the catalog and write the document that shows the prompts again, so that the change is reviewed as the agent will read it:

```bash
python scripts/prompt_catalog.py format
python scripts/sync_prompt_docs.py
```

## 4. Open a pull request

Commit, push to your fork, and open a pull request when you have finished.

## License

*nanolize* is released under the Apache 2.0 license.

## Acknowledgement

- [REA](https://github.com/morluto/rea): the plugin structure takes inspiration from REA.
- [codegraph](https://github.com/colbymchenry/codegraph): the structure index of a repository is built by codegraph.
