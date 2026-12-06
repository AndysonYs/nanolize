---
title: Installation
description: Install the *nanolize* runtime, then add the plugin to the coding agent you already use.
---

*nanolize* has two parts. The **runtime** is a Python package that provides the `nanolize` command and an MCP server. The **plugin** gives your coding agent three skills and connects it to that server.

## Requirements

| Requirement | Notes |
| --- | --- |
| Python 3.11 or later | For the runtime. The repository you *nanolize* may use another environment. |
| Git | A run works on worktrees and branches of its own. |
| A coding agent that is logged in | Claude Code, Codex, Antigravity CLI or Pi. Its sessions do the rewrite. |
| `bwrap` (bubblewrap) | Required on Linux when the job's agents are Claude Code, Antigravity CLI or Pi sessions. Where it is installed, every check also runs in a sandbox. |

## 1. Install *nanolize*

Install the package into an environment of its own, and put the `nanolize` command on the `PATH` your agent starts with:

```bash
git clone https://github.com/NVlabs/nanolize.git
python3 -m venv ~/.local/share/nanolize/venv
~/.local/share/nanolize/venv/bin/pip install ./nanolize
mkdir -p ~/.local/bin
ln -s ~/.local/share/nanolize/venv/bin/nanolize ~/.local/bin/nanolize
nanolize --version          # 1.0
```

:::note
Keep this environment where a job's agents can read it: not under `/tmp`, and not inside the repository you *nanolize* or its working folder.
:::

## 2. Add the plugin

Pick your agent:

:::tabs
== Claude Code
The repository is its own plugin marketplace. A path to a clean clone works in place of the address.

```bash
claude plugin marketplace add https://github.com/NVlabs/nanolize.git
claude plugin install nanolize@nanolize
```
== Codex
The repository is its own plugin marketplace. A path to a clean clone works in place of the address.

```bash
codex plugin marketplace add https://github.com/NVlabs/nanolize.git
codex plugin add nanolize@nanolize
```
== Antigravity CLI
Validate and install the plugin from the clone of step 1:

```bash
agy plugin validate ./nanolize
agy plugin install ./nanolize
```

`agy plugin install` copies the whole folder and refuses links that lead out of it, so install from a clean clone, with no environment inside it.
== Pi
The repository is a Pi package. Install it from the clone of step 1:

```bash
pi install ./nanolize
```

Pi loads a local package from its folder, so keep the clone. To try the package for one session without installing it, start Pi with `pi -e ./nanolize`. The extension needs a Pi that registers MCP servers itself (tested with Pi 1.6.0).
== Other agents
Any agent that speaks MCP can start the server itself. Point its MCP configuration at the installed command:

```bash
nanolize serve
```

For example, `command` is the absolute path of `~/.local/share/nanolize/venv/bin/nanolize` and its arguments are `["serve"]`. Such an agent gets the server's tools, without the three skills. The agents that do the rewrite are still Claude Code, Codex, Antigravity CLI or Pi sessions, so one of them has to be installed and logged in.
:::

## 3. Check the installation

:::tabs
== Claude Code
```bash
claude plugin list        # nanolize@nanolize ... Status: enabled
claude mcp list           # plugin:nanolize:nanolize ... ✔ Connected
```

A conversation that was already open loads the plugin with `/reload-plugins`.
== Codex
```bash
codex plugin list
```
== Antigravity CLI
```bash
agy plugin list           # nanolize (enabled, 1.0) ... 3 skills, 1 MCP server
```
== Pi
```bash
pi list
```
:::

If the server fails to connect, the runtime was usually not found on `PATH`. The runtime and the plugin have to be the same version: the plugin does not start a runtime of another version.

## 4. Call it from your agent

Each agent has its own way to call a skill. The folder and the options after it are the same everywhere.

| Agent | Start a run | Stop what runs left behind |
| --- | --- | --- |
| Claude Code | `/nanolize:nanolize path/to/repo` | `/nanolize:nanolize stop` |
| Codex | `$nanolize path/to/repo` | `$nanolize stop` |
| Antigravity CLI | `/nanolize path/to/repo` | `/nanolize stop` |
| Pi | `/skill:nanolize path/to/repo` | `/skill:nanolize stop` |

The agents that do the rewrite are of the same kind as the agent you start from. `agent=`, `model=` and `effort=` change that, see [Options](../reference/options.md).

## Update or remove

After a newer *nanolize* is published, update the clone and install the runtime again, then refresh the plugin:

```bash
git -C nanolize pull
~/.local/share/nanolize/venv/bin/pip install ./nanolize
```

| Agent | Update the plugin | Remove it |
| --- | --- | --- |
| Claude Code | `claude plugin marketplace update nanolize`, then `claude plugin uninstall nanolize@nanolize` and `claude plugin install nanolize@nanolize` | `claude plugin uninstall nanolize@nanolize`, then `claude plugin marketplace remove nanolize` |
| Antigravity CLI | Update the clone, then `agy plugin uninstall nanolize` and `agy plugin install ./nanolize` | `agy plugin uninstall nanolize` |
| Pi | Update the clone. Pi reads a local package from its folder | `pi remove ./nanolize` |

To remove *nanolize* itself, delete `~/.local/share/nanolize`, the link `~/.local/bin/nanolize` and the cache `~/.cache/nanolize`.

## What a first run downloads

The first run fetches one tool for *nanolize* itself, [codegraph](https://github.com/colbymchenry/codegraph), into *nanolize*'s own cache (`~/.cache/nanolize/tools/`) to build a structure index of the code. Nothing is added to your `PATH` or to the repository. The repository's own dependencies are installed into the run's test environment, which may use the network.

Next: the [quick start](quick-start.md).
