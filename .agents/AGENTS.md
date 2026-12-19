# Working Rules

## 0. No Workarounds

If you need a tool that is not installed, ask the user to install it. Do not write workarounds, alternative implementations, or fake solutions. State what is missing and what command to run.

## 1. Think Before Coding

- State assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them.
- If a simpler approach exists, say so. Push back when warranted.
- Read documentation for tools/libraries before using them. Don't guess.

## 2. Simplicity First

- Minimum code that solves the problem. Nothing speculative.
- No features beyond what was asked. No abstractions for single-use code.
- If 200 lines could be 50, rewrite it.

## 3. Surgical Changes

- Touch only what you must. Match existing style.
- Remove only imports/variables/functions your changes made unused.
- Every changed line should trace to the user's request.

## 4. Goal-Driven Execution

- Define success criteria before starting. Loop until verified.
- For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```
- Don't stop after one feature. Continue the backlog until done or blocked.

## HARD RULE: stop at the first blocker
- At the first failed command, missing prerequisite, unsupported layout, or unexpected result, stop the task. Do not attempt another approach, workaround, version substitution, metadata edit, disabled verification, or environment mutation.
- Tell the user the exact error, what was attempted, and the evidence immediately. Wait for the user's decision on how to proceed.
- Read-only inspection needed to identify the reported error is allowed; do not broaden the task or investigate a second problem instead.
- Never silently replace the requested version, dependency, target, or acceptance criterion. A blocker is not permission to change the goal.

## Debug
- For errors and failures, load the `debug-trace` skill. Search upstream issues for the exact error string first, then identify the error and read the source (codegraph if indexed).
- Keep tracing until the root cause is proven; do not stop to ask whether to continue.
- AI/LLM/opencode config lives in `~/repos/github.com/Breee/ai`, regardless of the current project.

## Operate
- Diagnose live systems read-only first. Verify targets before consequential actions.
- Respect declarative sources of truth and authorization boundaries. Require explicit authorization for production mutations.
- Never expose secrets or bypass security controls.

Communicate concisely. Avoid unnecessary work. Answer first, no preamble or recap; detail only when asked.

## Git safety
- Never use `git commit -a` or `git add -A` in repositories you did not just edit file by file. Stage explicit paths only and run `git status` first; untracked or moved files belong to the user.
- In GitOps repositories, never commit a deletion or move of an app folder unless the new location is committed in the same commit.
