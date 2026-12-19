# Efficiency

Repo-local policy for token-efficient develop work. `/tdd` reads this file at session start.

**Off.** Ponytail and caveman stay off unless the owner opts in for a specific session.

## Lean track

| Setting | Value |
| --- | --- |
| **Lean track** | off |
| **Ponytail in TDD** | off |
| **Ponytail intensity** | — |
| **Caveman auto-enable** | off |
| **Caveman intensity** | — |

## When a session may opt in

| Situation | Consider |
| --- | --- |
| Long batch, tickets fully specified | Ponytail lite, for that session only |
| Architecture, unfamiliar code, subtle bugs, UI polish | Keep both off |

Opt in by editing this file for the session and reverting it afterwards, or by the owner saying so in the task. Do not enable either for a feature whose behaviour is still being discovered.
