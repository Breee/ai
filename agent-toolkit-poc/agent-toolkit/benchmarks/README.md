# Benchmark quick reference

Goal: lower cost per verified successful task, not just fewer tokens.

```sh
python3 scripts/benchmark.py prepare k8s-selector /tmp/selector-case
# Open only that workspace in the agent; provide task.md.
python3 scripts/benchmark.py score k8s-selector /tmp/selector-case
python3 scripts/usage.py YOUR_RUNS.jsonl
```

Four runnable cases: `bash-quoting`, `python-regression`, `go-reconcile`, `k8s-selector`. Other cases are specifications. Tests are pristine and outside the candidate workspace. Scoring executes submitted code: use disposable isolation without credentials or network. Go/Kubernetes cases are offline, not live controller/cluster tests.

Apply toolkit separately for treatment runs; do not expose pristine checks. Compare matched tasks/model/harness, change one variable, repeat fresh sessions, record every attempt including failures. Use `usage-example.jsonl` for schema (synthetic data); unique run IDs, exact versions, billing units and suite identifiers. Unknown cost/tokens are null, not zero. Gateway probes are request-level, not task scores.

RTK experiment: `TOOLKIT_RTK=1 bash scripts/rtk-run.sh git status` versus the same command without the variable. No hooks; do not automatically retry mutating commands. Measure fidelity and provider usage. See `routing/README.md` for proposed routing labels.
