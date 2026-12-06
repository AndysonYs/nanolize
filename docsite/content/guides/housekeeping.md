---
title: Stop, resume and reset
description: End what a run left running, continue a job that stopped, and start again from zero.
---

A run leaves processes behind: its run page, the service behind the selection page (the review service), and sometimes a job.

## Stop what is running

List first, then stop:

```bash
nanolize stop --dry-run    # list run pages, review services, running jobs and old MCP servers
nanolize stop              # cancel running jobs, stop pages, review services and MCP servers left by an older version
nanolize stop --all        # also stop the MCP servers of other open conversations
```

From a conversation, type `/nanolize:nanolize stop` in Claude Code, `$nanolize stop` in Codex, `/nanolize stop` in Antigravity CLI or `/skill:nanolize stop` in Pi.

:::caution
`stop` acts on every run of this user on the machine, not on this conversation's alone. A running job ends cancelled.
:::

## Hold and resume a job

To stop one job after its current step and keep it resumable, hold it. Resume it when you are ready:

```bash
nanolize job-hold   REVIEW_ID JOB_ID --state-root STATE
nanolize job-resume REVIEW_ID JOB_ID --state-root STATE --allow-execution
```

`STATE` is the run's state directory, `nanolize-runs/<repo>/state` beside the repository. `REVIEW_ID` and `JOB_ID` name the job: they are the folder names under `STATE/reviews/` and `STATE/jobs/jobs/`, and the agent that started the run has both.

A job saves checkpoints as it works, and resumes from the latest one. It pauses by itself when it runs out of its time limit, or when something it needs is missing, such as a compute node or checks that cannot run here. Its last event on the run page says why.

| A job that | Can be resumed |
| --- | --- |
| Was held, or paused by itself | Yes |
| Was cancelled after its first checkpoint | Yes |
| Was cancelled before its first checkpoint | No |
| Ended `delivered_with_failures` | No: the status is final |

A job that ran out of time can be given more, or told to deliver what it has:

| Add to `job-resume` | Does |
| --- | --- |
| `--add-seconds N` | Adds run time. A job that ran out of time continues from its checkpoint |
| `--deliver` | Delivers the best version there is, with what it still fails listed |

A job resumes under the version of *nanolize* that created it: upgrading *nanolize* never changes a run that is under way.

The detailed run page can also cancel and resume a job.

## Read a job's state

```bash
nanolize job-status REVIEW_ID JOB_ID --state-root STATE
```

## Start again from zero

`reset` removes what *nanolize* made for one repository. It prints a plan first and acts only with `--yes`:

```bash
nanolize reset path/to/repo           # dry run: lists what would be removed
nanolize reset path/to/repo --yes     # stop, cancel, remove and delete
```

| Removed | Kept |
| --- | --- |
| The working folder beside the repository, with its run state, notes and test environment | The repository's own files and uncommitted changes |
| The run pages, reviews and jobs recorded there | Your other branches and worktrees |
| The jobs' worktrees and result branches, and the run's input branches | Unrecognized files in the working folder |

The local copies, `<repo>-nanolized-<stamp>`, are repositories of their own and are not touched.
