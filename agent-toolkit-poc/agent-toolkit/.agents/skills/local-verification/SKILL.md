---
name: local-verification
description: Verify Go, Python or Bash changes using repository-native checks.
---
Prefer existing Makefile, CI and project configuration. Go: format changed files, targeted go test; vet or race checks where relevant. Python: use configured environment, targeted pytest and existing Ruff/type checks. Bash: bash -n, ShellCheck, shfmt check and behavioral tests where available. Do not install dependencies or rewrite test expectations merely to pass. Report unavailable checks.
