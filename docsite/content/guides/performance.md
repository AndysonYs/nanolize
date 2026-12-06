---
title: Performance acceptance
description: Hold the nano code to what the project itself declares about its performance.
---

By default a job measures and reports nothing about performance. With `performance=on` the nano code is also held to the original's performance, with this priority: behavior, then performance, then size.

```text
/nanolize:nanolize path/to/repo performance=on
```

## What is measured

Only what the project itself declares: a statement about performance in its README or documentation, or a task that its own benchmark code measures. Each is a claim, with its source and the capability it belongs to.

1. The host agent searches the tracked files for such statements and benchmarks. It runs nothing.
2. Before **Submit & start**, **Detailed progress** lists the claims, and says how each will be measured, or why not.
3. While the checks are frozen, test designers write a benchmark for each claim. A claim that names the project's own benchmark command is measured by that command. A benchmark becomes a criterion only after it noticed an artificial slowdown of its capability.
4. A version that passed every behavior check is measured against the original. The two are run alternately on the same machine.

A project that declares nothing about its performance is held to nothing, and the result says so.

## What can be measured

| The capability's source | Measured |
| --- | --- |
| Python | Yes |
| C, C++, Rust, Go | Where the job can build the project |
| JavaScript, TypeScript | Where its tests run under vitest or Jest |
| Anything, by the project's own benchmark command | Yes |

A claim on a capability that the selection leaves out, or that is kept as the original's, is listed as not measured, with the reason.

## When the nano code is slower

A version counts as slower only beyond 20%. It then gets up to two performance repairs, counted apart from behavior repairs. What then remains is delivered with a gap, never as a failure:

| Gap | Meaning |
| --- | --- |
| `performance_not_preserved` | A benchmark stayed slower than the original |
| `performance_not_measured` | A claim should have been measured, and the measurement decided nothing |

Either gap makes the run end as Completed with gaps.

## Limits

| Limit | Value |
| --- | --- |
| Claims in one run | 10 |
| Timed benchmarks in one run | 20 |
| Rounds in one measurement | 5 |
