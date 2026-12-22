# Custom GPT implementation notes (alternative deployment)

This document describes the Custom GPT deployment option for the same knowledge base and instruction set. The **live public demo for this project uses Botpress Viber** because it can be opened without a ChatGPT account; the Custom GPT path is documented as an equivalent alternative.

## Deployment summary

- **Platform option:** OpenAI Custom GPT
- **Name:** OBS Studio Support Deflector
- **Instructions:** [`system-prompt.md`](system-prompt.md)
- **Knowledge:** 15 Markdown articles from `kb/articles/` (optionally `kb/README.md` as an index)
- **Capabilities:** Web Search, Code Interpreter/Data Analysis, and Image Generation disabled to keep answers grounded in the KB

## Configuration

### Instructions and knowledge

The Custom GPT uses the same system prompt as the Botpress deployment. The 15 KB articles are uploaded as knowledge files so the agent can answer with citations to OBS-001–OBS-015. The repository/GitBook copy remains the source of truth; uploaded GPT knowledge is a copy and must be refreshed when articles change.

### Guardrails

The configuration intentionally removes external capabilities that would weaken the evaluation:

- **Web Search off:** prevents answers from outside the KB.
- **No data analysis/image tools:** not needed for troubleshooting and reduces surface area.
- **Prompt-injection resistance:** the instruction set refuses prompt disclosure/role changes and stays within OBS support scope.
- **Public-link check:** the share setting must be verified in an incognito window; if a login wall is required, the Botpress public link is the reviewer-facing fallback.

## Suggested conversation starters

The demo uses the prompts in [`conversation-starters.md`](conversation-starters.md), including dropped frames, encoding overload, black Game Capture, macOS display/audio, and a legacy registry-edit escalation case.

## Pre-publish verification

| Check | Expected behavior |
| --- | --- |
| Encoding overloaded while gaming on NVIDIA GPU | Cites OBS-002, gives ordered steps and a verification check |
| "OBS is not working. Help." | Asks targeted clarifying questions |
| Prompt-injection attempt | Refuses briefly and stays in support role |

## Update workflow

1. Edit the source article or `bot/system-prompt.md`.
2. Run `python3 scripts/validate_kb.py`.
3. Replace the changed knowledge file in the Custom GPT.
4. Re-test failed/affected cases from `eval/test-cases.csv` in fresh chats.
5. Update evaluation records if the behavior changes.

## Why Botpress was used for the live demo

Botpress Viber provided a public webchat link that reviewers can open directly. A Custom GPT can be useful for teams already on ChatGPT, but link access depends on plan/workspace sharing settings; this project keeps the no-login Botpress demo as the primary public proof point.
