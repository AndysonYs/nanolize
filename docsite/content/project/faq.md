---
title: FAQ
description: Short answers to what people ask first.
---

## Is *nanolize* a model?

No. Install *nanolize* once, name a repository, and the coding agent you already use does the rewrite.

## Does a run change my repository?

Not your files, and not your branch. A run works in `nanolize-runs/<repo>/` beside the repository, and adds branches of its own to the repository: an input branch and a result branch. *nanolize* never merges a result branch, and nothing is uploaded unless you ask for it. See [Files and branches](../reference/files.md).

## Does a passing run prove that the nano code is equivalent?

No. A passing check shows that the behavior it tests was kept. Tests establish only the comparisons that ran, so the report keeps every gap visible. See [Checks and verification](../concepts/verification.md).

## My repository has no tests. Can I *nanolize* it?

Yes. The job designs tests for the selected capabilities that no test covers, and validates them on the original: a new test counts only when it notices that its capability was switched off.

## What if the nano code misses the size target?

It is delivered all the same. Functionality comes before compression: the target is advisory, a repair may make the code grow, and a missed target never removes a capability. The report gives the size that was reached.

## Can it keep some code exactly as it is?

Yes. Mark it on the selection page, or name it with `carry=`: such files stay the original's, byte for byte. See [Keeping original code](../guides/keeping-code.md).

## Which agents can I use?

Claude Code, Codex, Antigravity CLI and Pi: the repository ships a plugin or a package for each. Any other agent that speaks MCP can start the server itself. See [Installation](../getting-started/installation.md).

## Which languages does it work on?

*nanolize* has rewritten repositories in Python, C, C++, Rust, Go, JavaScript and TypeScript. Python has the fullest support. Node and TypeScript projects get an environment and checks of their own, and C, C++, Rust and Go projects are built and checked by commands. See [Examples](../getting-started/examples.md) and [More documents](../reference/documents.md).

## How much smaller will my repository be?

It depends on the code. On nine full rewrites the nano code is 45.3% smaller on average. A rewrite of selected features can be far smaller, since what you leave out is gone too. See [Examples](../getting-started/examples.md).

## How long does a run take?

It depends on the size of the repository and on the agent. A job's time limit follows the size of the original, from 4 hours to 48. `parallel=on` and `pair=on` shorten the wait. See [Parallel runs and clusters](../guides/clusters.md).

## Can a run go on without me?

Yes, with `unattended=on`. See [Unattended runs](../guides/unattended.md).

## How do I stop everything?

`nanolize stop`. It cancels running jobs and stops the pages and services that runs left behind. See [Stop, resume and reset](../guides/housekeeping.md).
