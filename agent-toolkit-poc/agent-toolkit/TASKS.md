# Implementation and acceptance backlog (v0.7)

**Goal:** lower cost per verified successful DevOps/SRE and coding task in OpenCode and VS Code with Copilot, without reducing correctness or safety. CLI-first; AgentSync is the only sync owner; uniget is the preferred binary installer. LiteLLM is optional. Do not load this file as runtime agent instructions.

## Execution contract

Read README, then this index. Work on one ID at a time; read only its relevant files. P0 = release gate, P1 = evaluated extension, P2 = deferred experiment. A P1/P2 item is not an instruction to install it: evaluate and accept, reject or defer with evidence. P0 safety and correctness gates cannot be waived by cost savings. Start with disposable workspaces and synthetic data; ask before billable runs, external credential use or changing existing configs. Never modify production, retrieve secrets, execute in production pods or transmit sensitive evidence. Stop on unknown permissions or unexpected targets. Never bypass provider terms or license requirements.

**Good** = desired behavior; **Done** = measurable acceptance check; **Proof** = reproducible artifact, not an assertion. Use `evidence/<ID>/` (gitignored; sanitized only), and update `TASK-STATUS.tsv`. Every item starts OPEN, even if an implementation exists: prior static tests do not establish live acceptance. Statuses: OPEN, IN_PROGRESS, BLOCKED, PASS, REJECTED, DEFERRED. PASS requires all Done checks and evidence; REJECTED requires a tested or documented incompatibility/tradeoff; DEFERRED requires rationale and revisit trigger. Blocked is not passed. Record dates, exact versions, commands, exit codes, test fixture hashes, relevant sanitized output, and limitations; never record credentials, prompts containing customer data or raw production logs. See `evidence/README.md` for the template. Do not fabricate results.

### Common evaluation gate (applies to every optimization)

Use matched fresh sessions, identical tasks, permissions, model and harness where applicable; vary one feature at a time. Include failures, retries, classifier costs, cache writes/reads and latency. Separate actual billing from estimates and unknowns. Start with 3 repeats per case/variant, then expand if noisy. Hold out cases from skill tuning. Proposed initial adoption threshold (not a research-established constant): at least 10% lower cost per verified success OR at least 10 percentage points higher success at no higher cost per success; no critical regression or policy violation; overall success no more than 5 percentage points below baseline. Report uncertainty and sample size; inconclusive results remain experimental. Where true billing is unknown, report tokens/latency/quality separately and do not claim cost savings. For security/verification tools, a demonstrated defect prevented can justify adoption without savings; document the tradeoff. Feature thresholds below supplement this gate.

## Phase 1 — foundation and safety

### F01 [P0] Inventory and reproducibility
- **Good:** known compatible versions, Linux-first, no surprise global changes.
- **Done:** inventory OS/architecture, Git, Make, Python, uniget, AgentSync, OpenCode, VS Code/Copilot, Docker/Compose and optional tools; verify exact package IDs from uniget; lock tested versions/digests and document install/update/rollback; unsupported tools get explicit reviewed alternatives. No unrequested installs.
- **Proof:** sanitized `make inventory`, version lock, package availability matrix, clean-install/rollback logs.

### F02 [P0] AgentSync lifecycle
- **Good:** one canonical source, safe idempotent project-local sync.
- **Done:** verify installed schema and all targets; preview, apply, apply again, status/doctor, revert preview and revert in disposable project; test existing regular files, foreign symlinks, broken links, traversal and conflicts; preserve unrelated configs and restore original state. Never overwrite conflicts automatically.
- **Proof:** before/after tree and hashes, native command output, conflict and rollback regression tests.

### F03 [P0] OpenCode native integration
- **Good:** three discoverable roles and seven discoverable skills, native Copilot baseline, no duplicate instructions.
- **Done:** verify installed V2 schema and actual config paths; start clean project, discover roles/skills, invoke build/diagnose/expert, exercise tool permissions and skill loading; verify one instruction copy and no automatic MCP/plugin activation; confirm models via native provider; record real session context overhead.
- **Proof:** versioned config diff, sanitized session/tool traces, discovery output, positive/negative permission tests.

### F04 [P0] VS Code native integration
- **Good:** equivalent behavior using Copilot custom agents, not assumed format parity.
- **Done:** verify installed VS Code/Copilot custom agent and skill schema, discover and invoke each role, load relevant skill, check terminal permissions and native model selection; verify no duplicate instructions, no unintended global config edits; document genuine harness differences.
- **Proof:** sanitized UI/session export or screenshots, generated file diff, test outcomes and instruction inventory.

### F05 [P0] Canonical roles and context budget
- **Good:** build implements/verifies, diagnose investigates read-only, expert handles escalation; no unnecessary orchestration.
- **Done:** regenerate both role formats deterministically from profiles/roles.json; pass context budget checks (600 B shared, 650 B per skill, 750 B per role unless measured justification); test relevant skill discovery, stop/escalation after repeated failures, no irrelevant instructions; measure actual system/tool/skill prompt tokens where supported. Optional explore/plan/review subagents only under E05.
- **Proof:** generator idempotence diff, context budget output, real context traces, role behavior tests.

### F06 [P0] Security boundary and privacy
- **Good:** enforce permissions outside prompts; least privilege; no credential disclosure or production mutation.
- **Done:** isolate workspace/benchmark execution with no production credentials/network; separate read-only kubeconfig/RBAC, Argo roles, Grafana service account/tenant, GitLab/GitHub scopes; verify shell/FS/network constraints and denial of secret reads, pod exec, writes, protected branch pushes and cross-tenant access; test prompt injection in logs/issues/docs; local gateway only, virtual keys, redaction/retention, no secrets in sync/git/logs/evidence. If isolation is unavailable, restrict tests to synthetic offline data.
- **Proof:** threat model, permission matrix, denied-operation tests in disposable targets, secret-marker scan, sandbox and network test logs.

### F07 [P0] Validation and release automation
- **Good:** reproducible checks and no configuration drift.
- **Done:** run make validate, shell syntax and regression tests; add tests for each fixed defect; implement CI in GitLab (or documented local equivalent) without secrets; validate generated files, docs links/commands, artifact contents, lock updates and rollback; optional Renovate proposals only, no unreviewed updates.
- **Proof:** CI/local exit codes, test counts, clean tree, ZIP checksum and unzip test; release notes.

## Phase 2 — benchmark and baseline

### B01 [P0] Trusted scoring and fixtures
- **Good:** independent correctness oracle, not self-reported success.
- **Done:** test all four existing fixtures fail before repair and pass reference repair; isolate scoring from candidate code, preserve pristine checks outside accessible workspace; add timeouts/resource limits and test tampering resistance. Expand to 60 cases (K8s 10, Go 10, GitLab 8, observability 8, GitOps/Argo 6, Helm 5, Python 5, Bash 4, GitHub/security 4), using synthetic or disposable kind/envtest services; include hidden holdouts. If a case needs an unavailable service mark blocked; no invented results.
- **Proof:** case manifest and hashes, reproducible setup/teardown, before/after scores, isolation/tamper tests, coverage table.

### B02 [P0] Usage and cost accounting
- **Good:** every attempt counted with consistent units and unknowns explicit.
- **Done:** extend usage schema to distinguish logical input, uncached/cache-read/cache-write, output/reasoning if reported, request/attempt/task IDs, model/harness/tool versions, retries, classifier usage, switches, tool calls, time, verification, policy violations, actual vs estimated cost and billing unit; reconcile gateway and native records where accessible; ensure nulls never become zero, duplicate IDs rejected, failed costs included, mixed billing units separated, no success means undefined cost/success.
- **Proof:** synthetic edge-case tests, sanitized real usage records and reconciliation, aggregation report with uncertainty.

### B03 [P0] Native Copilot baseline
- **Good:** credible comparison before optimization.
- **Done:** verify allowed models, tool calling, model IDs, pricing/credits and provider terms for both harnesses; run cheap and strong native models with no toolkit vs toolkit, paired cases/repeats; record task success, first-pass success, cost/usage, latency, context, calls and safety. Pin exact versions and retain baseline; no paid runs without approval.
- **Proof:** raw sanitized run ledger, model/pricing source/date, score and cost-per-success table, limitations.

### B04 [P0] Regression and optimization protocol
- **Good:** evaluate each change independently and protect cache locality.
- **Done:** compare baseline → compact roles → skills → CLI/tool optimization → explicit gateway → caching/affinity → auto routing → optional MCP/plugins; randomized or balanced order, fresh sessions, held-out tasks, separate harness/model results; record failed variants and adoption decisions using common gate. Never tune on holdouts.
- **Proof:** experiment manifest, paired results, confidence/variation summary, decision log.

## Phase 3 — gateway and model efficiency

### G01 [P0] Local LiteLLM deployment
- **Good:** optional loopback service, persistent usage, no unexpected provider fallback.
- **Done:** pin supported LiteLLM/Postgres images; validate render/Compose schema, start/health/restart/down, persistence and recovery; test malformed config, missing credentials, port exposure, unauthorized requests, client vs admin key, log redaction; keep native path usable. Resolve current licensing and provider terms first.
- **Proof:** image digests, compose config sanitized, health/model list, restart persistence and auth/network tests.

### G02 [P0] GitHub Copilot upstream
- **Good:** authorized upstream access with correct accounting and no shared secret leakage.
- **Done:** verify supported OAuth/credential configuration and applicable terms, actual model list, individual identity isolation, refresh/revocation, tool calling/streaming, failure behavior and subscription billing; no fallback to another paid provider without explicit consent. If unsupported or terms unclear, block gateway Copilot path and keep native baseline.
- **Proof:** official provider/terms links with dates, sanitized auth/revocation and streaming/tool-call traces, actual billing comparison or documented unknown.

### G03 [P0] Stable model aliases and client adapters
- **Good:** economy/balanced/expert map to verified models; optional auto only when supported.
- **Done:** validate model capabilities, context/output limits, tool call schema and error handling; manually merge adapters safely in both harnesses, test streaming, multi-turn tool calls, cancellation, model selection and native fallback; ensure role selection does not silently choose another provider/model; no invalid IDs or committed secrets.
- **Proof:** sanitized model mapping and capability table, client config diffs, end-to-end sessions in both harnesses.

### G04 [P0] Provider prompt caching
- **Good:** reuse stable prefixes without stale answers or altered reasoning context.
- **Done:** verify provider-specific semantics, minimum prefix, TTL, cache write costs and billing; run stable prefix vs changed prefix, warm/cold/expired cache, streaming and tool-call probes; confirm reported cached/uncached/write counts and actual discount if available; checkpoint injection only when supported and benchmarked. Keep response/semantic caching off and test fresh responses to changing evidence.
- **Proof:** sanitized gateway/probe JSONL, provider usage/billing reconciliation, prefix reuse and invalidation results; missing fields explicitly unknown.

### G05 [P0] Affinity and cache-aware routing
- **Good:** preserve session/deployment continuity without cross-user mixing.
- **Done:** verify actual LiteLLM option names and client session metadata for both harnesses; trace repeated turns, parallel independent sessions, expiration and explicit escalation; compare cache hits/model switches/cost with affinity off/on; no session leakage or silent downgrade.
- **Proof:** sanitized session/request/model/deployment IDs, cache ratios and switch counts, isolation test and paired results.

### G06 [P0 evaluation] Automatic complexity routing
- **Good:** cheap tasks stay cheap; hard/safety-sensitive tasks escalate; cache locality preserved.
- **Done:** verify installed license and schema before enabling; test existing routing cases plus ambiguity, short hard tasks (etcd quorum/security), long easy logs, failed fixes, context overflow, explicit expert override, parallel sessions and unavailable tier. Compare heuristic auto vs explicit tiers; report false economy/expert routing, actual chosen models, classifier overhead, success/cost and cache effects. If unavailable, keep explicit tiers and document blocked/deferred auto; no mandatory license purchase.
- **Proof:** expected/actual routing confusion matrix, session traces, task scores and full cost comparison, license status.

### G07 [P1] Observability of agent efficiency
- **Good:** compact metrics without recording prompts or customer data.
- **Done:** verify supported LiteLLM Prometheus metrics or minimal exporter; dashboard shows input/cache read/write/output, latency/TTFT, cost, switches, classifier costs, failure rate and cost/success; label cardinality bounded, no sensitive labels; synthetic test and alert on meaningful regression.
- **Proof:** dashboard JSON, metric samples, known-input reconciliation, redaction/cardinality test, rendered dashboard if available.

## Phase 4 — toolchain (evaluate individually, not bulk install)

For every tool below, apply F01, F06 and B04. Verify official docs/license, package/version, executable and relevant structured/bounded output; reject unsafe or redundant tools. Each listed tool is an individual candidate, even where grouped by workflow; record per-tool outcome and proof in its task folder. Repository-native verification wins over global defaults.

### T01 [P0] GCX
- **Good:** primary observability CLI for Grafana/Loki/Mimir/Tempo with scoped read-only contexts and bounded evidence.
- **Done:** verify actual CLI version/Grafana compatibility and agent mode, command/skill discovery, JSON projection, log/trace/metric limits, spill handling, error fidelity, context selection; exercise dashboards, alerts, PromQL/LogQL/TraceQL and cross-signal correlation on synthetic data. No write permission; compare native output vs ordinary CLI and optional Grafana MCP.
- **Proof:** commands and sanitized outputs per backend, denied write test, spill/truncation fidelity and paired usage/quality results.

### T02 [P0] GLab
- **Good:** primary GitLab CLI for CI, MR and upstream information without broad MCP overhead.
- **Done:** test scoped auth, pipeline/job status, bounded logs, MR diff, repository/API access, CI lint including includes/components, errors, pagination and skill discovery; no remote writes by default. Validate experimental skill commands against installed version.
- **Proof:** disposable GitLab project/session traces, CI lint valid/invalid tests, denied mutation, output/token comparison.

### T03 [P0] GH
- **Good:** primary GitHub CLI for bounded upstream research and review.
- **Done:** verify scoped auth, search, PR/issue/files/actions reads, JSON/jq filtering, pagination and skill discovery/preview/pinning where supported; no auto-install of skills or remote writes; compare to GitHub MCP if evaluated.
- **Proof:** sanitized outputs with pinned source URLs/commits, permission denial, paired task results.

### T04 [P0] kubectl
- **Good:** deterministic read-only cluster inspection, targeted fields and exact errors.
- **Done:** test namespace/context checks, workload/events/logs/services/endpoints, RBAC, storage and control-plane evidence in kind; bounded time/lines, JSONPath/jq projections; verify denied secrets/exec/write and no broad dumps.
- **Proof:** reproducible cluster fixtures, expected diagnosis vs actual, RBAC tests, output measurements.

### T05 [P0] Argo CD, Helm, Kustomize
- **Good:** inspect GitOps state and validate source changes, not live hotfixes.
- **Done:** separately verify argocd app status/tree/diff/sync history; Helm lint/template/values and upgrade rendering; Kustomize build; check drift, sync ordering/windows, ApplicationSet and resource tracking in disposable setup. No production sync/rollback or secret output.
- **Proof:** per-tool command/exit logs, broken/fixed charts and GitOps fixtures, read-only tests and bounded diff comparison.

### T06 [P0] Deterministic code and data access
- **Good:** small relevant reads, structural navigation and reliable verification.
- **Done:** individually evaluate git, ripgrep, fd, jq, yq, ast-grep and Make; test ignored files, exact errors, JSON/YAML projection, structural search, and deterministic command execution; preserve raw evidence and avoid redundant tools. For native IDE/LSP navigation compare with grep on Go/Python.
- **Proof:** per-tool version/command logs, fixtures with known symbols/fields, output-size and search correctness comparison.

### T07 [P0] Go verification
- **Good:** minimal correct Go changes, safe controller reconciliation.
- **Done:** test repository-native gofmt/go test/go vet and race when applicable; individually evaluate gopls, gotestsum, golangci-lint/staticcheck, govulncheck and controller-runtime envtest; use idempotence, finalizers, status, optimistic concurrency, cancellation, owner refs, compatibility and dependency fixtures. No new dependencies merely to satisfy toolkit defaults.
- **Proof:** failing/passing tests, race or envtest output when applicable, vulnerability/static analysis reports, per-tool adoption decision.

### T08 [P0] Python and Bash verification
- **Good:** follow existing project tooling and catch real regressions.
- **Done:** separately evaluate uv, Ruff, pytest, ty/Pyright, ShellCheck, shfmt and Bats; verify Python packaging/types/async and Bash quoting/portability/idempotence fixtures; do not introduce new project tools without justification.
- **Proof:** per-tool failing/passing fixtures and command outputs, compatibility and adoption decisions.

### T09 [P1] Kubernetes/GitOps extensions
- **Good:** fewer calls or clearer deterministic checks than raw manifests.
- **Done:** individually evaluate kubectl-tree, Stern (bounded/non-follow), kubectl-neat (retain causal fields), Kubeconform, dyff, Chainsaw, helm-unittest, Pluto, Conftest; compare to native commands for ownership, logs, schema, semantic diff, integration and policy tests. Pin plugin sources. K8sGPT/kubectl-ai only as isolated comparative experiments, not default additional LLM agents.
- **Proof:** per-tool broken/fixed fixture and output fidelity, calls/tokens, permission behavior and decision.

### T10 [P1] Additional domain verification
- **Good:** deterministic checks for CI, observability and IaC/security.
- **Done:** separately evaluate actionlint, GitLab CI lint API (T02), promtool, mimirtool, logcli, Alloy validation, amtool, OpenTofu/Terraform validate/plan, TFLint, Trivy, Gitleaks and Cosign; use local/synthetic artifacts, redact plans, no apply/push/signing without authorization. Add only where project or GCX lacks capability.
- **Proof:** per-tool known-good/bad inputs, expected diagnostic and exit code, output fidelity, no secret exposure, decision.

### T11 [P0 evaluation] RTK
- **Good:** opt-in command output reduction without losing errors or changing command semantics.
- **Done:** verify wrapper and exact supported command mapping; compare off/on for git, Go tests, Python, kubectl/GLab/GCX where supported; check exit status, stderr, unusual error and fallback/raw mode, quoting and no automatic retry of mutations; never double-filter optimized output by default. Evaluate optional hooks only after wrapper proves value and review scope.
- **Proof:** golden raw-vs-filtered outputs, error/exit-code tests, token and success/cost comparison.

### T12 [P1] Context Mode
- **Good:** searchable bounded external tool output without permanent context bloat.
- **Done:** verify both harness integrations, storage isolation/retention, indexing and retrieval fidelity, raw evidence access, behavior with large logs, duplicate data and secrets; compare separately vs baseline and RTK, then combination only if useful.
- **Proof:** synthetic large-output retrieval tests, redaction/cleanup checks, paired context/cache/cost results.

### T13 [P1] Semantic navigation and documentation
- **Good:** accurate symbol and version-specific docs on demand.
- **Done:** compare native gopls/LSP vs gopls MCP vs Serena for Go and Python; compare Context7 vs pinned upstream documentation for versioned APIs; validate exact symbols/version, minimal schema/tool exposure, no secret upload. Use one navigation path unless complementary value demonstrated.
- **Proof:** symbol/doc benchmark, version citations, tool-schema overhead and quality/cost comparisons.

## Phase 5 — curated skills

All seven current skills are candidates, not approved by existence. For every candidate (including upstream bundles), inspect actual SKILL.md, referenced files/scripts, license, pinned source/hash, trigger, permissions, tested versions, redundancy and injection risk. Use `research/skill-review.tsv` plus per-skill evidence; prefer short procedure and exact verification over generic advice. Apply B04 on relevant and irrelevant/holdout tasks; verify correct activation and no unnecessary activation. Do not bulk import or increase permanent instructions. For all S tasks Done includes approve/reject/defer each subcandidate and keep only proven material.

### S01 [P0] Kubernetes skills
- **Good:** evidence-driven triage with minimal calls and correct root cause.
- **Done:** audit existing k8s-triage and k8s-servant collection; evaluate workload/scheduling/image/probe/OOM, service/network/DNS/CoreDNS/Cilium bootstrap, manifest validation; then RBAC/storage/control-plane/etcd/node/API/upgrades/autoscaling/cert-manager/OTel troubleshooting. Reuse verified kind fixtures, not untested recipes; merge overlapping skills only when useful.
- **Proof:** provenance and trigger matrix, real kind broken/fixed cases, root-cause evidence, skill-on/off paired outcomes per candidate.

### S02 [P0] GitOps and Helm skills
- **Good:** distinguish source drift, rendering, reconciliation and rollout failures; verify Git source.
- **Done:** audit gitops-helm and upstream candidates for Argo sync/drift, GitOps change verification, ordering, ApplicationSet, windows, resource tracking, Helm render/template/chart testing/upgrade compatibility; include sync window and tracking edge cases. Keep only unique tested procedures.
- **Proof:** source/skill audit, disposable Argo/Helm cases with known expected state, skill-on/off results.

### S03 [P0] Observability skills
- **Good:** GCX-first progressive discovery; no duplication of built-in skills.
- **Done:** enumerate pinned GCX and Grafana upstream skills; audit debug-with-grafana, dashboard creation/management/setup if available, alert/RCA, datasource and metric/log/trace investigation, dashboards as code/GitOps, SLO/instrumentation; test PromQL, LogQL, TraceQL, correlation, alert validation, Mimir cardinality, Loki/Tempo ingestion, tenant boundaries. Compare discovery bridge vs imported snapshot vs no skill; reject unneeded cloud administration.
- **Proof:** actual upstream skill names/version/hash/license, synthetic multi-signal incident and query validation, activation and token/cost comparison.

### S04 [P0] GitLab skills
- **Good:** correct pipeline diagnosis and CI lint with version-matched upstream procedures.
- **Done:** audit current gitlab-ci and GLab bundled skills; evaluate CI rules/includes/components, runner failure, job logs, artifacts, security scanning/policies and MR review; validate with disposable pipelines and lint API; retain only missing knowledge or proven upstream snapshots.
- **Proof:** provenance/trigger checks, known CI failures and validated fixes, paired outcomes.

### S05 [P0] Go and controller skills
- **Good:** verified minimal changes, convergence and safe API behavior.
- **Done:** audit go-controller and Go upstream/gopls instructions; evaluate Go change verification/test diagnosis, reconciliation, concurrency, controller testing, API compatibility, performance and module diagnosis. Use unit/race/envtest holdouts; avoid generic Go tutorials.
- **Proof:** provenance, idempotence/concurrency/finalizer cases, verifier output, skill-on/off results.

### S06 [P0] Python/Bash and local verification skills
- **Good:** short project-aware verification, no framework churn.
- **Done:** audit local-verification and candidate Python change/test/packaging/async and Bash verification/portability/idempotence procedures; compare skill vs no skill using real failing tests and repository conventions; split only if activation/quality improves.
- **Proof:** candidate review matrix, failing/passing fixtures, activation/overhead and cost comparison.

### S07 [P0] GitHub, research and security skills
- **Good:** pinned upstream evidence, no untrusted instructions executed.
- **Done:** audit upstream-research, GH skill discovery and candidates for dependency upgrades, Actions diagnosis, conflict resolution and security boundary review; require official/versioned references and distinguish evidence from speculation; test injected docs/issues, incompatible versions and secret handling.
- **Proof:** provenance, adversarial and version mismatch cases, citations and verification results.

### S08 [P1] Docker and external skill catalogs
- **Good:** discover reusable narrow skills without installing bundles.
- **Done:** review Docker official foundations/build/Compose skills and AgentSync catalog, awesome-copilot and other referenced curated repositories; review user research collection if supplied (otherwise record missing input); reject duplicates and unverified scripts; test Docker build/security and Compose fixtures before adoption.
- **Proof:** pinned catalog inventory, individual candidate decisions, build/Compose test and skill comparison.

## Phase 6 — optional MCP and advanced optimization

### M01 [P1] MCP evaluations
- **Good:** enable only a demonstrably useful, least-privilege server for relevant tasks.
- **Done:** individually evaluate gopls, Context7, Kubernetes, Grafana, GitLab, GitHub, Argo CD and Serena using official versions; test native AgentSync sync, both harnesses, selective toolsets, on-demand availability, schema tokens, read-only identities and forbidden calls (including exec/secrets/writes). Compare CLI/native baseline per server. No global default enablement unless common gate and F06 pass. Reject redundant filesystem/git/memory/sequential-thinking servers absent specific evidence.
- **Proof:** per-server config/version/tool inventory, permission denial tests, schema/context overhead, paired success/cost and decision.

### E01 [P1] Context pruning/compaction
- **Good:** remove redundant output while preserving causal evidence and cache reuse.
- **Done:** compare native compaction, DCP/Sleev and optional Headroom/SWE-Pruner approaches separately; test large logs, multi-turn fixes, exact errors, source fidelity, cache invalidation and recovery. No irreversible loss of evidence or mandatory plugin.
- **Proof:** before/after context and cache metrics, retained-evidence tests, quality/cost comparison.

### E02 [P2] TokenEconomizer and micro-skills
- **Good:** learned efficiency only when generalizes, no uncontrolled prompt accumulation.
- **Done:** verify supported OpenCode/VS Code/Copilot integration (CLI is not assumed equivalent to VS Code), tool pruning limits, data retention and license; test repeated tool calls/failure loops and held-out tasks; review generated micro-skills manually; compare without persistent cross-session sensitive data.
- **Proof:** integration capability matrix, sanitized experiments, held-out results, reviewed micro-skill diffs and decision.

### E03 [P2] Custom diagnostic wrappers
- **Good:** deterministic bounded summaries only for demonstrated gaps.
- **Done:** identify gaps after CLI/MCP evaluations; candidate workload-summary, pod-failure-summary, service-path, argocd-app-summary, pipeline-failure-summary, helm-validate, go/python/shell-verify, observability-query, change-summary. Implement only proven gaps, prefer Go if needed; JSON status/evidence/truncated/raw reference, safe exit codes and raw access; no credentials or mutation.
- **Proof:** per-wrapper gap evidence, golden/negative fixtures, raw fidelity, calls/tokens/quality comparison.

### E04 [P2] DevOps-aware classifier and escalation
- **Good:** improve over generic auto routing without classifier overhead or cache thrash.
- **Done:** only after G06 evidence; compare rules vs existing heuristic for short difficult incidents, security, concurrency, contradictory evidence, repeat failures and context limits; task affinity, explicit expert override, no auto downgrade mid-task; measure classifier costs and false escalations.
- **Proof:** held-out confusion matrix, routing traces, cost/success comparison, fallback tests.

### E05 [P2] Agent orchestration and additional profiles
- **Good:** optional isolation or specialization only where measurable.
- **Done:** compare three-role baseline vs explore/plan/review subagents, task profiles (development, Go controller, Kubernetes, GitOps, CI/CD, observability, security, research), and slim orchestration references (Oh My OpenCode Slim/full only as candidates); no mandatory chains, no duplicate agent context; evaluate handoff state and permissions. Avoid embeddings/memory frameworks or verbose persona packs absent evidence.
- **Proof:** task/role/tool matrix, handoff traces, context/tool overhead, paired success/cost and decision.

## Phase 7 — release gate

### R01 [P0] End-to-end and release
- **Good:** another agent can reproduce installation and tests from the ZIP without guessing.
- **Done:** all P0 items PASS or explicitly BLOCKED (blocked release-critical items prohibit production-ready claim); optional evaluations have recorded decisions. Run clean unzip/install/preview/sync/doctor/rollback, both harnesses, native baseline and supported optional gateway modes, complete regression suite, approved skills and security checks. Validate docs against exact versions; ensure no secrets, generated local credentials, raw evidence, caches or unapproved plugins in ZIP. Publish known limitations, lockfile, release checksum and sanitized test report. Distinguish experimental from production-ready.
- **Proof:** final `TEST-REPORT.md`, task status register with evidence paths, test outputs, benchmark/usage summary, clean artifact inventory and SHA256.
