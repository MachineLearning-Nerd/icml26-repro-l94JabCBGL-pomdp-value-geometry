# Branch and history audit

## Final branch policy

This repository has one intentionally simple published branch:

~~~text
main
~~~

There are no orx/*, experiment, repair, or release branches to interpret.
The branch name was already clean, so no branch rename was needed. main is
the reproducible publication snapshot.

## Repository rename

| State | Repository |
| --- | --- |
| Original | MachineLearning-Nerd/icml26-repro-l94JabCBGL-pomdp-value-geometry |
| Final | [MachineLearning-Nerd/icml26-pomdp-value-function-geometry](https://github.com/MachineLearning-Nerd/icml26-pomdp-value-function-geometry) |

The original repository had exactly one remote branch, main, and two commits:

| Original commit | Message | Identity action |
| --- | --- | --- |
| e80c2aa71f20c3513c6cc3cd80f36e5e47807bc | Reproduce POMDP value-function geometry claims | rewritten to the canonical identity |
| 0c14b8be204bd99cbc2e651d5ab3e082cbfba07a | Add Trackio evidence and queue publication | rewritten to the canonical identity |

The identity-normalized equivalents are:

| Original | Rewritten |
| --- | --- |
| e80c2aa71f20c3513c6cc3cd80f36e5e47807bc | e691fe39696c9682dc820d4aa1ef4cc4f9c9d5e9 |
| 0c14b8be204bd99cbc2e651d5ab3e082cbfba07a | 890a4fad3fd6c7a102c6536e6e1d5b1aa30a490b |

All final reachable commits must use:

~~~text
MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>
~~~

The final publication tip and GitHub refs are checked by
[verify_final.py](verify_final.py), so this record does not rely on a manual
branch-list screenshot.

## Recovery record

Before rewriting identity history, a complete local bundle was created and
verified on 2026-08-15. It is intentionally outside the repository because it
contains the superseded author identity:

~~~text
/tmp/icml112-recovery.ux7FUz/before-identity.bundle
~~~

The bundle contained the original main, origin/main, origin/HEAD, and HEAD refs
and passed git bundle verify. It is not part of the public reproduction
artifact.
