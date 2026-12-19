# Agent files

This repository has one harness. The agent reads `AGENTS.md` at the root.

`CLAUDE.md` in the same root contains only:

```markdown
# CLAUDE.md

@AGENTS.md
```

`.cursor/rules/agents.mdc` is `alwaysApply: true` and tells the agent to read `AGENTS.md` before any task. `.cursor/` stays gitignored except that file.

## What `AGENTS.md` contains

Short sections, each one a pointer. The rules live in the linked file, not pasted back into `AGENTS.md`.

1. One paragraph: what this repository is.
2. **Issue tracker** → `docs/agents/issue-tracker.md` (local markdown under `.scratch/<feature>/`).
3. **Triage labels** → `docs/agents/triage-labels.md`.
4. **Domain docs** → `CONTEXT.md` and `docs/agents/domain.md`.
5. **Engineering conventions** → every file under `docs/conventions/`, read before editing. The list matches `docs/conventions/index.md`.
6. **Git naming, pull requests, skills, decisions, efficiency, and the docs router** → the matching file under `docs/agents/`.

## How they stay current

- A convention change edits that convention and the `AGENTS.md` list in the same session.
- `AGENTS.md` and `docs/conventions/index.md` list the same guides.
- Do not create an empty ADR or convention so the tree matches. Add it when a decision or a rule exists.
- Do not add a Graphify page until a map exists for this repository.
- Commits name the human only. A coding agent is never a co-author and is never mentioned in a message or trailer.
