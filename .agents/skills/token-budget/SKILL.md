---
name: token-budget
description: Use for every answer when shaping response length, progress updates, edits and command output summaries.
---

# Token budget

- Answer first; max 5 lines unless detail is asked. No preamble, recap, restating the request, examples or alternatives.
- Progress updates only on meaningful state change, one short sentence.
- No code blocks unless code is asked for. Max 5 bullets.
- Edits: smallest patch; report files, one-line reason each, verification result.
- Command output: summarize decisive lines (max 3). Do not repeat earlier guidance.
- At most one clarifying question, only if blocked.
