# F05 partial evidence (2026-12-03)

Scratch opencode (isolated HOME/XDG), LiteLLM -> github_copilot/claude-haiku-4.5, prompt "Reply with the single word: ok", fresh session per role.

| role | input tokens | output | cost (USD) |
|---|---|---|---|
| build | 3565 | 4 | 0.003585 |
| diagnose | 3062 | 4 | 0.003082 |
| expert | 3565 | 4 | 0.003585 |

Static budget (make validate): shared 570 B, skills total 3508 B (on demand).
Limitations: one run per role (no repeats); no no-toolkit baseline measured, so toolkit overhead vs plain opencode is unknown; build and expert identical input suggests same tool set (diagnose has fewer tools); stop/escalation behavior not tested.
