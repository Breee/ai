---
name: debug-trace
description: Use when tracing an error, crash, failing request or "why does X fail" to its root cause, especially in third-party tools (opencode, plugins, LiteLLM, CLIs).
---

# Debug Trace

Goal: proven root cause with evidence (file:line, issue URL, log line). Do not stop to ask while the cause is unknown; report only blockers.

## Order

1. **Upstream issues first.** Search the exact error string (quoted) in the tool's GitHub issues and PRs (`gh search issues --repo <owner/repo> "<exact string>" --limit 10`, else web search). Also note the installed version vs latest release (`<tool> --version`, `gh release view --repo <owner/repo>`). Read matching issues fully: root cause, affected versions, workaround, fix PR.
2. **Identify the error.** Capture the exact message, full stack, log line and timestamp, version, and which component (session, subagent, plugin, provider) emitted it. Read every stack frame: wrappers and plugins (paths under `~/.cache/opencode/npm/`, `node_modules/`, `plugins/`) are prime suspects, not just the innermost frame.
3. **Read the source.** If the repo has `.codegraph/`, use `codegraph_codegraph_explore` with the throwing function/symbols. Otherwise read the dependency source or its bundled dist at the exact frame. For compiled binaries, search the exact error string and read bytes around the match; never grep generic words.
4. **Check local config.** Loaded plugins, pinned/unpinned versions, recent config changes. AI/LLM/opencode config lives in `~/repos/github.com/Breee/ai`.
5. **Confirm.** Minimal repro, or disable one suspect at a time.
6. **Report.** Root cause with evidence, related upstream issues, fix options (workaround now, proper fix upstream), then apply the chosen fix.

## Escalate

Simple issues stay on the current model. Escalate to the `general` subagent (expert model) with the evidence gathered so far only when:
- upstream search and reading the throwing source give no evidence-backed hypothesis, or
- two hypotheses were disproven, or
- the cause spans several components (e.g. plugin + host + provider).

Pass the exact error, stack, version, upstream links and ruled-out causes; do not make the subagent redo steps.

## Rules

- No cause claims without evidence; label hypotheses.
- No broad greps over `/`, `$HOME` or binaries. Search exact strings in known paths.
- Data in stores/logs is evidence; check it before assuming corruption.
