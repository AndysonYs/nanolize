---
title: Capabilities and scope
description: What the capability graph is, what is selected by default, and what the selection fixes.
---

Before anything is rewritten, the host agent maps what the repository can do. You choose from that map, and the choice is the scope of the run. Everything selected is an obligation, and nothing else is rewritten.

## The capability graph

A capability is something the code does for its users, such as a command, a model family or a file format. It is not a folder: one file may serve several capabilities, and one capability may live in many files. Capabilities form a tree. Each leaf carries the source files that implement it and the checks that test it.

The host agent prepares two things from the map:

| | For | Holds |
| --- | --- | --- |
| The capability graph | You | Capabilities, their sizes in tokens, their dependencies and their checks |
| The behavioral specification | The author | What the selected capabilities have to do |

## The behavioral specification

The author writes from a specification, not from the tests. It fixes what callers rely on and leaves the rest free:

| Part | Fixes | Example |
| --- | --- | --- |
| API | Public names and signatures | `fetch(url, timeout=5)` |
| Behavior | Outputs and error handling | Follows redirects, fails on 404 |
| Config | Settings and default values | `timeout=5`, `retries=3` |
| CLI | Command flags and help text | `--output FILE`, `--quiet` |
| Whitelist | Files kept unchanged, see [Keeping original code](../guides/keeping-code.md) | Device kernels, data tables |

File layout and internal names are free: the author may merge twelve files into two modules.

## What is selected by default

The selection starts from **Core features**: the usable core and everything it depends on. **All features** selects every capability, and `scope=all` starts a run that way. From either you tick and untick single capabilities; [The run pages](../guides/run-page.md) describes the controls.

A capability with a lock cannot be removed. The usual reasons:

- **Foundations**, which the map marks as required, or which the core needs.
- **Dependencies** of something you keep. Remove the capabilities that need one, and it becomes optional again.

## The scope check

A selection can separate code that belongs together: a kept file may import a removed one, or a kept test may read a removed configuration file. *nanolize* checks the selection for this while you choose, and again when you submit.

Where kept code uses removed code, the page holds Submit back and says what it found. Change the selection, or write why the job should start as it is. Other findings are listed as notes beside Submit.

## What the selection fixes

After **Submit & start**:

- Only what you kept, and what it needs, is rewritten, checked and repaired.
- Checks of capabilities you removed are neither run nor counted as passes.
- The scope stays as it is until delivery. A size target that is missed does not remove a capability. The one exception is `untested=drop`, which leaves out a capability that nothing here can verify.

## Code that stays as it is

Some code should not be rewritten, or cannot be verified on your machine. It can stay in the result as the original's, byte for byte: mark it on the selection page, or name it with `carry=`. See [Keeping original code](../guides/keeping-code.md).
