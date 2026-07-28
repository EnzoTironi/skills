# Issue tracker: GitHub

Issues and PRDs for this repo live as GitHub issues. Prefer the connected GitHub app for structured issue, pull request, comment, label, and metadata operations. Use the `gh` CLI only where connector coverage is insufficient, especially native sub-issues, dependency edges, current-branch discovery, or low-level API calls.

## Conventions

- **Create an issue**: use the GitHub app's issue creation action. Fall back to `gh issue create --title "..." --body "..."`.
- **Read an issue**: fetch the issue and its comments through the GitHub app. Fall back to `gh issue view <number> --comments`.
- **List issues**: use the GitHub app's issue search/list actions with explicit repository, state, and label scope. Fall back to `gh issue list`.
- **Comment on an issue**: use the GitHub app's issue comment action. Fall back to `gh issue comment <number> --body "..."`.
- **Apply / remove labels**: use the GitHub app's label actions. Fall back to `gh issue edit`.
- **Close**: use the GitHub app's issue update action and leave the explanation before closing. Fall back to `gh issue close <number> --comment "..."`.

Resolve the repository from `git remote -v` before any operation. Pass its exact `owner/name` to the GitHub app; `gh` infers it when run inside the clone.

## Pull requests as a triage surface

**PRs as a request surface: no.** _(Set to `yes` if this repo treats external PRs as feature requests; `$triage` reads this flag.)_

When set to `yes`, PRs run through the same labels and states as issues, using the `gh pr` equivalents:

- **Read a PR**: fetch PR metadata, comments, and patch through the GitHub app. Fall back to `gh pr view <number> --comments` and `gh pr diff <number>`.
- **List external PRs for triage**: use the GitHub app to list/search open PRs, then keep only authors who are not owners, members, or collaborators. Fall back to the equivalent `gh pr list` query.
- **Comment / label / close**: use the GitHub app's PR and issue actions. Fall back to `gh pr comment`, `gh pr edit`, and `gh pr close`.

GitHub shares one number space across issues and PRs, so a bare `#42` may be either. Resolve its type through the GitHub app, or with `gh pr view 42` followed by `gh issue view 42`.

## When a skill says "publish to the issue tracker"

Create a GitHub issue through the connected app, falling back to `gh`.

## When a skill says "fetch the relevant ticket"

Fetch the issue and its comments through the connected app, falling back to `gh issue view <number> --comments`.

## Wayfinding operations

Used by `$wayfinder`. The **map** is a single issue with **child** issues as tickets.

- **Map**: a single issue labelled `wayfinder:map`, holding the Notes / Decisions-so-far / Fog body. `gh issue create --label wayfinder:map`.
- **Child ticket**: an issue linked to the map as a GitHub sub-issue (`gh api` on the sub-issues endpoint). Where sub-issues aren't enabled, add the child to a task list in the map body and put `Part of #<map>` at the top of the child body. Labels: `wayfinder:<type>` (`research`/`prototype`/`grilling`/`task`). Once claimed, the ticket is assigned to the driving dev.
- **Blocking**: GitHub's **native issue dependencies** — the canonical, UI-visible representation. Add an edge with `gh api --method POST repos/<owner>/<repo>/issues/<child>/dependencies/blocked_by -F issue_id=<blocker-db-id>`, where `<blocker-db-id>` is the blocker's numeric **database id** (`gh api repos/<owner>/<repo>/issues/<n> --jq .id`, _not_ the `#number` or `node_id`). GitHub reports `issue_dependencies_summary.blocked_by` (open blockers only — the live gate). Where dependencies aren't available, fall back to a `Blocked by: #<n>, #<n>` line at the top of the child body. A ticket is unblocked when every blocker is closed.
- **Frontier query**: list the map's open children (`gh issue list --state open`, scoped to the map's sub-issues / task list), drop any with an open blocker (`issue_dependencies_summary.blocked_by > 0`, or an open issue in the `Blocked by` line) or an assignee; first in map order wins.
- **Claim**: `gh issue edit <n> --add-assignee @me` — the session's first write.
- **Resolve**: `gh issue comment <n> --body "<answer>"`, then `gh issue close <n>`, then append a context pointer (gist + link) to the map's Decisions-so-far.
