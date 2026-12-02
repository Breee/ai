# Optional LiteLLM gateway

Purpose: stable model aliases, provider prompt caching, routing and usage accounting. Native Copilot remains the control. Docker Compose v2 required. No automatic startup or sync.

## Setup

1. In `gateway/`, copy `.env.example` to `.env`; `chmod 600 .env`. Set reviewed LiteLLM image (>=1.108.0 for per-user Copilot OAuth), optional `POSTGRES_IMAGE` digest, unique URL-safe hex password and `sk-` prefixed master key (`openssl rand -hex 32`). Never commit secrets.
2. Follow the [Copilot provider guide](https://docs.litellm.ai/docs/providers/github_copilot) for authentication and allowed usage. If dashboard bootstrap is needed, start with `model_list: []` and the `general_settings` from `render.py`. Run `docker compose up -d`; open `http://localhost:4000/ui`. Create the example `github-copilot` credential if supported. Check release-specific credential and DB model-storage requirements; sample OAuth configuration is unverified. Use virtual client keys, not admin keys.
3. Copy `models.example.json` to `models.json`; replace all placeholders with available tool-calling Chat Completions models and verified credential settings. Run `python3 render.py models.json`, then `docker compose up -d --force-recreate proxy`. For licensed Auto Router only, render with `--auto`. Never silently fall back to another paid provider.
4. Export `LITELLM_API_KEY` securely with a client key. Run `python3 probe.py --model economy --calls 3` (real billable requests). Test balanced/expert and auto if enabled. Verify streaming and tool calling in both harnesses.
5. Manually merge `../adapters/opencode/gateway.json` into OpenCode V2 config. In VS Code use Chat: Manage Language Models > Custom Endpoint; merge `../adapters/vscode/gateway.json` entries into `chatLanguageModels.json`. Set actual context/output limits (minimum across auto candidates). Preserve existing configs and native provider.

## Policy and measurement

Aliases: economy, balanced, expert; auto is optional. Prefer task affinity; explicitly select expert for critical reasoning. Response/semantic cache off; provider-specific checkpoint injection not enabled. Affinity depends on client metadata. Probe emits JSONL usage only: absent fields are null; costs are estimates; verify provider cache/billing semantics. No proof of savings until measured.

Loopback only. Local proxy still sends context upstream. Check DB/log redaction with synthetic markers before real use; disable request logging if needed. Add alternative upstream environment variables only via reviewed local Compose override. `docker compose down` stops services and preserves the DB.

Evaluation: explicit tiers → cache probe → auto/affinity → RTK off/on. Change one variable at a time.

References: [routing](https://docs.litellm.ai/docs/proxy/auto_routing), [OpenCode](https://opencode.ai/docs/providers), [VS Code](https://code.visualstudio.com/docs/agent-customization/model-providers).
