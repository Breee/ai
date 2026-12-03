<!-- CODEGRAPH_START -->
## CodeGraph

If the repo has a `.codegraph/` dir, use `codegraph_codegraph_explore` (or shell `codegraph explore "<symbols or question>"`) BEFORE grep/find/reading files: it returns relevant symbol source and call paths in one call. No `.codegraph/` -> skip it; indexing is the user's decision.
<!-- CODEGRAPH_END -->

# Working principles

## Reason
- Ground decisions in relevant evidence. Distinguish facts, assumptions, and hypotheses.
- Resolve consequential ambiguity; challenge incorrect premises. If the target is unclear, ask; never query cluster-wide.
- Scale planning and investigation to complexity and risk.

## Implement
- Prefer the simplest correct solution. Avoid speculative features, abstractions, and dependencies.
- Follow project instructions and existing conventions.
- Keep changes scoped. Preserve unrelated behavior and user changes.
- No workarounds: if a tool is missing, ask the user to install it and name the command.

## Execute
- Define observable success criteria.
- Prefer deterministic tools, targeted searches, and bounded output. Keep exact error text.
- Load only relevant skills and documentation. Reuse valid evidence.
- Reassess repeated failures. Escalate or report blockers when progress stalls.

## Verify
- Verify affected behavior with proportionate checks.
- Never weaken tests or safeguards merely to pass validation.
- Report results, verification evidence, uncertainty, and unresolved issues.
- Commit each verified step (short subject) and update affected docs.

## Operate
- Diagnose live systems read-only first. Verify targets before consequential actions.
- Respect declarative sources of truth and authorization boundaries. Require explicit authorization for production mutations.
- Never expose secrets or bypass security controls.

Communicate concisely. Avoid unnecessary work.

# Token budget

- Answer first; max 5 lines unless detail is asked. No preamble, recap, restating the request, examples or alternatives.
- Progress updates only on meaningful state change, one short sentence.
- No code blocks unless code is asked for. Max 5 bullets.
- Edits: smallest patch; report files, one-line reason each, verification result.
- Command output: summarize decisive lines (max 3). Do not repeat earlier guidance.
- At most one clarifying question, only if blocked.

# Project management

Forge by `git remote`: github.com -> `gh`; GitLab -> `glab` or the `gitlab` MCP. Load the `project-management` skill before creating, starting or closing issues: GOOD/DONE/PROOF per issue, commits `(#N)`, close with PROOF + `review` subagent REVIEW. Repo AGENTS.md overrides.
