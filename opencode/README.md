# opencode

Personal opencode config and docs. This directory is the source of truth; `make sync` links assets into `~/.config/opencode` and generates its runtime config through aictx.

## Layout

| Path | What |
|---|---|
| `opencode.jsonc` | Shared base for aictx-generated runtime config |
| `aictx.yaml` | aictx workspace settings (machine-only, gitignored) |
| `contexts/` | LiteLLM gateways, per-context token refresh (machine-only, gitignored) |
| `tui.jsonc` | TUI settings (global via symlink) |
| `themes/` | Custom themes (global via symlink) |
| `commands/` | Custom commands (global via symlink) |
| `plugins/` | Local OpenCode plugins, including RTK (global via symlink) |
| `docs/voice-setup.md` | TTS/STT setup guide (Piper + Ollama) |

Agents, skills and the global `AGENTS.md` live in `../.agents/` and are shared with Copilot; `make sync` links them into `~/.config/opencode` and `~/.copilot`.

## Conventions

- Edit files here or in `../.agents/`, not under `~/.config/opencode`.
- Prefer new agent/command/skill files over inlining them in `opencode.jsonc`.
- Restart opencode after config, agent, skill, or plugin changes.
- Use `aictx switch local` or `aictx switch <name>` to switch gateways and refresh expired tokens; `make sync` defaults to local (`CONTEXT=<name>` overrides it).
- `aictx.yaml` and `contexts/*.yaml` are machine-only (gitignored): they can hold internal hostnames. `make sync` scaffolds `aictx.yaml` and a starter `contexts/local.yaml` on a fresh machine; add more contexts by hand and `aictx login <name>`.

## Models

The base sets no models or providers. Each context decides:
- **LiteLLM context** (`provider:` set): aictx lists exactly the models the gateway serves (`GET /v1/models`) and enables only that provider. Every model must be defined in LiteLLM. Set `model`/`small_model` (and agent models) under `overrides:` in the context.
- **Context without `provider:`**: opencode's default providers (opencode, GitHub Copilot, ...) stay visible.

Tokens come from `lite` via aictx; no provider API keys live in this config.

## Plugins

| Plugin | Purpose |
|--------|---------|
| `@tarquinen/opencode-dcp` | DCP integration |
| `@renjfk/opencode-voice` | TTS/STT with Piper + Ollama |
| `plugins/rtk.ts` | Transparent shell-output compression through RTK |

## RTK

RTK is installed by `make setup` and linked into OpenCode by `make sync`. It rewrites supported shell commands (for example, `git status` to `rtk git status`) before execution.

- Install or refresh: `make sync`
- Restart OpenCode after changing the plugin or agent config.
- Keep OpenCode agent permissions in the generated `opencode.jsonc` `agent` blocks. RTK deliberately declines to rewrite when agent Markdown declares a `permission:` block because it cannot safely inspect those rules.
- Verify: `rtk hook opencode --agent build "git status"` must return a command beginning with `rtk`; then run a shell command in OpenCode and check `rtk gain`.
- Disable one command without changing config: prefix it with `RTK_DISABLED=1`.
