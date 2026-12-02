# Evidence record (local, ignored by Git)

Create `evidence/<task-id>/result.md` for each task. For grouped tools/skills add one row per candidate and link its evidence. Keep only sanitized synthetic data. Never store secrets, real prompts/customer source/logs, or unrestricted raw traces. A screenshot or assertion alone is insufficient when a reproducible test is possible.

```md
# ID — feature
Status: OPEN | IN_PROGRESS | BLOCKED | PASS | REJECTED | DEFERRED
Date / tester:
Versions / environment / fixture hash:
Official sources and license (if applicable):
Good/Done checks: [check → PASS/FAIL/BLOCKED → evidence path]
Commands, exit codes, expected vs actual:
Security and negative checks:
Baseline / variant / repeats / task scores:
Usage, cache reads/writes, latency, actual or estimated cost, unknowns:
Decision and rationale / remaining blockers / next action:
```

Keep raw sensitive data outside this repository in approved storage, if needed at all. Report only redacted summaries. `TASK-STATUS.tsv` tracks state; evidence files are local by default. Publish a separately reviewed sanitized TEST-REPORT.md with reproducible commands and aggregate results, not raw data. Never mark PASS when tests were not run.
