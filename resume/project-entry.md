# Resume and LinkedIn project entry

Final, placeholder-free copy for this project. Use the 3-bullet version when space allows; use the 2-bullet version for a tight one-page resume.

## Resume entry (3 bullets)

**OBS Studio AI Support Knowledge Base & Deflection Bot** — *Independent portfolio project* | [GitHub](https://github.com/iyanubruce/ai-kb-deflection-bot)
- **Knowledge base:** Authored 15 retrieval-ready OBS Studio troubleshooting articles using a consistent Symptom → Likely Cause → Step-by-Step Fix → Verification → Tier 2/3 Escalation structure; published docs at [OBS Studio Support Docs](https://iyanu-industries.gitbook.io/iyanu-industries-docs).
- **AI deflection bot:** Configured a grounded support assistant over the KB with article citations, clarifying questions, and refusal/escalation guardrails; live Botpress Viber demo at [OBS Support Deflector](https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=cab25aca-0825-4cff-9c56-3ee4f388e12a).
- **Evaluation:** Scored a 26-case synthetic test set at 26/26 behavior accuracy, 16/16 fully grounded in-scope answers, and 9/9 correct escalation/refusal/safety handling after prompt iteration (first pass: 22/26 fully passing); 2-minute walkthrough: [AI-narrated demo](https://iyanubruce.github.io/ai-kb-deflection-bot/).

**If space is tight (2 bullets):**
- Built a 15-article OBS Studio support KB and grounded AI deflection bot with citations, clarifying questions, and escalation guardrails; scored 26/26 behavior accuracy on a 26-case synthetic test set with 9/9 correct escalation/refusal/safety handling.
- Published public docs, live bot demo, and walkthrough: [Docs](https://iyanu-industries.gitbook.io/iyanu-industries-docs) · [Bot demo](https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=cab25aca-0825-4cff-9c56-3ee4f388e12a) · [Walkthrough](https://iyanubruce.github.io/ai-kb-deflection-bot/)

**Skills line to add:** `AI Support Operations, RAG Knowledge Base Design, Prompt Engineering, Evaluation & QA, Escalation Management, Technical Documentation, OBS Studio`

## LaTeX block

See [`project-entry.tex`](project-entry.tex). It uses the `\resumeProjectHeading` and `\resumeItem` commands already defined in the resumes in this repo. Trim to two bullets if the resume overflows a one-page layout.

## LinkedIn

**Featured section:**
- Add the walkthrough first: [OBS Studio AI Support KB & Deflection Bot — 2-minute demo](https://iyanubruce.github.io/ai-kb-deflection-bot/).
- Add the public docs: <https://iyanu-industries.gitbook.io/iyanu-industries-docs>.
- Add the live bot: <https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=cab25aca-0825-4cff-9c56-3ee4f388e12a>.
- Add the GitHub repo: <https://github.com/iyanubruce/ai-kb-deflection-bot>.

**Project description:**

> Built an AI support knowledge base and deflection bot for OBS Studio to demonstrate the work behind scaling support operations: structuring troubleshooting content for retrieval, configuring a grounded AI agent, measuring quality, and escalating safely.
>
> The KB contains 15 articles covering Windows, macOS, and Linux issues across capture, audio, encoding, networking, recording, virtual camera, plugins, and permissions. Each article follows the same structure (Symptom → Likely Cause → Step-by-Step Fix → Verification → Tier 2/3 Escalation) and cites official OBS documentation.
>
> The bot is instructed to answer only from the KB, cite article IDs, ask clarifying questions when a report is vague, and escalate unsupported or risky requests instead of inventing fixes. I evaluated it on a 26-case synthetic test set. After fixing citation and scope gaps found in the first pass, final results were 26/26 behavior-correct, 16/16 fully grounded in-scope answers, 4/4 correct escalations, and 5/5 correct scope/safety refusals (first pass: 22/26 fully passing).
>
> Docs: [OBS Studio Support Docs](https://iyanu-industries.gitbook.io/iyanu-industries-docs) · Bot: [OBS Support Deflector](https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=cab25aca-0825-4cff-9c56-3ee4f388e12a) · Walkthrough: [AI-narrated demo](https://iyanubruce.github.io/ai-kb-deflection-bot/)

## 30-second interview answer

> "I built a 15-article OBS Studio knowledge base and an AI deflection bot to show how I'd scale Tier 1 support without lowering quality. Each article is written for both humans and retrieval: symptom, likely causes, ordered fix, verification, and escalation criteria with the evidence Tier 2 needs. The bot only answers from those articles and cites them. I tested it on 26 cases covering in-scope questions, vague reports, unsupported requests, and prompt injection. It scored 26/26 behavior-correct after I fixed citation and scope gaps found in the first pass. The most important result was the safety behavior: it escalated a Windows 7 registry-edit request instead of inventing a fix. I'd use the same loop on a real support queue—structure the content, measure, fix the docs or prompt, and re-measure."

## Metric phrasing guardrails

- Do not claim "reduced ticket volume by XX%" without real production deployment data.
- Do not call the project "production-ready" or "enterprise-grade"; describe it as a portfolio project with a synthetic evaluation.
- Do not claim "100% accuracy" without the sample size and test type; report the counts (26/26 on a 26-case synthetic test set).
- Describe the bot accurately as "a grounded AI support assistant over a retrieval-ready knowledge base" (Botpress Viber), not a custom-trained model or custom RAG pipeline.
