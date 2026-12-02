# Agent Toolkit v0.7

CLI-first, token-efficient DevOps/SRE and development agents for OpenCode V2 and VS Code Copilot on Linux. AgentSync owns generated links; uniget installs binaries. Native Copilot is the baseline; LiteLLM is optional.

## Agent handoff

For implementation/testing: read [TASKS.md](TASKS.md), select the next applicable task in `TASK-STATUS.tsv`, execute its Done checks and record proof using [evidence/README.md](evidence/README.md). Work one task at a time; update status and maintain `TEST-REPORT.md`. Do not load the backlog into normal runtime context.

## Start

Requirements: Git, Make, Python 3.11+, uniget, authenticated harness. In a disposable project:

```sh
make install
make validate
make preview   # review every planned change; stop on conflicts
make sync
make doctor
```

Select `build` (implementation), `diagnose` (read-only investigation), or `expert` (complex work). Choose cheap models for routine work and stronger ones for escalation. Check native role/skill discovery. Existing global instructions and plugins are unaffected.

## Agent/maintainer navigation

Read only the files relevant to the task. Do not load this entire repository into context.

| Task | Source of truth / next action |
|---|---|
| Shared runtime rules | `.agents/AGENTS.md` |
| Sync targets | `.agents/agentsync.toml` |
| Change roles | `profiles/roles.json`; run `make render` |
| Domain procedure | `.agents/skills/<name>/SKILL.md`; load matching skill only |
| Install tool | `tools/catalog.tsv`; verify uniget package, run `bash scripts/install-tool.sh PACKAGE` |
| Gateway, routing, caching | [gateway/README.md](gateway/README.md) |
| Benchmark and usage | [benchmarks/README.md](benchmarks/README.md) |
| Optional MCPs | [mcp/README.md](mcp/README.md) |
| Curate upstream skills | [research/skill-review.md](research/skill-review.md) |
| References | [research/sources.md](research/sources.md) |

## Defaults and guardrails

- GCX for observability, GLab/GH for forge access, kubectl/argocd/helm for Kubernetes/GitOps. Prefer repository verification tools.
- Seven candidate skills; no default MCP, external skill imports or plugin hooks. RTK is opt-in. Avoid redundant documentation and tool schemas.
- Preserve exact error evidence. Keep credentials outside synced files. Use scoped read-only identities and OS isolation; agent permissions and benchmark runner are not sandboxes. No production writes, secret retrieval or pod exec.
- After changes: `make validate`. Record versions with `make inventory`. To undo sync, review `make revert-preview`, then `make revert`. Back up existing configuration first.

## Status

Static checks only; native AgentSync, both harnesses, LiteLLM/Copilot billing and measured token savings still require integration tests. Tool catalog entries other than AgentSync are candidates; verify availability before installing. Four offline benchmarks; upstream skills are not yet approved. Keep experimental changes isolated and compare cost per verified success.
