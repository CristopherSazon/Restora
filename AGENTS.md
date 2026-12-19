# Agent instructions — Restora

Restora is a cafe ordering app. A guest scans a table code, browses the menu, and places an order. Staff watch the tables and move orders through the kitchen. Ai Server answers from menu items that exist.

This file is the index. It is read by every agent host (Claude Code via `CLAUDE.md`, Cursor via `.cursor/rules/agents.mdc`). Everything it links is law for work done in this repository. `AGENTS.md` and `docs/conventions/index.md` list the same guides; a change to one updates the other in the same session.

## Principles

1. **Humans stay the deciding factor.** The codebase is optimised for human comprehension and review first, agent throughput second. Where the two conflict, legibility wins. Prefer explicit over clever, and the existing pattern in the file you are editing over a new pattern. Agents propose; humans review and decide.
2. **One repository.** Application code, settings, and this harness are committed here. The default branch is `main`.
3. **Preserve behaviour.** Match the feature you are editing: its views, templates, and tests. A behaviour change needs to be named. Do not restyle the stack inside a feature change.
4. **The simpler option wins ties.** Fewer moving parts, one place to look, one tool per job.

## Where code goes

| You are changing | Place |
| --- | --- |
| Menu, the guest page, Ai Server answers | `apps/menu/` |
| Tables, the scan code, who may order | `apps/tables/` |
| A placed order and its lines | `apps/orders/` |
| The staff board and sign-in | `apps/staff/` |
| The model client | `apps/ai/` |
| Settings, the production process, this harness | `restora/`, `docs/` |

Read `docs/conventions/architecture.md` before adding a module. Queries and rules belong in that app's `services/` package. Views call it and do not query the database.

## Guides (`docs/conventions/`)

Read `docs/conventions/index.md` first. Every file below is engineering law, not background reading.

- `docs/conventions/stack.md` — language, framework, data stores, commands
- `docs/conventions/architecture.md` — the apps and where a change lands

## Domain docs

`CONTEXT.md` at the root is the glossary: use its terms, never the synonyms it tells you to avoid. Decisions live in `docs/adr/`. See `docs/agents/domain.md`.

## Workflow (Cinco)

The Cinco skill set (`/triage`, `/implement`, `/tdd`, `/grill-me`, `/code-review`, …) is installed in the agent host, not vendored in this repo.

### Issue tracker

Local markdown under `.scratch/<feature>/`. See `docs/agents/issue-tracker.md`.

### Triage labels

State roles: `docs/agents/triage-labels.md`.

### Triage gate

`/triage` is the inbox gate. Issues move from `needs-triage` to `ready-for-agent` or `ready-for-human` only through a grilling session with the owner or the owner marking a trivial issue ready. **An agent never promotes an issue to ready on its own judgment.** If a ready issue hides a real design fork mid-implementation, stop and bring it back. Never close or discard an issue unilaterally.

### Grilling output

A grilling session ends with one summary under `## Comments` on the scratch issue (Decisions, Scope, Non-goals, Docs updated, Pickup notes). Knowledge that outlives the issue goes to `CONTEXT.md`, an ADR, or a guide. Knowledge that dies with the issue stays in that comment.

### Implementation

`/implement` and `/tdd` pick up `ready-for-agent` issues. Work ends at a committed diff. Agents do not push and do not open pull requests unless the owner says so. Issues close through the merge, not by hand.

`/loop` is not used. The issue tracker is local markdown.

### Git naming

Branch and commit recipes: `docs/agents/git-naming.md`. Pull-request flow, the review checklist, and what an AI review may block: `docs/agents/pull-requests.md`. Commits and pull requests name the human only. A coding agent is never a co-author and is never mentioned in a message, trailer, or pull request body.

### Skills and prompts

Which skill to run, and what a prompt contains: `docs/agents/skills.md`.

### Agent files

What `AGENTS.md`, `CLAUDE.md`, and `.cursor/rules/agents.mdc` contain, and how they stay current: `docs/agents/agent-files.md`.

### Decisions

When a change is an ADR, a convention, or a glossary term: `docs/agents/adr.md`.

### Efficiency

Ponytail and caveman settings: `docs/agents/efficiency.md`.

### Docs router

Where ADRs and the other harness docs live: `docs/agents/docs.md`.
