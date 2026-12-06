---
title: Files and branches
description: Where a run works, what it writes, and what it never touches.
---

A run writes nothing into your checkout and commits nothing on your branch. This page lists where its work goes.

## Beside the repository

```text
parent/
├── repo/                               your checkout: untouched
├── nanolize-runs/
│   └── repo/                           the run's working folder
│       ├── state/                      run state: pass it as --state-root
│       ├── notes/                      the capability graph and working files
│       ├── test-env/                   the environment the checks run in
│       └── issues.md                   unattended runs: every error worked round
└── repo-nanolized-20261109-031500/     the delivered code, as a repository of one commit
```

A later run of the same repository works in `nanolize-runs/<repo>-2/`, then `-3/` and so on, so earlier runs are kept.

## In the repository's Git

| Branch | Holds |
| --- | --- |
| `nanolize/input-<id>` | The run's input branch, in a worktree under `state/`. What a run has to commit, such as test files it recovered, goes here, never to your branch |
| `claude/nanolize-<job id>`, `codex/nanolize-<job id>`, `agy/nanolize-<job id>`, `pi/nanolize-<job id>` | A job's result branch, named after the agent that wrote it |

*nanolize* never merges these branches and never pushes them by itself.

## In your home directory

| Path | Holds |
| --- | --- |
| `~/.cache/nanolize/tools/` | The structure-index tool, downloaded once |
| `~/.cache/nanolize/runtime/` | A copy of the package for each version you have run, so that an upgrade never changes a run under way |

## Remove it

`nanolize reset path/to/repo --yes` removes the working folder, the jobs' worktrees and the branches above. The local copies and the cache in your home directory stay. See [Stop, resume and reset](../guides/housekeeping.md).
