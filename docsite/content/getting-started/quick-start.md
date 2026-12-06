---
title: Quick start
description: "*nanolize* a repository from a conversation with your coding agent, and read what it delivers."
---

This page takes one repository through a whole run. The agent maps what the code can do, you choose what to keep, and a background job rewrites it and checks it against the original.

Before you start, [install *nanolize* and the plugin](installation.md).

## 1. *nanolize* your repo in one line

Start a conversation with your agent next to the repository, in its parent folder for example, and name the repository's folder:

:::tabs
== Claude Code
```text
/nanolize:nanolize path/to/repo
```
== Codex
```text
$nanolize path/to/repo
```
== Antigravity CLI
```text
/nanolize path/to/repo
```
== Pi
```text
/skill:nanolize path/to/repo
```
:::

The folder must be a Git checkout with nothing uncommitted. A repository without tests is fine: the job designs its tests.

Naming the folder lets this run install the repository's dependencies into `nanolize-runs/<repo>/` beside the repository, execute its checks, and start the agents that do the rewrite. Your checkout and your branch are not changed: what a run has to commit goes to a branch of its own, `nanolize/input-<id>`.

## 2. Choose what to keep

The agent gives you a link to a local page. First the agent maps what the repository can do, and the page says which step it is at. When the map is complete, the page lays it out as a tree with a tick box on every capability:

[![The selection: a tree of capabilities with tick boxes, the presets, and Submit](../assets/select.png)](../assets/select.png)

- **Core features** and **All features** are presets. The usable core and what it depends on are selected by default.
- Tick or untick optional capabilities one by one. A lock marks a capability that has to stay, usually one the whole project builds on, or one that a kept capability needs.
- **Agent** opens a panel that suggests whole selections, or takes one line that says what you want.
- The bar shows how much of the code your selection keeps.

Press **Submit & start**. There is no second confirmation.

:::note
The page is served on this machine only, on `127.0.0.1`. To watch from another machine, forward its port: see [The run pages](../guides/run-page.md).
:::

## 3. Follow the job

From here a background job does the work, and the agent in your conversation follows it. The page now draws the repository as a sky, with one star for each capability, and each star lights up as the job gets to it:

| Stage | What happens |
| --- | --- |
| Freeze contract | The original's checks are run and recorded. Tests are designed for selected capabilities that no test covers. |
| Rewrite | Fresh author agents write the selected capabilities in an empty workspace. They never see a test. |
| Verify & repair | The nano code is compared with the original. A check that fails goes back to the author as a short summary, and the code is repaired. |
| Deliver | The result is saved and reported. |

**Detailed progress** opens the page with every step, agent and check. [The run pages](../guides/run-page.md) describes both, and [How a run works](../concepts/overview.md) explains each stage.

## 4. Read the result

When the job has delivered, you have:

- **The result branch** in your repository, such as `claude/nanolize-<job id>`. *nanolize* never merges it.
- **A local copy**: the delivered code as a standalone repository beside the original, `<repo>-nanolized-<YYYYmmdd-HHMMSS>`.
- **The report**: every check, the size, the repairs. **Open the report** on the page leads to it.

Nothing is uploaded unless you ask for it. **Upload to GitHub** on the detailed page creates a private repository from the local copy.

[What a run delivers](../concepts/delivery.md) explains the three statuses a delivery can have.

## 5. Stop what is left running

A run page stops by itself an hour after its job has finished and its last visitor has left. To end everything at once:

```bash
nanolize stop --dry-run    # list run pages, review services and running jobs
nanolize stop              # stop them
```

:::caution
`nanolize stop` acts on the whole machine: a job that another run still has going is cancelled too. List first with `--dry-run`.
:::

## Run with nobody at the keyboard

Name the scope and add `unattended=on`. The agent then submits the selection itself and works round errors by itself:

```text
/nanolize:nanolize path/to/repo scope=all unattended=on
```

See [Unattended runs](../guides/unattended.md) for the permissions such a run needs, and [Options](../reference/options.md) for everything else a run takes.
