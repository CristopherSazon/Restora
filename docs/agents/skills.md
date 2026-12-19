# Skills and prompts

Cinco skills are installed in the agent host. They are not copied into this repository. This file is the rule for which skill to run. `AGENTS.md` points here.

## Which skill

| Situation | Skill |
| --- | --- |
| The issue is new, vague, or not triaged | `/triage`. An agent does not move an issue to `ready-for-agent` or `ready-for-human` on its own. |
| A design choice has more than one defensible answer | Stop. `/grill-me` with the owner. Do not pick inside `/implement`. |
| The issue is `ready-for-agent` and the behavior is specified | `/implement` |
| The issue is `ready-for-agent` and the behavior should be pinned by a test first | `/tdd` |
| The work is committed and the owner asked for a review | `/code-review`. Bounds are in `docs/agents/pull-requests.md`. |
| You need a branch name or a commit subject | `/git-name`, then `docs/agents/git-naming.md` |

`/loop` is not used. The issue tracker is local markdown. `/write-tests`, `/implement`, and `/code-review` read every file in `docs/conventions/`.

## What a prompt contains

Name this repository. Then:

1. The scratch issue path, when the work has one.
2. The behavior to change, in the words the issue uses.
3. The app if it is already known (`apps/menu`, `apps/tables`, `apps/orders`, `apps/staff`, `apps/ai`).
4. What is out of scope.
5. The test command, `python manage.py test`, when the change has a behavior to pin.

A prompt does not include a request to switch frameworks, to open a pull request, or to close the issue. Those are separate decisions.

## Where the answer goes

| Kind of outcome | Destination |
| --- | --- |
| A decision that binds later work | ADR, per `docs/agents/adr.md` |
| A day-to-day rule | `docs/conventions/` |
| A term | `CONTEXT.md` |
| Notes that die with the issue | One comment under `## Comments` on the scratch issue: Decisions, Scope, Non-goals, Docs updated, Pickup notes |
