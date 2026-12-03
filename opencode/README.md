# opencode

Personal opencode config and docs. This directory is the source of truth; `~/.config/opencode` only holds symlinks back here (`make sync`).

## Layout

| Path | What |
|---|---|
| `opencode.jsonc` | Config (global via symlink) |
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
| `opencode-runtime-fallback` | Per-agent fallback chains on 429/5xx errors |
| `@renjfk/opencode-voice` | TTS/STT with Piper + Ollama |
