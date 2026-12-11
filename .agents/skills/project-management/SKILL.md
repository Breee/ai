---
name: project-management
description: "Use before creating, updating, starting, or closing any work item (issue, ticket, task) in a git repo on GitHub or GitLab. Defines issue types, required fields, and the GOOD/DONE/PROOF/REVIEW workflow using gh or glab."
---

# Project management

Issues are the source of truth. Applies to every repo; the forge decides the tooling.

## 1. Detect the forge

```
git remote get-url origin
```

| Remote host | Tool | Board |
|---|---|---|
| `github.com` | `gh` | GitHub Project (v2) |
| `gitlab.com` or self-hosted GitLab | `glab` (or the `gitlab` MCP if `glab` is not authed) | GitLab issue board, labels, milestones/iterations |

Repo-specific values (project number, phases, templates, field IDs) come from the repo's own `AGENTS.md` or its `.opencode/skills/project-management`. If both exist, the repo's wins. If a value is missing, read it from the forge (`gh project list --owner <owner>`, `glab issue board list`), do not guess.

## 2. Issue types

One `type:` label per issue.

| Label | Use | Body must add |
|---|---|---|
| `type:feature` | new capability | what and why, link to spec/ADR |
| `type:enhancement` | change to existing behaviour | current vs wanted |
| `type:bug` | behaves wrong | repro, actual vs expected, versions |
| `type:security` | attack path or data exposure | attack path, severity, handling (mitigate / accept via ADR / defer with phase) |
| `type:caveat` | known, documented limitation | symptom, versions, severity |
| `type:upstream` | bug or limit in a dependency | upstream link, draft report, related caveat |

Every issue body has **GOOD** (target quality bar), **DONE** (checkable exit criteria) and a **PROOF** plan (how each DONE item will be shown). Without all three it is not ready: keep it in Backlog. Titles are imperative and specific; no ticket prefixes except `upstream:`.

## 3. Board fields

| Field | Values |
|---|---|
| Status | Backlog -> Todo -> In Progress -> Review -> Done (one In Progress per agent) |
| Phase | as defined by the repo |
| Sprint | 2-week iteration; unset = backlog |
| Severity | high / med / low, required for bug, security, caveat |

Blocked = label `status:blocked` plus a comment linking the blocker. On GitLab without project fields, use scoped labels (`status::in-progress`, `severity::high`) and iterations.

## 4. Workflow

1. **Create**
   - GitHub: `gh issue create -R <repo> --template <type>` (or `--title/--body/--label`), then `gh project item-add <N> --owner <owner> --url <issue-url>` and set Phase/Severity.
   - GitLab: `glab issue create -R <group/project> --label "type::bug" ...`.
2. **Start**: set Sprint and Status In Progress. Never work on something without an issue.
3. **Commit** small steps as `<what> (#N)`. Push after every closed issue.
4. **Review**: set Status Review. Run the `review` subagent with the issue number and commits; fix every finding or record why not.
5. **Close** with one comment, then close the issue:
   ```
   PROOF
   commits: abc123, def456
   $ <command>
   <decisive output per DONE item>

   REVIEW
   subagent: <findings> -> <resolution>
   ```
   - GitHub: `gh issue comment N -b ...`, `gh issue close N`
   - GitLab: `glab issue note N -m ...`, `glab issue close N`
6. **Plan changes** (blocked, postponed, moved, not planned): update field/label and comment the reason immediately. Decisions go to an ADR (`docs/adr/`).

## 5. Useful commands

```
gh project item-list <N> --owner <owner> --format json -L 300
gh project field-list <N> --owner <owner> --format json
gh issue list -R <repo> -l type:security
gh project item-edit --id <item> --project-id <PVT_...> --field-id <...> --single-select-option-id <...>
glab issue list -R <group/project> -l type::bug
glab issue view N
```

## 6. Rules

- Use `gh` / `glab` first. Use the `gitlab` MCP only when `glab` is unavailable; never mix tools for the same step.
- Never close an issue without PROOF and REVIEW comments.
- Never modify issues in a repo the user did not name or that is not the current repo. Ask when the target is unclear.
- Do not paste secrets or raw production logs into issues.
