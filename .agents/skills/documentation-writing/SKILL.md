---
name: documentation-writing
description: Use when creating, editing or deleting docs, READMEs, plans, ADRs or runbooks, so they stay readable for humans and AI agents and match the code.
---

# Documentation writing

## Shape
- One purpose per doc. If it covers setup and design, split it.
- State the outcome in the first line: what the reader can do after reading.
- Prefer short bullets over prose. One idea per bullet.
- Headings describe the task ("Rotate the API token"), not the topic ("Tokens").

## Commands
- Make commands copy-pasteable: full paths or repo-relative, no `$` prompts, no placeholders unless marked `<like-this>`.
- Show expected output for each command, trimmed to the decisive lines.
- Name the working directory if it matters.

## Facts and links
- Link to the source of truth instead of copying it: code, Helm values, CI config, generated reference.
- Do not hardcode version numbers, image tags, hostnames or file paths unless you checked them in this change (see checklist).
- Never paste large config or code blocks that will drift; link to the file and the symbol.

## Plans and status
- Plans carry a status line with a date: `Status: proposed (2026-03-14)`. Values: proposed, accepted, in progress, done, superseded.
- When a plan is done or dropped, update the status instead of leaving it implied.

## Decisions (ADRs)
- One decision per file in `docs/adr/NNNN-short-title.md` (or the repo's existing ADR folder).
- Front matter:
  ```yaml
  ---
  status: accepted   # proposed | accepted | superseded by NNNN
  date: 2026-03-14
  deciders: <names>
  ---
  ```
- Sections: Context, Decision, Consequences. Keep each under 5 bullets.
- Never rewrite an accepted ADR's decision; supersede it with a new one.

## Verify before committing (checklist)
- [ ] Every symbol named exists: `grep -rn "SymbolName" <repo>`.
- [ ] Every flag or env var exists in code: grep it, and check it against `--help` output.
- [ ] Every command runs as written in a clean shell, and the output matches the doc.
- [ ] Every path resolves: `test -e path` or `ls path`.
- [ ] Every version, image tag or date is either checked now or removed.
- [ ] Every link resolves (relative links open the target file).
- [ ] Status lines and dates are current.

## Deleting outdated docs
- Delete the file. Do not leave it commented out or renamed to `old-*`.
- Git history is the archive: mention the commit or path in the PR/commit message if the reader needs it (`git log --follow -- <path>`).
- If other docs link to it, fix or remove those links in the same change.
- Replace a removed how-to with a pointer to its successor only when one exists.

## Writing for agents too
- Use stable, exact names (flags, resource names, file paths) so grep finds them.
- Put the most important constraint first in each section.
- Avoid "see above", "as mentioned", and pronouns with unclear referents.
