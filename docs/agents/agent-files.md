# Agent files

This repository has one harness. The agent reads `AGENTS.md` at the root.

`.cursor/rules/agents.mdc` is `alwaysApply: true` and tells the agent to read `AGENTS.md` before any task. `.cursor/` stays gitignored except that file.

## What `AGENTS.md` contains

Short sections, each one a pointer. The rules live in the linked file, not pasted back into `AGENTS.md`.

1. One paragraph: what this repository is.
2. **Engineering conventions** → every file under `docs/conventions/`, read before editing. The list matches `docs/conventions/index.md`.
3. **Domain docs** → `CONTEXT.md` and `docs/agents/domain.md`.
4. **Decisions** → `docs/adr/` and `docs/agents/adr.md`.

For now the harness is those three folders. Do not add issue-tracker, triage, or graphify pages until that work is asked for.

## How they stay current

- A convention change edits that convention and the `AGENTS.md` list in the same session.
- `AGENTS.md` and `docs/conventions/index.md` list the same guides.
- Do not create an empty ADR or convention so the tree matches. Add it when a decision or a rule exists.
- Commits name the human only. A coding agent is never a co-author and is never mentioned in a message or trailer.
