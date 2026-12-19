# Git naming

Repo-local branch and commit naming for `/git-name`, and for `/commit` and `/branch`.

## Recipes

| Artifact | Pattern | Example |
| --- | --- | --- |
| Commit subject | `<type>(<scope>): [<KEY> ]<imperative summary>` | `feat(orders): place an order for a table` |
| Commit (no key) | `<type>(<scope>): <imperative summary>` | `feat(orders): place an order for a table` |
| Branch (solo / implement) | `<type>/<KEY>-<kebab-slug>` or `<type>/<kebab-slug>` | `feat/place-order` |

- **Scope is required** on commit subjects.
- Include **KEY** only when the ticket supplies one. A scratch issue is named by its path. Never invent a key.
- Types: `feat` `fix` `refactor` `perf` `docs` `test` `chore` `build` `ci` `style` `revert`
- Imperative mood. No trailing period.

## Authorship

Commits and pull requests name the human driving the session. A coding agent is never a co-author and is never mentioned in a message, trailer, or pull request body.

## KEY resolution

1. Explicit argument
2. Linked scratch issue
3. Key already in the current branch name
4. Omit

## Modes

| Mode | Behavior |
| --- | --- |
| `name` (default) | Propose the branch or the commit message only |
| `apply` | Confirm-gated branch or commit of staged files only. Offer push after the commit |

## Overrides

- Default branch: `main`.
- A commit on `main` happens when the owner asks for it. Otherwise branch from `main`.
- Do not push unless the owner asks. Never push `main` from an agent session. Never force-push.
- `/loop` is not used. Do not open a keyless batch branch.
- Pull-request flow: `docs/agents/pull-requests.md`.
