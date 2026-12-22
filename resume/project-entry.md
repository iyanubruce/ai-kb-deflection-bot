# Resume and LinkedIn project entry

Docs, bot, evaluation results, and the resume copy are filled in and placeholder-free. When the Loom is recorded, add it using the optional snippet in "When the Loom is recorded" below.

## Resume entry (3 bullets)

**OBS Studio AI Support Knowledge Base & Deflection Bot** — *Independent portfolio project* | [GitHub](https://github.com/iyanubruce/ai-kb-deflection-bot)
- **Knowledge base:** Authored 15 retrieval-ready OBS Studio troubleshooting articles using a consistent Symptom → Likely Cause → Step-by-Step Fix → Verification → Tier 2/3 Escalation structure; published docs at [OBS Studio Support Docs](https://iyanu-industries.gitbook.io/iyanu-industries-docs).
- **AI deflection bot:** Configured a grounded support assistant over the KB with article citations, clarifying questions, and refusal/escalation guardrails; live Botpress Viber demo at [OBS Support Deflector](https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=cab25aca-0825-4cff-9c56-3ee4f388e12a).
- **Evaluation:** Built a 26-case test set and scored 26/26 behavior accuracy (100%), 16/16 fully grounded in-scope answers, and 9/9 correct escalation/refusal/safety handling (first pass: 22/26 fully passing).

**If space is tight (2 bullets):**
- Built a 15-article OBS Studio support KB and grounded AI deflection bot with citations, clarifying questions, and escalation guardrails; evaluated on a 26-case test set with 26/26 behavior accuracy and 9/9 correct escalation/refusal/safety handling.
- Published public docs and live bot demo: [Docs](https://iyanu-industries.gitbook.io/iyanu-industries-docs) · [Bot demo](https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=cab25aca-0825-4cff-9c56-3ee4f388e12a)

**Skills line to add:** `AI Support Operations, RAG Knowledge Base Design, Prompt Engineering, Evaluation & QA, Escalation Management, Technical Documentation, OBS Studio`

## LaTeX block

See `project-entry.tex`. It uses the `\resumeProjectHeading` and `\resumeItem` commands already defined in the resumes in this repo. Paste it into a tailored resume after the Experience section, then compile and check that the page count stays to one page. Trim to two bullets if needed.

All links in the main bullets are live; no placeholders remain. Add the Loom only after it is recorded.

## When the Loom is recorded

Add the Loom link in these places:

- **README:** replace the "Pending recording" status in the Project links table.
- **3-bullet resume version:** append `; 2-minute walkthrough: <LOOM_URL>` to the Evaluation bullet.
- **2-bullet resume version:** append ` · Walkthrough: <LOOM_URL>` to the links bullet.
- **LaTeX:** follow the comment at the bottom of `project-entry.tex`.
- **LinkedIn:** add the Loom to Featured first, and append ` · Walkthrough: <LOOM_URL>` to the project description.
- **GitHub/LinkedIn:** add the Loom as the first Featured item.

These snippets are intentionally not active until a real Loom URL exists.

## LinkedIn

**Featured section:**
- Add the Loom video first; title it "2-minute demo: OBS Studio AI Support KB & Deflection Bot".
- Add the public docs link and the bot link as additional featured links.
- Add the GitHub repo under Projects or Featured.

**Project description:**

> Built an AI support knowledge base and deflection bot for OBS Studio to practice the work behind scaling support operations: structuring troubleshooting content for retrieval, configuring a grounded AI agent, measuring quality, and escalating safely.
>
> The KB contains 15 articles covering Windows, macOS, and Linux issues across capture, audio, encoding, networking, recording, virtual camera, plugins, and permissions. Each article follows the same structure (Symptom → Likely Cause → Step-by-Step Fix → Verification → Tier 2/3 Escalation) and cites official OBS documentation.
>
> The bot is instructed to answer only from the KB, cite article IDs, ask clarifying questions when a report is vague, and escalate unsupported or risky requests instead of inventing fixes. I evaluated it on a 26-case synthetic test set. After fixing citation and scope gaps found in the first pass, final results were 26/26 behavior-correct, 16/16 fully grounded in-scope answers, 4/4 correct escalations, and 5/5 correct scope/safety refusals (first pass: 22/26 fully passing).
>
> Docs: [OBS Studio Support Docs](https://iyanu-industries.gitbook.io/iyanu-industries-docs) · Demo: [OBS Support Deflector](https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=cab25aca-0825-4cff-9c56-3ee4f388e12a)

## 30-second interview answer

> "I built a 15-article OBS Studio knowledge base and an AI deflection bot to show how I'd scale Tier 1 support without lowering quality. Each article is written for both humans and retrieval: symptom, likely causes, ordered fix, verification, and escalation criteria with the evidence Tier 2 needs. The bot only answers from those articles and cites them. I tested it on 26 cases: in-scope questions, vague questions, unsupported requests, and prompt injection. It got 26/26 behavior-correct after I fixed citation and scope gaps found in the first pass, and the most important result is that it escalated the Windows 7 registry-edit request instead of inventing a fix. I'd use the same loop—structure the content, measure, fix the docs or prompt, re-measure—on a real support queue."

## What not to claim

- Do not write "reduced ticket volume by XX%" unless you deployed it on real tickets and measured the reduction.
- Do not call it "production-ready" or "enterprise-grade." Call it a portfolio project or synthetic evaluation.
- Do not claim "100% accuracy" from a 26-case self-graded test set. Report the counts and the sample size.
- Do not say "built a custom RAG pipeline" if you used a Custom GPT or Botpress. Say "configured a grounded AI bot over a retrieval-ready knowledge base" or "RAG-based support assistant using [platform]."
