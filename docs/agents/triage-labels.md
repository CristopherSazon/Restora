# Triage labels

Maps Cinco triage roles to the `Status:` line this repo writes on a scratch issue. `/triage` reads this file.

| Canonical role | Label in our tracker | Meaning |
| --- | --- | --- |
| `needs-triage` | `needs-triage` | Maintainer needs to evaluate this issue |
| `needs-info` | `needs-info` | Waiting on more information |
| `ready-for-agent` | `ready-for-agent` | Fully specified, ready for an agent |
| `ready-for-human` | `ready-for-human` | Requires human implementation |
| `wontfix` | `wontfix` | Will not be actioned |

When a skill mentions a role, use the label string from this table.

Local markdown uses a `Status:` line instead of labels. See `docs/agents/issue-tracker.md`.

## Loop merge and batch labels

This repo uses local markdown. `/loop` is not used. Keep Module, Batch, and Merge policy in issue bodies. Do not apply `merge:auto`, `merge:human`, or `batch:*` labels.

## Wayfinder labels

Used by `/wayfinder`. See `docs/agents/issue-tracker.md`.

| Label | Meaning |
| --- | --- |
| `wayfinder:map` | The map index issue. Destination, Notes, Decisions so far, Not yet specified, Out of scope |
| `wayfinder:research` | Child ticket. Research |
| `wayfinder:prototype` | Child ticket. A cheap artifact to raise fidelity |
| `wayfinder:grilling` | Child ticket. A decision via `/grill-me` |
| `wayfinder:task` | Child ticket. Manual unblocker work |

Exactly one `wayfinder:<type>` label on each child ticket. The map itself uses only `wayfinder:map`.
