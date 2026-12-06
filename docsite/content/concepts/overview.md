---
title: How a run works
description: Four roles, one firewall, and the stages that take a repository to its nano version.
---

*nanolize* does not trim a repository. It has the selected capabilities written again from scratch, and holds the new code to what the original does. This page is the map. The pages after it take each part in turn.

![The roles of a run and the tools the controller calls](../assets/pipeline.jpg)

## Four roles

| Role | What it does | What it never sees |
| --- | --- | --- |
| Controller | Decides what runs next | Source code and tests |
| Author | Writes and repairs the nano code | Any test |
| Test designer | Writes tests for what no test covers | The new code |
| Verifier | Runs the frozen checks, measures the size and packages the delivery. Plain code, not a model | |

The agent in your conversation is the host agent. It maps the capabilities and starts the job, in which the four roles work. It has read the original, so it never becomes the author: the author is always a fresh agent with a new context.

## The firewall

Writing code against tests that the writer can see invites shortcuts: fitting the code to the test cases, weakening a check, copying the original. *nanolize* keeps writing and checking on two sides of a firewall:

- The author never sees a test or the original's Git history. A repair is told what a failed assertion compared, and nothing else of the test.
- The test designer reads the original only, never the new code.
- No agent can edit or skip a frozen check. The verifier alone decides what passes.

[Checks and verification](verification.md) describes the safeguards behind it.

## The stages of a run

| | Stage | Who | Ends with |
| --- | --- | --- | --- |
| 01 | Discover | Host agent | A map of the repository's capabilities and checks, the behavioral specification, and a test environment |
| 02 | Select scope | You | The selection, submitted |
| 03 | Freeze contract | Job | The original's behavior recorded, and tests for what had none |
| 04 | Rewrite | Job | A first nano implementation, written from the specification |
| 05 | Verify & repair | Job | Every frozen check compared with the original |
| 06 | Deliver | Job | A result branch, a local copy and a report |

You act once, at stage 02. Everything after **Submit & start** runs in a background job.

The technical report counts five stages: it does not number Discover, and calls the others Select target, Freeze checks, Rewrite, Verify and Deliver.

## A flexible pipeline

There is no script to follow. Routine steps advance in a default order. At each decision the controller reads the state of the run and calls whichever of its forty tools the repository needs next: run a part of the checks, go back to an earlier version, merge two versions, or try several repairs side by side. Each tool checks its own prerequisites, so a required step cannot be skipped.

Work that does not depend on other work runs at the same time: the test designers, the checks of the freeze stage, and the authors of capabilities that do not build on each other. By default one job freezes the checks and then rewrites. With `pair=on` the two stages run at the same time on the two sides of the firewall, as the technical report draws them. See [Parallel runs and clusters](../guides/clusters.md).

## What never changes

- **Functionality comes before compression.** A repair may make the code grow. Once every check passes, that code is delivered: the job does not go on shrinking it.
- **The scope is fixed at Submit.** A missed size target never removes a capability.
- **Checks are frozen on the original.** Nothing can change them to get a pass.
- **Unrun is not passed.** A check that did not run stays a gap, and is reported as one.
- **Only tested code is delivered.** Any later edit needs a full check again.
- **The size is measured, not promised.** The target, half of the original's tokens, is advisory.

Read on: [Capabilities and scope](scope.md), [Checks and verification](verification.md), [What a run delivers](delivery.md).
