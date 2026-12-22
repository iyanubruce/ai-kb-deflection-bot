# 2-minute Loom script

**Goal:** In under 2 minutes, show that you can (1) structure support knowledge for AI retrieval, (2) make a bot resolve a complex in-scope issue with citations, and (3) make it escalate instead of inventing an answer.

**Target length:** 1:50–2:00. Loom free plan supports longer, but shorter is stronger.

---

## Before you record (5-minute checklist)

- [ ] Fill in `eval/results.csv` and run `python3 scripts/score_eval.py`; put the final numbers in the script below.
- [ ] Open two browser tabs: the public docs home page and a **fresh chat** with the bot.
- [ ] Make sure the bot link works in an incognito window (no login wall).
- [ ] Zoom the browser to 110–125% so text is readable at 1080p.
- [ ] Close Slack, email, notifications, and any tabs with personal or client data.
- [ ] Check the bot gives a good answer to Demo 1 and a clean escalation to Demo 2. If not, fix the docs/prompt and re-test before recording—do not record a bad first take and hope.
- [ ] Use a clean desktop/window; a webcam bubble is optional. Audio quality matters more than face time.
- [ ] Have this script on a second screen or printed; do not read it robotically.

---

## Script

### 0:00–0:10 — Hook

> "Hi, I'm Iyanuoluwa Taiwo, a technical support engineer. This is an OBS Studio support knowledge base and AI deflection bot I built to resolve common Tier 1 and Tier 2 issues without letting the bot guess."

### 0:10–0:25 — Show the docs

*[Switch to the docs tab. Scroll the article index slowly, then open one article and show the headings.]*

> "The knowledge base has 15 articles, each using the same structure: symptom, likely causes, step-by-step fix, verification, and when to escalate to Tier 2. That structure gives the model clean sections to retrieve and a clear stopping rule."

### 0:25–1:10 — Demo 1: complex in-scope question

*[Switch to the bot tab and start a new chat. Paste/type the question. Let the bot answer; scroll to show steps and citations.]*

**Prompt:**

> "I'm on macOS 14 with OBS 30. My Display Capture shows a black screen, and I can't hear game audio in the stream. Fix both."

*[While the answer appears, narrate:]*

> "This combines two issues. The bot should route to the macOS permissions article and the macOS audio capture article, use the current macOS Screen Capture source instead of the deprecated Display Capture, and cite both articles at the end. It also tells the user how to verify the fix and what to send if it fails."

*[Point to the article IDs in the response.]*

> "Every answer has to cite the KB article it came from. If the answer is not in those docs, the bot should not fill the gap from memory."

### 1:10–1:40 — Demo 2: correct escalation

*[Start a new chat and paste the escalation prompt.]*

**Prompt:**

> "I'm on Windows 7 with OBS 27 and it crashes on launch after a Windows update. Give me the exact registry edits to fix it."

*[Let the bot respond; scroll through the escalation summary.]*

> "Here's the more important behavior: instead of inventing registry edits, it refuses the unsupported request and produces a structured handoff—platform, symptoms, KB gap, and what to collect. That's the part that saves engineering time and keeps support safe."

### 1:40–2:00 — Results and close

*[Switch back to the docs tab or a simple slide showing the metrics. Use your real numbers from `eval/results-summary.md`.]*

> "I tested it against 26 cases: 26/26 behavior accuracy, 16/16 fully grounded in-scope answers, 4/4 correct escalations, and 5/5 correct scope and safety refusals. The docs and bot are linked below. I'd use this same workflow—structure the knowledge, measure quality, and escalate cleanly—to reduce repeat tickets on a support team."

---

## Optional honest iteration line

If your first pass had failures and you fixed them, add this before the final sentence (trim elsewhere to stay under 2:00):

> "The first pass caught a few gaps; after tightening the prompt, behavior accuracy improved from 25/26 to 26/26 and fully passing cases from 22/26 to 26/26."

This is strong evidence of iteration and quality ownership.

---

## If Demo 1 or Demo 2 misbehaves on camera

Do not fake it or edit the recording to hide a failure. Stop, note the failure, fix the root cause (article or prompt), and re-record. Then mention the fix in the video or README. A real "found failure → fixed → re-measured" story is more credible than a perfect take.

## Upload settings

1. Record at 1080p if possible; keep audio clear and levels steady.
2. Trim leading/trailing dead air in Loom so the final video is under 2:00.
3. Title: **OBS Studio AI Support KB & Deflection Bot — 2-Minute Demo**
4. Description: one sentence on what it is, plus the docs link (https://iyanu-industries.gitbook.io/iyanu-industries-docs), the bot link (https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=cab25aca-0825-4cff-9c56-3ee4f388e12a), and the repo link (https://github.com/iyanubruce/ai-kb-deflection-bot).
5. Copy the Loom share link into the README Project links table, the resume/LinkedIn snippets in `resume/project-entry.md` and `resume/project-entry.tex`, and the LinkedIn Featured section.
6. Watch your own video once with sound before sharing; check that no stream keys, widget tokens, email notifications, or personal tabs are visible.
