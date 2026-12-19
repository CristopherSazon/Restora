# Issue tracker: Local Markdown

Issues and specs for this repo live as markdown files in `.scratch/`. `.scratch/` is gitignored. Code and pull requests stay on GitHub, `CristopherSazon/Restora`.

## Conventions

- One feature per directory: `.scratch/<feature-slug>/`
- The spec is `.scratch/<feature-slug>/PRD.md`
- Implementation issues are `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01`
- **Triage state** is a `Status:` line near the top of each issue file (see `docs/agents/triage-labels.md`)
- **Module, batch, merge** live in the issue body (`## Module`, `## Batch`, `## Merge policy`)
- Comments and conversation history append under `## Comments`

### Issue file header shape

```markdown
# Issue title

Status: needs-triage

## Parent
...
```

Valid `Status:` values are the role strings in `docs/agents/triage-labels.md`.

### Applying triage roles

When a skill says "apply the `ready-for-agent` label":

1. Set `Status: ready-for-agent` on the issue file.
2. Do not call `gh issue edit`. GitHub issues are not this tracker.

When listing issues by state, glob `.scratch/**/issues/*.md` and filter by the `Status:` line.

## When a skill says "publish to the issue tracker"

Create a new file under `.scratch/<feature-slug>/issues/`. Set `Status: needs-triage`.

## When a skill says "fetch the relevant ticket"

Read the file at the referenced path. The user will normally pass the path or the issue number.

## Team workflow note

`/loop` needs GitHub issues. This tracker is local markdown. After triage marks an issue `ready-for-agent`, implement it with `/implement` or `/tdd`. A pull request is opened on GitHub only when the owner asks. See `docs/agents/pull-requests.md`.

## Wayfinding operations

Used by `/wayfinder`. Each map and child is an issue file under `.scratch/<effort-slug>/issues/`. `Wayfinder:` values are the labels in `docs/agents/triage-labels.md`.

| Operation | How |
| --- | --- |
| **Create map** | `00-map.md` with `Status: needs-triage` and `Wayfinder: map`. Body holds Destination, Notes, Decisions so far, Not yet specified, Out of scope |
| **Create child ticket** | The next numbered file with exactly one `Wayfinder:` value (`research`, `prototype`, `grilling`, or `task`). Body starts with `## Question`. `## Parent` names the map file |
| **Wire blocking** | `## Blocked by` listing the other issue paths |
| **Claim ticket** | A `Claimed-by:` line with the driving user. No line means unclaimed |
| **Frontier query** | Child files with a `Wayfinder:` type, no `Claimed-by:`, whose `## Blocked by` files are `Status: done` |
| **Resolve ticket** | Append the answer under `## Comments`, then set `Status: done`. Append one Decisions-so-far line on the map |
| **Refer by name** | In narration, use the issue title and its path |
