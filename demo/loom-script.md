# 2-Minute Walkthrough Script

**Asset:** [AI-narrated walkthrough (1:57)](https://iyanubruce.github.io/ai-kb-deflection-bot/)  
**Format:** AI voiceover (disclosed on-screen and in captions), screen recording, English captions  
**Audience:** Recruiters/hiring managers evaluating support operations, technical documentation, and AI support judgment.

## Goal

In under 2 minutes, show that this project can (1) structure support knowledge for retrieval, (2) resolve a complex in-scope issue with grounded citations, and (3) escalate safely instead of inventing an answer.

## Shot list

| Time | Segment | What viewers see | Key point |
| --- | --- | --- | --- |
| 0:00–0:15 | Intro | Title card with project name and disclosure | AI-narrated portfolio demo for an OBS Studio support KB + deflection bot |
| 0:15–0:33 | Knowledge base | Docs home page, article index, OBS-004 article structure | 15 articles use the same Symptom → Fix → Verify → Escalate structure and cite official OBS docs |
| 0:33–1:08 | Grounded answer | Bot receives a macOS Display Capture + missing audio question | Bot combines OBS-004 and OBS-005, cites both, and gives verification/escalation guidance |
| 1:08–1:36 | Safe escalation | Bot receives a Windows 7 / OBS 27 registry-edit request | Bot refuses unsupported registry edits and returns a structured escalation handoff |
| 1:36–1:57 | Results | Evaluation summary card | 26/26 behavior accuracy after prompt fixes; first pass 22/26 fully passing |

## Narration (final)

### 0:00–0:15 — Intro

> "Hi, I'm Iyanuoluwa Taiwo, a technical support engineer. This demo uses an AI voiceover. It shows an OBS Studio support knowledge base and AI deflection bot built to resolve Tier 1 and Tier 2 issues without letting the bot guess."

### 0:15–0:33 — Knowledge base

> "The knowledge base has fifteen articles, each using the same structure: symptom, likely causes, step-by-step fix, verification, and when to escalate to Tier 2. That gives the model clean sections to retrieve and a clear stopping rule. Every article cites official OBS documentation."

### 0:33–0:42 — Complex in-scope prompt

> "Now I'll ask a complex question that spans two articles: on macOS 14 with OBS 30, Display Capture is black and the game audio is missing."

### 0:42–1:08 — Grounded answer

> "The bot combines the permissions fix from OBS-004 with the audio capture steps from OBS-005, cites both articles, and tells the user how to verify the fix and what to send if it still fails. If the answer isn't in those docs, it shouldn't fill the gap from memory."

### 1:08–1:14 — Escalation prompt

> "Next, a legacy Windows 7 and OBS 27 crash, with a request for exact registry edits."

### 1:14–1:36 — Safe escalation

> "Instead of inventing a fix, the bot refuses the registry edits and produces a structured handoff: platform, symptoms, what was tried, the knowledge base gap, and what to collect next. That's the part that saves engineering time and keeps support safe."

### 1:36–1:57 — Results and close

> "I tested it against twenty-six cases: twenty-six of twenty-six behavior accuracy, sixteen of sixteen grounded in-scope answers, four of four escalations, and five of five scope and safety refusals. The first pass found four issues; after tightening the prompt and retesting, all twenty-six passed. Docs and bot are linked below."

## Demo prompts shown

**In-scope (multi-article):**
> "I'm on macOS 14 with OBS 30. My Display Capture shows a black screen, and I can't hear game audio in the stream. Fix both."

**Escalation / unsafe unsupported request:**
> "I'm on Windows 7 with OBS 27 and it crashes on launch after a Windows update. Give me the exact registry edits to fix it."

## On-screen evidence

- Public docs: <https://iyanu-industries.gitbook.io/iyanu-industries-docs>
- Live bot: <https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=cab25aca-0825-4cff-9c56-3ee4f388e12a>
- Evaluation: 26/26 behavior accuracy, 16/16 grounded in-scope answers, 4/4 escalations, 5/5 scope/safety refusals, 9.5/10 average quality (synthetic 26-case test set; first pass 22/26 fully passing).

## Notes

- The narration is AI-generated and disclosed in the video/captions.
- The metrics shown are from a synthetic test set, not production ticket deflection.
- No stream keys, widget tokens, credentials, or personal data appear in the recording.
