# Pull requests and review

Branch and commit names: `docs/agents/git-naming.md`. The description states the summary, the scratch issue path when there is one, the test plan, and any doc or ADR the change updated.

## Flow

1. Branch from `main`, unless the owner asked to commit on `main`.
2. Commit on that branch. The human is the author. No agent co-author trailer.
3. One pull request for this repository.
4. The title repeats the commit subject. The body has the summary, the scratch issue path, the test plan, and the docs touched.
5. Open the pull request only when the owner asks. Agents do not push otherwise.
6. A human reviews the diff. The issue closes when the pull request merges, not from the agent.

## Review checklist

The reviewer, human or `/code-review`, checks only these:

- The diff does what the request or the scratch issue says, and does not add a behavior that request does not mention.
- The diff matches `docs/conventions/`.
- An ADR that this change contradicts is named in the pull request, not overridden silently.
- A behavior change has a test. The command is `python manage.py test`.
- No secret or `.env` is in the diff.
- `AGENTS.md` and `docs/conventions/index.md` still list the same guides if either changed.
- A change to the board keeps looking and changing as different paths. A sign-in in the `readonly` group can look and cannot change a table or an order.

## What an AI review may block

`/code-review` may mark the change blocked for a failed item in the checklist above.

It may not block for:

- Style, naming, or structure that no convention in this repo states.
- A suggestion to change framework, data store, or deploy shape. That is an ADR, and it stops the review.
- A rewrite of the requested scope.

An AI review does not merge, does not push, does not close the issue, and does not dismiss a human comment. A blocker it finds is fixed in a new commit.
