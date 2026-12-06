---
title: Keeping original code
description: Keep code as the original's on the selection page or with carry=, and decide with untested= what becomes of code that cannot be verified.
---

A run rewrites what you select. Some code should stay as it is: hand-tuned device kernels, data tables, or code that nothing on this machine can verify. Kept code, the technical report's whitelist, goes into the result byte for byte. No author writes it, and it counts on neither side of the size.

| Way to keep code | Use it when |
| --- | --- |
| The mark on the selection page | You decide while you choose the scope |
| `carry=` | You know the paths when you start the run |
| `untested=keep`, the default | The run finds that a capability cannot be verified here |

## On the selection page

Point at a row of the selection, and a small diamond shows at its end. Click it, or press K on the row, and the code under that row stays the original's. The row turns blue, and the meter says how much of the selection is kept.

Kept code is never edited, so it must not use code that the selection drops. Where it does, the page holds Submit back and says which file uses what.

## Keep files by path: `carry=`

| Value | Keeps |
| --- | --- |
| `carry=auto` | Device kernel code, such as CUDA, Metal and OpenCL sources, and nothing else |
| `carry=<paths>` | The files and folders you name, separated by commas |
| Both | `carry=auto,pkg/tables` |

```text
/nanolize:nanolize path/to/repo carry=awq/kernels/csrc
```

A path that matches nothing is refused, so a mistyped path is noticed at once. A kept file goes with its capability: where the selection leaves the capability out, its files are not in the result.

Before Submit, **Detailed progress** lists what could be kept, with the exact text to type. Files that are pure data tables are kept without any option.

## Code that cannot be verified here: `untested=`

Sometimes nothing on this machine can verify a capability: the hardware is missing, or no valid test exists and none could be designed.

| Value | The capability is |
| --- | --- |
| `untested=keep` (default) | Kept as the original's code |
| `untested=rewrite` | Rewritten by an author, with no test behind it |
| `untested=drop` | Left out of the result |

A broken test environment is a different case: a module that does not import, or a package that could not be installed. Such a capability is always kept as the original's, with the advice to repair the environment and run again, unless you typed `untested=rewrite`.

:::caution
`untested=drop` never removes a required capability, a path under `carry=`, or a capability that something you keep needs. But what is needed is read from declared dependencies, imports and checks. A capability that is reached only by a name built at run time, such as a backend picked by a string, is not seen as needed, and `drop` leaves it out. Keep it with `carry=<path>`.
:::

## In the report

The summary names first what was left out and what was kept as the original's. Neither is a gap, and dropped code is never counted as compression.

Kept code is not tested. The one check is that the names it imports from rewritten code still exist.
