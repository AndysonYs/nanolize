---
title: Options
description: Every key=value a run takes, with its default.
---

Options follow the folder as `key=value`. Every one has a default, so the folder alone is enough.

```text
/nanolize:nanolize path/to/repo scope=all parallel=on        # Claude Code
$nanolize path/to/repo scope=all parallel=on                 # Codex
/nanolize path/to/repo scope=all parallel=on                 # Antigravity CLI
/skill:nanolize path/to/repo scope=all parallel=on           # Pi
```

## All options

| Option | Values (default first) | What it does |
| --- | --- | --- |
| `scope=` | `core`, `all` | The preset the selection starts from: the usable core with what it depends on, or every capability |
| `unattended=` | `off`, `on` | With `on` the agent submits the selection you named and works round errors by itself |
| `performance=` | `off`, `on` | With `on` the rewrite is also held to what the project itself declares about its performance |
| `parallel=` | `off`, `on` | With `on` up to eight authors write at once, repairs can run side by side, and more checks run at a time |
| `pair=` | `off`, `on` | With `on` the run is two jobs: one freezes the checks and verifies, the other writes the first implementation meanwhile |
| `agent=` | the agent you started from, `claude`, `codex`, `agy`, `pi` | Which agent the job's sessions are |
| `model=` | the agent's default | The model the job's sessions use |
| `effort=` | `high`, `low`, `medium`, `xhigh`, `max` | How hard the job's sessions reason. Not for Codex sessions |
| `carry=` | nothing, `auto`, paths | Files that stay as the original's, byte for byte. `auto` keeps device kernel code, such as CUDA sources |
| `untested=` | `keep`, `rewrite`, `drop` | What becomes of a capability that cannot be verified on this machine |
| `index=` | `on`, `off`, `require` | Whether a structure index of the code is built before the capabilities are mapped |
| `public=` | `off`, `on` | With `on` the selection page gets a public link instead of one on this machine only |
| `account=`, `partition=`, `qos=`, `gpu_partition=`, `gpu_qos=` | found by the agent | Where the job's checks are submitted on a machine with a Slurm scheduler |
| `--cn` | | The run pages in Chinese. The selection and the job's own messages stay in English |

An option the run does not know stops it, with the list of those it supports.

## By task

| To | Use | Read |
| --- | --- | --- |
| Keep every capability | `scope=all` | [Capabilities and scope](../concepts/scope.md) |
| Run with nobody at the keyboard | `unattended=on` | [Unattended runs](../guides/unattended.md) |
| Leave some code untouched | `carry=`, `untested=` | [Keeping original code](../guides/keeping-code.md) |
| Hold the rewrite to the project's performance | `performance=on` | [Performance acceptance](../guides/performance.md) |
| Finish sooner, or use a cluster | `parallel=on`, `pair=on`, `account=` and the rest | [Parallel runs and clusters](../guides/clusters.md) |

## Notes on single options

### `agent=`, `model=`, `effort=`

The job's agents are of the same kind as the agent that started the run. `agent=` changes that: with `agent=claude`, a run started from Codex has Claude Code sessions do the rewrite. All sessions of one job are of one kind.

| `agent=` | The job's sessions | Default model | `effort=` |
| --- | --- | --- | --- |
| `claude` | Claude Code | `claude-fable-5-2` | `low` to `max`, default `high` |
| `codex` | Codex | Your Codex default | Refused: the sessions keep the reasoning setting of your Codex configuration |
| `agy` | Antigravity CLI | `gemini-4-hydrogen` | `low` to `max`, default `high` |
| `pi` | Pi | Your Pi default | `low` to `max`, also `off` and `minimal`, default `high` |

With `agent=pi`, `model=provider/id` names the provider and the model together.

### `index=`

With `on`, a run that cannot build the structure index goes on without it, and says so. `require` stops the run instead. With `off` no index is attempted.

### `public=`

By default the selection page is served on this machine only. With `on` it gets a public link with a working **Submit & start**, which needs `cloudflared` on this machine or a public address you configured. Visitors choose the scope within what you configured, and cannot submit commands or paths.
