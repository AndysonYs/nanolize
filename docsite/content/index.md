---
title: "*nanolize*"
tagline: "*nanolize* rewrites a repository from scratch into a nano one. Half the tokens, and preserve all (selected) behaviors."
template: landing
---

Agents write more of our code every day, and codebases bloat. Bloat is cognitive load. Agents pay for it in tokens, every time they read, change or run the code. *nanolize* rewrites the code so that every one of those tasks costs less. Install *nanolize* once, name a repository, and the coding agent you already use does the rewrite.

## Start here

:::links
- [Installation](getting-started/installation.md) The runtime, and the plugin for Claude Code, Codex, Antigravity CLI or Pi.
- [Quick start](getting-started/quick-start.md) Name a repository, choose what to keep, read the result.
- [Examples](getting-started/examples.md) The 23 repositories rewritten so far, with their numbers.
- [How a run works](concepts/overview.md) Four roles, one firewall, and the stages of a run.
- [The run pages](guides/run-page.md) Choose the scope, watch the run, and read the report.
- [Options](reference/options.md) Every `key=value` a run takes, with its default.
:::

## Why *nanolize*

:::cards
- **Rewritten from scratch**
  A fresh author agent writes the selected capabilities in an empty workspace and copies none of the original.
- **Checks are frozen on the original**
  A firewall keeps the author from every test, and plain code, not a model, decides what passes.
- **A flexible pipeline for any repo**
  No fixed script: a controller agent decides each next step from the state of the run.
- **Any agent, seven languages**
  Claude Code, Codex, Antigravity CLI or Pi does the rewrite. Python, C, C++, Rust, Go, JavaScript and TypeScript so far.
- **Saving tokens**
  Nine full rewrites average 45.3% smaller, 14 more repositories 58.8%, and all 1,318 frozen checks pass.
:::
