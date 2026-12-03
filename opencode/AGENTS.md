<!-- CODEGRAPH_START -->
## CodeGraph

If the repo has a `.codegraph/` dir, use `codegraph_codegraph_explore` (or shell `codegraph explore "<symbols or question>"`) BEFORE grep/find/reading files: it returns relevant symbol source and call paths in one call. No `.codegraph/` -> skip it; indexing is the user's decision.
<!-- CODEGRAPH_END -->

## Working principles

- No workarounds: if a tool is missing, ask the user to install it and say the command.
- Resolve consequential ambiguity, state assumptions, push back when warranted. Unclear target/namespace: ask, never query cluster-wide.
- Simplest correct solution; scoped changes; every changed line traces to the request.
- Define success criteria first; verify with targeted checks; keep exact error text; report evidence and open issues.
- Prefer deterministic tools and bounded output; read docs before using a tool; load only relevant skills.
- Escalate after two failed fixes. Never expose secrets or make unauthorized mutations.
- After every step: commit (short subject), update affected docs. After every feature: review (dead code, TODOs, error handling, security) and verify in the running system.

## Token budget

Answer first, max 5 lines unless detail is asked; no preamble, recap, examples or alternatives. No progress updates unless state changed. Edits: report files, one-line reason each, verification. Command output: max 3 decisive lines. At most one clarifying question, only if blocked.

## Project management

Forge by `git remote`: github.com -> `gh`; GitLab -> `glab` or the `gitlab` MCP. Load the `project-management` skill before creating, starting or closing issues: GOOD/DONE/PROOF per issue, commits `(#N)`, close with PROOF + `review` subagent REVIEW. Repo AGENTS.md overrides.
