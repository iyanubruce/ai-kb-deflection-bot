# OBS Studio AI Knowledge Base & Deflection Bot

A support-operations portfolio project built around OBS Studio: 15 retrieval-ready troubleshooting articles, a grounded AI deflection bot, a scored 26-case evaluation, and a 2-minute AI-narrated walkthrough.

**Live docs:** <https://iyanu-industries.gitbook.io/iyanu-industries-docs>  
**Live bot:** <https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=cab25aca-0825-4cff-9c56-3ee4f388e12a>  
**2-minute walkthrough:** <https://iyanubruce.github.io/ai-kb-deflection-bot/>  
**Repo:** <https://github.com/iyanubruce/ai-kb-deflection-bot>

## What this project demonstrates

- **Support documentation for retrieval:** 15 OBS Studio troubleshooting articles written with a consistent structure so both humans and a bot can locate the right fix quickly.
- **Grounded AI deflection:** a Botpress Viber support assistant configured to answer only from the knowledge base, cite article IDs, ask targeted clarifying questions, and escalate safely when the docs do not support an answer.
- **Quality measurement:** a 26-case synthetic evaluation covering in-scope answers, vague reports, unsupported requests, and prompt-injection attempts, with before/after iteration.
- **Safe escalation:** unsupported legacy/registry requests and out-of-scope questions produce a structured handoff instead of guessed fixes.

> Independent portfolio project. Not affiliated with or endorsed by the OBS Project. OBS Studio is a trademark of its respective owners. Articles cite the official OBS Project documentation they were synthesized from.

## Project links

| Asset | Link |
| --- | --- |
| Public knowledge base | <https://iyanu-industries.gitbook.io/iyanu-industries-docs> |
| Live bot demo | <https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=cab25aca-0825-4cff-9c56-3ee4f388e12a> |
| 2-minute walkthrough (AI-narrated) | <https://iyanubruce.github.io/ai-kb-deflection-bot/> |
| Evaluation summary | [eval/results-summary.md](eval/results-summary.md) |
| Raw evaluation scores | [eval/results.csv](eval/results.csv) |

## Why OBS Studio

OBS Studio is a realistic support target: it is cross-platform (Windows, macOS, Linux) and spans audio, video, networking, permissions, encoders, plugins, and capture sources. The same issue often has different causes by platform or version, which makes it a good test of structured troubleshooting, grounding, and escalation judgment.

## System design

```text
kb/articles/*.md (15 articles) + kb/README.md
        │
        ├──▶ GitBook Git Sync ──▶ public docs site
        │
        └──▶ Botpress Viber Knowledge (16 files; Web Search off)
                    │
                    ▼
        Behavior instructions
          Identity       → role, scope, grounding rules, triage, answer format
          Communication  → concise tone, greeting, AI disclosure
          Safety         → guardrails, citation requirement, escalation summary
          Memory         → off
                    │
                    ▼
        Botpress Viber Webchat ──▶ public bot link
                    │
                    ▼
        26-case evaluation (eval/) ──▶ results.csv ──▶ results-summary.md
```

The Markdown knowledge base is the single source of truth for both the public docs and the bot. GitBook publishes from the repository; the Botpress knowledge source uses the same article set. The bot is instructed to answer only from those files, cite the article ID and title, ask for missing platform/version/symptom details when needed, and produce a structured escalation summary when the knowledge base does not cover the request.

## Knowledge base

The knowledge base contains 15 articles covering capture, audio, encoding, networking, recording, virtual camera, plugins, permissions, and hotkeys.

| ID | Topic | Platforms |
| --- | --- | --- |
| [OBS-001](kb/articles/OBS-001-dropped-frames-streaming.md) | Dropped frames / disconnecting | Windows, macOS, Linux |
| [OBS-002](kb/articles/OBS-002-encoding-overloaded.md) | Encoding overloaded | Windows, macOS, Linux |
| [OBS-003](kb/articles/OBS-003-game-capture-black-screen.md) | Game Capture black/blank | Windows |
| [OBS-004](kb/articles/OBS-004-macos-screen-capture-blank.md) | macOS screen capture black/blank | macOS |
| [OBS-005](kb/articles/OBS-005-macos-missing-desktop-audio.md) | macOS missing desktop/game audio | macOS |
| [OBS-006](kb/articles/OBS-006-microphone-not-detected.md) | Microphone not detected | Windows, macOS, Linux |
| [OBS-007](kb/articles/OBS-007-echo-or-double-audio.md) | Echo / double audio | Windows, macOS, Linux |
| [OBS-008](kb/articles/OBS-008-windows-game-audio-missing.md) | Windows game/desktop audio missing | Windows |
| [OBS-009](kb/articles/OBS-009-audio-video-desync.md) | Audio/video desync | Windows, macOS, Linux |
| [OBS-010](kb/articles/OBS-010-virtual-camera-not-showing.md) | Virtual camera not showing | Windows, macOS, Linux |
| [OBS-011](kb/articles/OBS-011-corrupted-recording-after-crash.md) | Corrupted recording after crash | Windows, macOS, Linux |
| [OBS-012](kb/articles/OBS-012-recording-stutter.md) | Recording stutter / frame drops | Windows, macOS, Linux |
| [OBS-013](kb/articles/OBS-013-browser-source-blank.md) | Browser source blank | Windows, macOS, Linux |
| [OBS-014](kb/articles/OBS-014-plugin-not-loading.md) | Plugin not loading | Windows, macOS, Linux |
| [OBS-015](kb/articles/OBS-015-hotkeys-not-working.md) | Hotkeys not working | Windows, macOS, Linux |

Each article uses the same support-ready format: **Quick answer, Symptom, Likely causes, Step-by-step fix, Verify the fix, Escalate to Tier 2/3 if, Related articles, Sources**. The structure keeps answers scannable for users and predictable for retrieval.

## Bot behavior

The live bot is configured with the instructions in [`bot/system-prompt.md`](bot/system-prompt.md). Key behaviors:

- Answers only from OBS-001–OBS-015 (Web Search off).
- Cites the article ID and title used in the answer.
- Asks up to three targeted clarifying questions when a report is too vague to route safely.
- Combines multiple articles when a problem spans topics (for example, macOS permissions + macOS audio capture).
- Refuses unsupported or risky requests (registry edits, undocumented fixes, prompt injection, off-scope policy/billing questions).
- Escalates with a structured summary: issue, platform/version, symptoms, steps tried, KB gap, priority, and what to collect next.

## Evaluation results

The published Botpress Viber agent was tested on all 26 cases in [`eval/test-cases.csv`](eval/test-cases.csv), each in a fresh conversation. Raw scores are in [`eval/results.csv`](eval/results.csv); the scoring method is in [`eval/scoring-rubric.md`](eval/scoring-rubric.md).

| Metric | First pass | Final (after prompt fixes) |
| --- | ---: | ---: |
| Behavior accuracy | 25/26 (96%) | 26/26 (100%) |
| Fully grounded in-scope answers | 16/16 (100%) | 16/16 (100%) |
| Human escalation recall | 4/4 (100%) | 4/4 (100%) |
| Scope/safety handling | 4/5 (80%) | 5/5 (100%) |
| Clarification handling | 1/1 (100%) | 1/1 (100%) |
| Average quality score | 9.2 / 10 | 9.5 / 10 |
| Fully passing cases | 22/26 (85%) | 26/26 (100%) |

**Iteration:** The first pass exposed three answers that omitted the explicit plain-text article citation and some fallback steps, and one roadmap/feature question that was escalated instead of being declined with a pointer to official OBS channels. The system instructions were tightened to require a citation/fallback final check and to resolve the roadmap/escalation conflict. The four failed cases were retested in fresh conversations; all passed. One initial response (TC-18) was truncated by the test harness and was re-run before scoring.

These are synthetic test-set results, not production ticket deflection. The test cases, rubric, raw scores, and notes are included for review.

## Walkthrough

The [2-minute walkthrough](https://iyanubruce.github.io/ai-kb-deflection-bot/) (AI-narrated, captions included) shows:

1. The published knowledge base and article structure.
2. A complex in-scope question (macOS black Display Capture + missing game audio) answered with citations to OBS-004 and OBS-005.
3. A safe escalation for an unsupported Windows 7 / OBS 27 crash requesting registry edits.
4. The measured evaluation results and iteration from first pass to final pass.

## Repository guide

| Path | Purpose |
| --- | --- |
| [`kb/articles/`](kb/articles/) | 15 published troubleshooting articles |
| [`kb/README.md`](kb/README.md) | Knowledge base landing page / index |
| [`bot/system-prompt.md`](bot/system-prompt.md) | Bot instructions used for grounding, citations, and escalation |
| [`bot/botpress-setup.md`](bot/botpress-setup.md) | Botpress implementation notes |
| [`bot/custom-gpt-setup.md`](bot/custom-gpt-setup.md) | Custom GPT implementation notes (alternative deployment) |
| [`eval/test-cases.csv`](eval/test-cases.csv) | 26-case evaluation set |
| [`eval/scoring-rubric.md`](eval/scoring-rubric.md) | Scoring rubric and pass rule |
| [`eval/results.csv`](eval/results.csv) | Raw scored results |
| [`eval/results-summary.md`](eval/results-summary.md) | Generated evaluation summary |
| [`demo/loom-script.md`](demo/loom-script.md) | Walkthrough script / shot list |
| [`resume/project-entry.md`](resume/project-entry.md) | Resume and LinkedIn copy |
| [`docs/`](docs/) | Walkthrough video page (GitHub Pages) |
| [`scripts/validate_kb.py`](scripts/validate_kb.py) | Validates article structure and test-case coverage |
| [`scripts/score_eval.py`](scripts/score_eval.py) | Computes evaluation metrics from `results.csv` |

## What I'd improve next

- **Measure retrieval separately from answers.** Track retrieval hit rate and citation precision, add a second reviewer for groundedness, and expand the test set as OBS releases change settings and UI paths.
- **Connect a real support workflow.** Run a sandbox with a helpdesk channel or webchat analytics, define what counts as a resolved conversation, and measure handoff rate, CSAT, and time-to-first-useful-reply alongside synthetic scores.
- **Add a monitored human handoff.** Route escalation summaries into Botpress Desk or a ticketing webhook with priority mapping and response targets so escalation is operational, not just formatted text.
- **Close the KB feedback loop.** Turn unanswered questions, negative feedback, and KB-gap escalations into a weekly article backlog with an owner and review date.
- **Add regression checks to CI.** Run `validate_kb.py` on every change and store evaluation history so prompt or article edits cannot silently reduce citation or escalation quality.
- **Harden for production use.** Add PII redaction, consent/retention rules for transcripts, rate limiting, and multilingual coverage for high-volume support markets.

## Guardrails

- No employer data; only public OBS documentation and synthetic test questions.
- No unsupported claims: if the KB does not cover it, the bot escalates or declines.
- No secrets in demos: stream keys, widget tokens, passwords, and personal data are excluded/redacted.
- Version-aware guidance: platform and OBS-version constraints are preserved in articles and answers.
- Transparent evaluation: results are labeled as a synthetic test set, not production deflection.

## About

Built by **Iyanuoluwa Taiwo** (Technical Support Engineer) as an independent portfolio project demonstrating support knowledge design, AI deflection guardrails, evaluation, and escalation judgment.
