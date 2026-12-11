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
| `AGENTS.md` | Instructions loaded into every session |
| `docs/` | Personal docs |
| `docs/voice-setup.md` | TTS/STT setup guide (Piper + Ollama) |
| `agents/` | Custom agents |
| `commands/` | Custom commands |
| `skills/` | Skills specific to this store (model-research, project-management) |
| `../skills/` | Shared repo skills (also on `skills.paths`) |

## Conventions

- Edit files here, not under `~/.config/opencode`.
- Prefer new agent/command/skill files over inlining them in `opencode.jsonc`.
- Restart opencode after config, agent, skill, or plugin changes.
- Use `aictx switch local` or `aictx switch <name>` to switch gateways and refresh expired tokens; `make sync` defaults to local (`CONTEXT=<name>` overrides it).
- `aictx.yaml` and `contexts/*.yaml` are machine-only (gitignored): they can hold internal hostnames. `make sync` scaffolds `aictx.yaml` and a starter `contexts/local.yaml` on a fresh machine; add more contexts by hand and `aictx login <name>`.
- Mastery agents live in the mastery repo under `.opencode/agents/`, not here.

## Model Setup

Free model stack using OpenCode Zen. Copilot only as last resort. Updated via `/update-models`.

| Agent | Model | Fallback Chain |
|-------|-------|---------------|
| `small_model` | `opencode/nemotron-3.5-lightning-free` | — |
| `model` (main) | `opencode/deepseek-v4.1-flash-free` | — |
| `explore` | `opencode/nemotron-3.5-lightning-free` | Hy4 Flash → OpenRouter Nemotron 3.5 Lightning |
| `general` | `github-copilot/claude-opus-5.5` | DeepSeek V4.1 Flash → Hy4 Flash → MiMo V2.6 Flash |
| `browser` | `github-copilot/claude-haiku-5.5` | — |

### Keeping models current

- **Manual**: Run `/update-models` to research and apply latest free models
- **Advisory**: Load the `model-research` skill for benchmark comparison without auto-apply

### Provider API keys

| Provider | Env var | Source |
|----------|---------|--------|
| OpenRouter | `OPENROUTER_API_KEY` | `pass show OPENROUTER_API_KEY` |
| GitHub Copilot | built-in | `gh auth token` |

## Plugins

| Plugin | Purpose |
|--------|---------|
| `@tarquinen/opencode-dcp` | DCP integration |
| `@renjfk/opencode-voice` | TTS/STT with Piper + Ollama |
