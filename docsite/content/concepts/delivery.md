---
title: What a run delivers
description: The result branch, the local copy and the report, and the three statuses a delivery can have.
---

A run ends with code you can inspect, a report of the evidence, and a status that says how far the evidence goes.

[![A finished run: the status, the checks that passed, and the link to the report](../assets/run-delivered.png)](../assets/run-delivered.png)

## What you get

| Deliverable | Where |
| --- | --- |
| Result branch | In your repository, named after the agent that wrote it: `claude/nanolize-<job id>`, `codex/nanolize-<job id>`, `agy/nanolize-<job id>` or `pi/nanolize-<job id>` |
| Local copy | Beside the repository: `<repo>-nanolized-<YYYYmmdd-HHMMSS>`, the delivered code as a standalone repository of one commit |
| Report | **Open the report** on the run page: every check, the size, the repairs |

*nanolize* never merges a result branch, and pushes nothing by itself. **Upload to GitHub** on the detailed run page creates a private repository from the local copy, with the GitHub CLI's login.

The author starts from an empty workspace, so the delivered code holds what the authors wrote, what was kept as the original's, and the tests. The tests that the job designed are under `tests/nanolize_contracts/`. Stage 06 of the detailed run page lists what the result lacks against the original, such as the README, the licence, examples and data. Copy what you need from your original branch.

## How a run can end

| Status | Meaning |
| --- | --- |
| **Succeeded** (`succeeded`) | Every frozen check passes, and nothing is left unverified. |
| **Completed with gaps** (`completed_with_gaps`) | Every check that ran passes, and something could not be verified. The report names each gap. |
| **Delivered with failures** (`delivered_with_failures`) | Repair stopped before every check passed. The version with the fewest failures is delivered, with its failing tests listed for you. |

Delivered with failures is final: the job cannot be resumed. The run page lists each failing test with a one-line problem, and the report gives only their number. To try again, start a new run.

A job can also be paused or cancelled before it delivers. See [Stop, resume and reset](../guides/housekeeping.md).

## Gaps

A gap is something the run could not establish. It is never counted as a pass, and never hidden. Common ones:

- A capability was rewritten under `untested=rewrite`, with no valid test behind it.
- A check did not run on this machine, or does not give the same result each time on the original.
- No installation check was configured, so a fresh installation was not tried.
- With [performance acceptance](../guides/performance.md) on, a benchmark stayed slower than the original, or could not be measured.

## The report

Where code was kept as the original's, the report says so first. Then come the two outcomes side by side, the behavior checks and the code simplification, and the capability tree under them. Each capability shows its size before and after, its checks and its repairs.

[![The report: what was kept, the behavior checks, the code simplification, and the capability tree](../assets/report.png)](../assets/report.png)

## The size

Sizes are counted in source and configuration tokens, with one pinned tokenizer that ships with *nanolize*. Physical lines are informational only. Code kept as the original's counts on neither side.

The report gives the whole original, the part of it that you selected, and the nano code. It keeps the reduction that comes from the selection apart from the reduction that comes from the rewrite. The two percentages have different denominators and are not to be added.

To count a directory yourself:

```bash
nanolize count-tokens path/to/dir
```
