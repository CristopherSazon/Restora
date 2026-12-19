# Domain docs

## Before exploring, read these

- **`CONTEXT.md`** at the repository root: the glossary.
- **`docs/adr/`**: read the ADRs that touch the area you are about to work in.
- **`docs/conventions/`**: read `index.md` and the guides it lists. Engineering standards live there, not in `CONTEXT.md`.

## File structure

```text
restora/
├── CONTEXT.md
├── AGENTS.md
├── CLAUDE.md
├── docs/adr/
├── docs/conventions/
└── docs/agents/
```

## Use the glossary's vocabulary

When your output names a domain concept, use the term as defined in `CONTEXT.md`. Do not drift to the synonyms it tells you to avoid. If the concept you need is not in the glossary, either you are inventing language the product does not use, or there is a real gap. Do not add a term on your own.

## Flag ADR conflicts

If your output contradicts an ADR, say so explicitly rather than overriding it silently:

> Contradicts ADR-0001 (Postgres stores the data, Redis reads the session), but worth reopening because…

## Engineering conventions vs domain

| Topic | Where |
| --- | --- |
| What a guest, an order, or a table is | `CONTEXT.md` |
| Where the code for it lives | `docs/conventions/` |
| Why the data stores are split this way | `docs/adr/` |
