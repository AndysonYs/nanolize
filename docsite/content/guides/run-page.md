---
title: The run pages
description: One link for a run. Choose the scope, watch the run, and read the report.
---

Every run has one link. The agent gives it to you when the run starts. Behind it are three views:

| View | For |
| --- | --- |
| **Overview**, the page the link opens | The whole run in one picture, and the selection of the scope |
| **Detailed progress** | Every step, agent and check |
| **Report**, after delivery | The evidence: checks, sizes and repairs |

The technical report calls the selection the review page, and Detailed progress the run page.

## Open it

The page is served on this machine only, on `127.0.0.1`, and only for whoever opens the link the agent gives: the link carries the page's key. To view it from another machine, forward the port of your link:

```bash
ssh -L PORT:127.0.0.1:PORT you@the-machine
```

`PORT` is the number after `127.0.0.1:` in the link.

Add `--cn` to the invocation for a page in Chinese.

## Overview

[![The overview while a job rewrites: one star for each capability, in the color of its state](../assets/run-overview.png)](../assets/run-overview.png)

The overview draws the repository as a sky. Each star is a capability, and its color says how far it is:

| Color | State |
| --- | --- |
| Dim white | To rewrite: selected, nothing more yet |
| Bright white | Frozen: its tests stand on the original |
| Dark green | Rewritten: an author has written it |
| Bright green | Verified: its tests pass on the nano code |
| Red | Failed: a check of it fails |
| Blue | Kept: the code stays the original's |
| Yellow ring | Cannot be verified, or only in part |

Around the sky:

- **Top**: the run's state in a word, and how long it has run. The browser tab says "Needs you" while the run waits for you.
- **Bottom**: the stage, a count for each state, and the percentage. Point at a count to light up the capabilities it counts.
- **A star**: point at it for its card, with its tests, its files and tokens, and who works on it now.
- **Find a capability** searches by name. **Capability list** shows everything as a table. **3D | 2D** lays the tree flat.

## Choose the scope

When the capability graph is complete, the overview lays it out as a tree and waits for you:

[![The selection: a tree of capabilities with tick boxes, the presets, and Submit](../assets/select.png)](../assets/select.png)

| On the page | What it does |
| --- | --- |
| **Core features**, **All features** | Presets. Core features, the usable core with what it depends on, is where the page starts |
| A tick box | Keeps or removes one capability, with what follows from it |
| A lock | The capability has to stay. Point at the row to read why |
| The diamond that shows at the end of a row, or the K key | Keeps that code as the original's: nobody rewrites it. Its row turns blue |
| The meter | How much of the code the selection keeps, and how much of that stays as the original's |
| **Agent** | A panel that asks the agent. **Suggest ways to choose** proposes two to four whole selections, each for a use it names. Or type one line, such as "keep only what inference needs" |
| **Submit & start** | Starts the job. There is no second confirmation |

Nothing the agent proposes is submitted for you: Submit stays yours. If Submit is held back, the page says what has to be looked at first.

## Detailed progress

**Detailed progress** on the overview opens the page with everything:

[![The detailed page: what runs now, the path through the stages, and the agents](../assets/run-detail.png)](../assets/run-detail.png)

| Part | Answers |
| --- | --- |
| Header | The run's state, its stage and its job. **Notify me** shows one desktop notice when the run comes to need you, or ends. |
| Now | What the run is doing or waiting for, and who is doing it. Where a paused job asks you something, the question stands here with a box for the answer. |
| Flow | The path through the six stages as it was taken. Each row is one lap: a new one starts each time the run goes back to an earlier stage. |
| Agents | Who hands work to whom. |
| Progress | The tokens used, and the run time against its limit. |
| Stage detail | The selected stage's records, and the function graph. Before Submit, stage 02 also lists what could be kept, with the `carry=` text to type, and the performance claims. |
| Activity | Every step in order. |

The picture shows a run with `parallel=on` and `pair=on`, so it has two jobs, and eight authors write at once.

The function graph is the capability tree with results on it. Under each capability stand its tests, each with its own result in every round. A capability is never shown as passed while one of its checks is unverified.

After delivery, stage 06 shows the status, the local copy and **Upload to GitHub**. After a delivery with failures it lists every failing test.

## Report

Once a job has delivered, **Open the report** leads to its report, described in [What a run delivers](../concepts/delivery.md). The data can be downloaded as JSON.

## In a terminal

```bash
nanolize run-watch --state-root path/to/nanolize-runs/repo/state
```

`run-watch` prints a stage bar and the agents' output as it comes. It only reads saved state.

## Open a page again

A page stops by itself once its job has finished and nobody has viewed it for an hour. To serve it again, use the run's id, which the agent gives you together with the link:

```bash
nanolize run-dashboard-restart RUN_ID --state-root path/to/nanolize-runs/repo/state
```
