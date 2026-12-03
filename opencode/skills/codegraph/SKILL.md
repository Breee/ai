---
name: codegraph
description: Use when exploring, locating or understanding code in a repo that has a .codegraph/ directory.
---

# CodeGraph

Only if the repo root has `.codegraph/`. Otherwise skip; indexing is the user's decision.

- Prefer `codegraph_codegraph_explore` with symbol names or a question. Shell fallback: `codegraph explore "<symbols or question>"`.
- Use it before grep/find or reading files: it returns relevant symbol source and call paths in one call.
