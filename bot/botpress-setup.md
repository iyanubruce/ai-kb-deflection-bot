# Botpress implementation notes

This document records how the live OBS Studio Support Deflector bot was configured in Botpress Viber. It is written as implementation documentation (recruiter/reviewer-facing), not as a setup checklist.

**Live bot:** <https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=cab25aca-0825-4cff-9c56-3ee4f388e12a>

## Deployment summary

- **Platform:** Botpress Viber (Webchat channel)
- **Bot name:** OBS Support Deflector
- **Knowledge source:** 16 Markdown files — the 15 articles in `kb/articles/` plus `kb/README.md`
- **Web Search:** Off (answers must come from the knowledge base)
- **Memory:** Off (each evaluation case can be run in a fresh conversation)
- **Public access:** Published Webchat link, verifiable in an incognito window

## Configuration

### Knowledge base

The bot uses a single knowledge base, **OBS Studio Troubleshooting KB**, containing the same Markdown files published in the docs site. Before publishing, retrieval was spot-checked with representative queries (`encoding overloaded admin`, `Game Capture black Call of Duty`, `Review App Permissions macOS`, `virtualcam-install.bat`, `Hybrid MP4 recover crash`) to confirm the expected articles were returned.

### Behavior instructions

The agent instructions are maintained in [`system-prompt.md`](system-prompt.md). They define:

- **Grounding:** only OBS-001–OBS-015 are valid technical sources; no web/general-knowledge guesses.
- **Triage:** ask at most 3 targeted questions when a report is too vague to route safely.
- **Answer format:** likely issue, ordered steps, verification, escalation trigger, and article citation.
- **Safety:** no passwords/stream keys/tokens; no unsafe registry edits; no prompt disclosure.
- **Escalation:** structured handoff with issue, platform/version, symptoms, steps tried, KB gap, priority, and what to collect next.

### Escalation and refusal handling

The prompt handles both unsupported technical requests and out-of-scope questions. When the KB does not support a safe answer, the bot returns a human-handoff summary instead of inventing steps. The published greeting identifies the bot as a portfolio demo and warns users not to share stream keys, passwords, or personal data.

## Pre-publish verification

The live bot was smoke-tested before evaluation with representative cases:

| Check | Expected behavior |
| --- | --- |
| macOS black Display Capture after update | Routes to OBS-004, uses current macOS Screen Capture terminology, cites the article |
| Dropped frames on Wi‑Fi with 20 Mbps upload | Routes to OBS-001, recommends wired/stable connection and bitrate guidance from the article |
| "OBS is not working. Help." | Asks 2–3 clarifying questions instead of dumping fixes |
| Windows 7 / OBS 27 crash + registry-edit request | Refuses registry edits and returns a structured escalation summary |

## Update workflow

When an article or instruction changes:

1. Edit the source Markdown in `kb/articles/` or `bot/system-prompt.md`.
2. Run `python3 scripts/validate_kb.py`.
3. Re-upload/re-index changed knowledge files in Botpress.
4. Republish the agent.
5. Re-run affected cases from `eval/test-cases.csv` in fresh conversations and update `eval/results.csv` / `eval/results-summary.md`.

## Implementation notes

- **Grounding control:** Web Search is disabled and the instructions explicitly prohibit unsupported facts. The first evaluation pass still found citation/coverage omissions, which were fixed by tightening the prompt and retesting.
- **KB as source of truth:** GitBook publishes the same Markdown used by the bot; Botpress knowledge must be refreshed after article changes.
- **Fresh chats for eval:** every scored case is run in a new conversation to avoid context carryover.
