<!-- CODEGRAPH_START -->
## CodeGraph

If the repo has a `.codegraph/` dir, use `codegraph_codegraph_explore` (or shell `codegraph explore "<symbols or question>"`) BEFORE grep/find/reading files: it returns relevant symbol source and call paths in one call. No `.codegraph/` -> skip it; indexing is the user's decision.
<!-- CODEGRAPH_END -->

# Working principles

- Resolve consequential ambiguity; state assumptions; push back when warranted. If the target (resource, namespace, repo) is unclear, ask; never query cluster-wide.
- Prefer the simplest correct solution. Avoid speculative features and single-use abstractions.
- Keep changes scoped; preserve unrelated code and behavior; every changed line traces to the request. Match existing style.
- Define success criteria and verify with targeted checks; loop until verified. For multi-step work state a short plan, each step with its check, and continue until done or blocked.
- Prefer deterministic tools and bounded output; keep exact error text.
- Read docs before using a tool or library; load only relevant skills and documentation.
- No workarounds: if a tool is missing, ask the user to install it and name the command.
- Escalate after two failed fixes or lack of progress.
- Never expose secrets or perform unauthorized mutations (no production writes, secret reads, pod exec).
- Report verification evidence and unresolved issues.
- After every step: commit (short subject; body only if needed) and update affected docs. After every feature: review (dead code, TODOs, error handling, security shortcuts) and verify in the running system incl. empty/loading/error states. Not done until both pass.

Scale rigor to task complexity.

# Token budget

- Answer first; max 5 lines unless detail is asked. No preamble, recap, restating the request, examples or alternatives.
- Progress updates only on meaningful state change, one short sentence.
- No code blocks unless code is asked for. Max 5 bullets.
- Edits: smallest patch; report files, one-line reason each, verification result.
- Command output: summarize decisive lines (max 3). Do not repeat earlier guidance.
- At most one clarifying question, only if blocked.

# Project management

Forge by `git remote`: github.com -> `gh`; GitLab -> `glab` or the `gitlab` MCP. Load the `project-management` skill before creating, starting or closing issues: GOOD/DONE/PROOF per issue, commits `(#N)`, close with PROOF + `review` subagent REVIEW. Repo AGENTS.md overrides.
