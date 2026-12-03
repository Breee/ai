# Optional LiteLLM gateway

Purpose: stable model aliases, provider prompt caching, routing and usage accounting. Native Copilot remains the control. Docker Compose v2 required. No automatic startup or sync.

## Setup

The LiteLLM proxy lives in the shared stack, `ai/docker/compose.yaml` (profile `langfuse`). Config: `ai/docker/litellm/config.yaml`. Nothing runs from this directory.

1. Start: `docker compose -f ../../docker/compose.yaml --profile langfuse up -d litellm-postgres litellm` (run from `ai/docker`).
2. Health: `http://litellm.localhost/health/liveliness`. Admin UI: `http://litellm.localhost/ui` (master key `sk-litellm-local`).
3. Connect Copilot: LLM Credentials > Your connections > `github-copilot`, with your own GitHub login.
4. Traces: LiteLLM sends each request to Langfuse (`http://langfuse.localhost`, project `vscode`).
5. Manually merge `../adapters/opencode/gateway.json` into OpenCode V2 config. In VS Code use Chat: Manage Language Models > Custom Endpoint; merge `../adapters/vscode/gateway.json` entries into `chatLanguageModels.json`. Preserve existing configs and native provider.

## Policy and measurement

Model aliases, caching and auto routing are not configured yet; add them to `config.yaml` when tested. Prefer task affinity; explicitly select expert for critical reasoning. Response/semantic cache off; provider-specific checkpoint injection not enabled. Affinity depends on client metadata. Probe emits JSONL usage only: absent fields are null; costs are estimates; verify provider cache/billing semantics. No proof of savings until measured.

Reachable through traefik on `*.localhost` only. Local proxy still sends context upstream. Check DB/log redaction with synthetic markers before real use; disable request logging if needed. Add alternative upstream environment variables only via reviewed local Compose override. `docker compose down` stops services and preserves the DB.

Evaluation: explicit tiers → cache probe → auto/affinity → RTK off/on. Change one variable at a time.

References: [routing](https://docs.litellm.ai/docs/proxy/auto_routing), [OpenCode](https://opencode.ai/docs/providers), [VS Code](https://code.visualstudio.com/docs/agent-customization/model-providers).
