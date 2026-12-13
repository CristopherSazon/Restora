# When to write an ADR

ADRs live in this repository as `docs/adr/NNNN-kebab-slug.md`. `NNNN` is the next free number in that folder. Sections, in order: Status, Context, Decision, Consequences. A superseded ADR stays in the folder and names its replacement.

| The change | Write |
| --- | --- |
| A boundary that later work would otherwise undo: the database, the session store, a new framework, a new app | An ADR, in the same change as the code |
| How code is written day to day (names, layers, tests) | The matching file under `docs/conventions/`. No ADR |
| A word the product uses | `CONTEXT.md`. No ADR |
| True for one change only | The commit. Nowhere else |

Do not write an ADR for a choice a convention already states. Update that convention.

The ADR, the convention it affects, and the code land together.
