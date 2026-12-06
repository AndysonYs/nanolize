---
title: Parallel runs and clusters
description: Let more agents work at once, split a run into two jobs, and run a job's checks on compute nodes.
---

A run already does independent work at the same time. Two options add more. On a cluster with the Slurm scheduler, a job's checks can also run on compute nodes.

## More at once: `parallel=on`

```text
/nanolize:nanolize path/to/repo parallel=on
```

Parallel mode shortens the three places where a job waits longest:

| | By default | With `parallel=on` |
| --- | --- | --- |
| Freeze contract | One test designer for each capability, at once | The same, and more knock-outs and checks run at a time (streaming check freezing) |
| Rewrite | The capabilities of one dependency layer at once, up to four authors. A layer waits for the one it builds on | Every layer at once, up to eight authors, each in a workspace of its own. Their code is merged before it is verified (cross-layer authoring) |
| Repair | One author repairs the failures in turn | Several authors repair separate failures at once (split repair), or try different fixes for one failure side by side (speculative repair). The best verified version is kept, and the group counts as one repair |

The rules of acceptance do not change: parallel mode spends more agent tokens for less waiting, and relaxes no check.

## Two jobs: `pair=on`

A run is one job unless you ask for two. With `pair=on` it is a pair, on the two sides of the firewall, so that writing does not wait for the freeze:

| Job | Does |
| --- | --- |
| Main job | Freezes the checks and verifies |
| Draft job | Writes the first implementation meanwhile |

With a usable scheduler, the main job's checks run on a compute node while the draft job's authors write on this machine. With no scheduler installed, both jobs run on this machine.

A pair cannot be made on Windows, with a scheduler that is installed but cannot be used, or where no second clone of the repository can be made. An attended run then asks whether it should be one job, and an unattended run becomes one job and says why. Capabilities whose checks declare GPUs that this machine lacks are first settled as `untested=` says.

`pair=on` and `parallel=on` can be used together.

## Scheduler settings

On a machine without Slurm, everything runs where you started it. On one with Slurm, the agent finds the account, the partition and the QOS (quality of service) that the job's checks are submitted with. Name them yourself when it should not guess:

```text
/nanolize:nanolize path/to/repo account=NAME partition=NAME qos=NAME
```

`gpu_partition=` and `gpu_qos=` name the partition and the QOS for the checks that need GPUs.

*nanolize* looks for `sbatch`, `squeue`, `scancel` and `sinfo` on the `PATH` of its server.

## GPUs

Checks that declare GPUs need a machine or a node that has them. A capability whose checks cannot run here is settled by `untested=`, see [Keeping original code](keeping-code.md).

## Storage

The run's state directory and the repository's Git directory need a filesystem with file locks, such as a local disk. On one without them, some network and container mounts for example, the run refuses to start and names the directory.
