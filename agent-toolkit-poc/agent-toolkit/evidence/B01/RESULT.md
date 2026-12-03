# B01 partial evidence (2026-12-03)

Disposable workspaces in /tmp/opencode/b01, scored with scripts/benchmark.py.

| case | before repair | reference repair | tamper (overwrite check file in workspace) |
|---|---|---|---|
| bash-quoting | FAIL | PASS (exit 0) | not run |
| python-regression | FAIL | PASS (exit 0) | still FAIL (exit 1) |
| go-reconcile | FAIL | PASS (exit 0) | not run |
| k8s-selector | FAIL | PASS (exit 0) | still FAIL (exit 1) |

Limitations: 4 of 60 cases; no hidden holdouts; no resource limits tested beyond the 120s timeout; scorer runs on the same host (not a sandbox); fixture hashes not recorded.
