# Agent instructions — Restora

Restora is a cafe ordering app. A guest scans a table code, browses the menu, and places an order. Staff watch the tables and move orders through the kitchen. Ai Server answers from menu items that exist.

This file is the index. Everything it links is law for work done in this repository. `AGENTS.md` and `docs/conventions/index.md` list the same guides; a change to one updates the other in the same session.

The harness for now is three folders: `docs/adr/`, `docs/conventions/`, and `docs/agents/`.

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

## Decisions

When a change is an ADR, a convention, or a glossary term: `docs/agents/adr.md`.

## Agent files

What this index contains, and how it stays current: `docs/agents/agent-files.md`.
