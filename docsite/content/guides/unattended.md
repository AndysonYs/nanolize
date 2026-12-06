---
title: Unattended runs
description: Let a run go from start to end with nobody at the keyboard.
---

By default a run waits for you once, at **Submit & start**. With `unattended=on` the agent submits the selection you named and works round errors by itself.

:::tabs
== Claude Code
```text
/nanolize:nanolize path/to/repo scope=all unattended=on
```
== Codex
```text
$nanolize path/to/repo scope=all unattended=on
```
== Antigravity CLI
```text
/nanolize path/to/repo scope=all unattended=on
```
== Pi
```text
/skill:nanolize path/to/repo scope=all unattended=on
```
:::

## 1. Name the scope

Nobody will be there to tick boxes, so the scope comes from the invocation: `scope=core` (the default) or `scope=all`. `carry=` and `untested=` settle in advance what becomes of code that should stay, or that cannot be verified. See [Options](../reference/options.md).

## 2. Allow the tools

Nobody answers a permission prompt either. Before the run, let the conversation call the *nanolize* tools, the shell and the file tools without asking.

:::tabs
== Claude Code
Start the conversation in a permission mode that does not ask. To keep a mode that asks for everything else, allow the plugin's tools in `.claude/settings.json`, together with the shell and file tools that the discovery stage uses:

```json
{ "permissions": { "allow": ["mcp__plugin_nanolize_nanolize__*"] } }
```
== Codex
Allow the tools of the `nanolize` server in Codex's settings for the approval of MCP tool calls. A call that Codex refuses never reaches *nanolize*.
== Antigravity CLI and Pi
Allow the tools of the `nanolize` server, the shell and the file tools the way the agent's own documentation describes, so that no call waits for an approval.
:::

## What the agent does differently

- It submits the selection itself. The run page shows this as the host agent's step, not as yours.
- It works round errors, and records each one in `issues.md` in the run's working folder.
- It still commits nothing on your branch, merges nothing and uploads nothing.

As in every run, the job itself does not wait for you: what its controller would ask goes on record, and the job goes on.

## Afterwards

Read the agent's final summary, `issues.md` and the report. Then [stop what is left running](housekeeping.md).
