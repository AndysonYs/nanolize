---
title: Command line
description: One command, for looking after runs and measuring sizes.
---

The runtime installs one command, `nanolize`. A run from a conversation needs none of it: the agent calls the same operations through the MCP server. Use the command to look after runs and to measure.

```bash
nanolize --help            # every command
nanolize COMMAND --help    # one command's arguments
nanolize --version
```

Commands that act on a run take `--state-root`, the run's state directory: `nanolize-runs/<repo>/state` beside the repository. The ids are folder names in it: `runs/RUN_ID`, `reviews/REVIEW_ID` and `jobs/jobs/JOB_ID`. Commands that run the repository's code or an agent need `--allow-execution`.

## Look after runs

| Command | Does |
| --- | --- |
| `nanolize stop` | Cancels running jobs, and stops run pages, review services and MCP servers that an older version left. `--dry-run` lists them first |
| `nanolize reset PATH` | Removes *nanolize*'s own runs, jobs, worktrees, branches and test environment for a repository. A dry run unless `--yes` |
| `nanolize run-watch` | The run in a terminal: a stage bar, and the agents' output |
| `nanolize run-dashboard-restart RUN_ID` | Serves an existing run page again |
| `nanolize job-status REVIEW_ID JOB_ID` | One job's state |
| `nanolize job-hold REVIEW_ID JOB_ID` | Stops a job after its current step. It can be resumed |
| `nanolize job-resume REVIEW_ID JOB_ID` | Continues a held, paused or cancelled job from its checkpoint |
| `nanolize job-cancel REVIEW_ID JOB_ID` | Cancels a job |

[Stop, resume and reset](../guides/housekeeping.md) has the details.

## Measure and record

| Command | Does |
| --- | --- |
| `nanolize count-tokens [PATH]` | Counts the source and configuration tokens of a directory or a file, as a job's size measurement does. Runs nothing |
| `nanolize trajectory record` | Records what a run did as one file. `nanolize trajectory site` makes a page of such files |
| `nanolize task-effort-measure`, `nanolize task-effort-report` | Measure and report what an agent spends on a set of tasks, on the original and on the nano version |

To record a run as it goes and make one page of it:

```bash
nanolize trajectory record --state-root STATE --output run.json --site run.html --follow
```

## Serve the agent

| Command | Does |
| --- | --- |
| `nanolize serve` | Runs the MCP server on stdio. This is what an MCP configuration written by hand starts. The plugins start the same server after checking its version |

`nanolize COMMAND --help` lists every argument, and the documents in the repository describe the commands in detail; see [More documents](documents.md).
