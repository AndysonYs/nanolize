---
title: Checks and verification
description: How the original's behavior is frozen, how nano code is compared with it, and when repair stops.
---

A rewrite is accepted on evidence, not on the author's word. The evidence is the original's own behavior, recorded on the original and compared by plain code.

## 1. Freeze the checks

Existing tests are rarely enough for a rewrite: some are flaky, some capabilities have none, and some tests reach into internals that new code will not have. So the job works on the tests first, on the original:

1. **Keep what tests public behavior.** Tests that reach into internals are left out. What they test through the public interface is recovered into new test files.
2. **Record the baseline.** The original's checks for the selected capabilities are run, more than once. A check that fails on the original, or that does not give the same result each time, cannot be a criterion.
3. **Knock out each capability.** Every selected leaf is switched off in a copy of the original, and its checks run again. A test is valid when it notices that its capability was broken.
4. **Design the missing tests.** Where a knock-out goes unnoticed, a test designer writes tests against the public interface. Their expected results are captured on the original. A new test is accepted only when it is stable and catches the knock-out.
5. **Seal the contract.** The tests, the expected results and the selection together are the contract. From here on they do not change.

A leaf that still has no valid test is settled by `untested=`. By default it stays as the original's code. See [Keeping original code](../guides/keeping-code.md).

## 2. Write, apart from the tests

The author starts with a new context and an empty workspace. It receives the [behavioral specification](scope.md) of what was selected. It can also read, but not change, the original's source of the capabilities it works on and of those they depend on.

It never receives a test or the original's Git history.

The author writes its own code and copies none. It shares repeated logic, keeps public signatures, error messages and the strings the program reads at run time, and leaves out comments and docstrings that the code can do without. What it writes is compared with the original function by function, and the report says how much of the delivered code repeats the original.

## 3. Compare with the original

The verifier runs the frozen checks on the nano code and compares them with the baseline.

| A check that | Counts as |
| --- | --- |
| Passes as it did on the original | Passed |
| Fails where the original passed | A regression, sent to repair |
| Runs out of its time limit where the original passed | A failure, not a gap |
| Did not run, or was inconclusive for another reason | Unverified: a gap, never a pass |
| Belongs to a capability you removed | Out of scope: not run, not counted |

For a Python package, the verifier also installs the nano code into a fresh environment.

## 4. Repair

A regression goes back to the author as a short summary of the failure: which capability and check, the kind of error, where the new code failed, and what the failed assertion compared. The test itself stays hidden. The author repairs the code in place, and the code may grow. The verifier first runs the failed checks and the ones related to them. Once those pass, it runs every frozen check again.

Repair stops when every check passes, or at one of these limits:

| Limit | Value |
| --- | --- |
| Behavior repairs in one job | 6 |
| Repair rounds in a row without fewer failures | 3 |
| The job's time | By the size of the original, below |

There is no token limit by default: a job uses the account that your agent is logged in with.

When repair stops early, the version with the fewest failures is restored, verified in full once more, and delivered with its failures listed. See [What a run delivers](delivery.md).

### Time limits

A job's two time limits follow the original's source and configuration tokens:

| Original | Whole job | One agent call |
| --- | --- | --- |
| Below 50,000 tokens | 4 h | 1 h |
| Below 200,000 | 12 h | 2 h |
| Below 500,000 | 24 h | 3 h |
| Above | 48 h | 4 h |

## Three ways to cheat, closed

| An agent cannot | Because |
| --- | --- |
| Weaken a check | Tests and baselines are frozen, and only the verifier holds them. A run of only some of the checks never counts for delivery. |
| Fake a result | With bubblewrap installed, checks run in a sandbox: no network by default, and no sight of the original checkout or the job's state. Every pytest run also carries two hidden cases of the verifier's own (sentinel tests), and a run that reports them wrongly is rejected. |
| Deliver untested edits | A pass belongs to the exact files that were tested. Any later edit, even one that only shrinks the code, needs a full check again. |

## What a pass means

A passing check shows that the behavior it tests was kept. It does not prove that the two code bases are equivalent everywhere: tests establish only the comparisons that ran. Gaps and skipped paths stay visible in the report, so that you can judge them.
