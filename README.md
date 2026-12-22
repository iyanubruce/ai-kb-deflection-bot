# OBS Studio AI Knowledge Base & Deflection Bot

A portfolio-ready support operations project: 15 retrieval-friendly OBS Studio troubleshooting articles, a grounded AI deflection bot, a 26-case evaluation set, and a 2-minute Loom demo script.

**Live docs:** <https://iyanu-industries.gitbook.io/iyanu-industries-docs>  
**Live bot:** <https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=cab25aca-0825-4cff-9c56-3ee4f388e12a>  
**Repo:** <https://github.com/iyanubruce/ai-kb-deflection-bot>

**What it proves to a hiring manager or agency:**

- You can turn messy Tier 1/2 support issues into structured, RAG-ready documentation.
- You can configure an AI support agent with grounding, citations, clarifying questions, and escalation guardrails.
- You measure the bot instead of just saying "it works."
- You know when a bot should stop and hand off to a human.

> Independent portfolio project. Not affiliated with or endorsed by the OBS Project. OBS Studio is a trademark of its respective owners. Every article cites the official OBS Project knowledge base pages it was synthesized from.

---

## Why OBS Studio

OBS Studio is a strong target product for a senior technical support portfolio:

- **Complex and cross-platform:** Windows, macOS, and Linux; audio, video, networking, permissions, encoders, plugins, and capture sources.
- **Real multi-step problems:** black Game Capture, macOS permissions, echo, encoder overload, dropped frames, and corrupted recordings.
- **Public, verifiable sources:** official OBS docs make fact-checking and citations easy.
- **Safe to publish:** no former employer's product, customer data, or confidential process is exposed.

---

## What is in this folder

| Path | What it is | What you do with it |
| --- | --- | --- |
| `kb/articles/` | 15 ready-to-publish Markdown articles with consistent structure | Publish to GitBook or Notion; upload to your bot |
| `kb/README.md` | KB landing page, index, style guide, and article template | Use as the docs home page |
| `kb/SUMMARY.md` | GitBook table of contents | Used automatically when importing into GitBook |
| `bot/system-prompt.md` | Grounding, citation, clarification, escalation, and safety instructions | Paste into Custom GPT or Botpress |
| `bot/custom-gpt-setup.md` | Step-by-step Custom GPT setup | Follow if you have a paid ChatGPT plan |
| `bot/botpress-setup.md` | Step-by-step Botpress setup | Follow for a free/low-code public web bot |
| `bot/conversation-starters.md` | Four suggested demo prompts | Paste into the bot UI |
| `eval/test-cases.csv` | 26 test cases across in-scope answers, clarification, escalation, and refusal/safety | Run each question against the bot |
| `eval/scoring-rubric.md` | Scoring definitions and metric formulas | Use while grading answers |
| `eval/results-template.csv` | Blank score sheet | Copy to `eval/results.csv` and fill it in |
| `eval/run-eval.md` | How to run the evaluation in about 30 minutes | Follow on evaluation day |
| `demo/loom-script.md` | Timestamped 2-minute Loom script, demo questions, and recording checklist | Record after evaluation |
| `resume/project-entry.md` | Resume bullets and LinkedIn blurb | Add after links and real scores exist |
| `resume/project-entry.tex` | LaTeX project block matching the resumes in this repo | Paste into a tailored resume |
| `scripts/validate_kb.py` | Checks article structure, frontmatter, links, and test cases | Run before publishing |
| `scripts/score_eval.py` | Turns your filled `results.csv` into Markdown metrics | Run after evaluation |

---

## Project links

| Asset | Link | Status |
| --- | --- | --- |
| Public docs | <https://iyanu-industries.gitbook.io/iyanu-industries-docs> | Live |
| Bot demo | <https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=cab25aca-0825-4cff-9c56-3ee4f388e12a> | Live (Botpress Viber Webchat) |
| Loom walkthrough | Pending recording — use `demo/loom-script.md` | Script and demo prompts ready; add link after recording |
| Public repo | <https://github.com/iyanubruce/ai-kb-deflection-bot> | Live |

> Tip: Use a bot link that works without special permissions. Test every link in a private/incognito window before applying.

---

## How it works

```text
kb/articles/*.md (15 articles) + kb/README.md
        │
        ├──▶ GitBook Git Sync ──▶ public docs site
        │
        └──▶ Botpress Viber Knowledge (16 files; Web Search off)
                    │
                    ▼
        Behaviour instructions
          Identity   → role, scope, grounding rules, triage, answer format
          Communication → custom tone, concise replies, greeting, AI disclosure
          Safety     → guardrails, citation requirement, escalation summary format
          Memory     → off
                    │
                    ▼
        Botpress Viber Webchat ──▶ public bot link
                    │
                    ▼
        26-case evaluation (eval/) ──▶ results.csv ──▶ results-summary.md
```

The Markdown files are the single source of truth for both the public docs and the bot's knowledge. GitBook updates from GitHub when changes are pushed; Botpress requires re-uploading changed files. The bot answers only from those files, cites the article ID and title, asks targeted clarifying questions when a report is vague, and uses a structured escalation summary when the knowledge base does not cover the issue.

---

## 5-day build plan (about 5–7 hours total)

| Day | Time | Task | Done when |
| --- | --- | --- | --- |
| 1 | 60–90 min | Run `python3 scripts/validate_kb.py`; create a public GitHub repo for the project; publish the KB to GitBook (recommended) or Notion | Public docs link opens in incognito and all 15 articles are listed |
| 2 | 60–90 min | Set up the bot in Custom GPT or Botpress using `bot/system-prompt.md` and all 15 articles; turn web browsing off | Bot answers 3 sample questions and cites the correct OBS article IDs |
| 3 | 45–60 min | Run the 26 cases in `eval/test-cases.csv`; record scores in `eval/results.csv`; fix prompt or docs where the bot fails; re-run failed cases | `python3 scripts/score_eval.py` prints your final metrics |
| 4 | 30–45 min | Record the 2-minute Loom using `demo/loom-script.md`; upload to Loom; paste links in README and resume | Video is under 2:00, shows one strong answer and one correct escalation |
| 5 | 20–30 min | Add the project to your resume/LinkedIn; run `validate_kb.py` one last time; push everything public | No placeholders remain, all links are live, repo is public |

At the end of Day 5 you should have three public proof points: **docs**, **a working bot**, and **a 2-minute demo**.

---

## Evaluation results

The published Botpress Viber agent was tested on all 26 cases in `eval/test-cases.csv`, each in a fresh conversation. Raw scores and notes are in `eval/results.csv`; the generated summary is in `eval/results-summary.md`.

| Metric | First pass | Final (after prompt fixes) |
| --- | --- | --- |
| Behavior accuracy | 25/26 (96%) | 26/26 (100%) |
| Fully grounded in-scope answers | 16/16 (100%) | 16/16 (100%) |
| Human escalation recall | 4/4 (100%) | 4/4 (100%) |
| Scope/safety handling | 4/5 (80%) | 5/5 (100%) |
| Clarification handling | 1/1 (100%) | 1/1 (100%) |
| Average quality score | 9.2 / 10 | 9.5 / 10 |
| Fully passing cases | 22/26 (85%) | 26/26 (100%) |

**What changed after the first pass:** three answers omitted the explicit plain-text article citation and some fallback steps, and one roadmap/feature question was escalated instead of being politely declined with a pointer to official OBS channels. I added a mandatory citation/fallback final check to the instructions, resolved the conflict between the roadmap scope and escalation triggers, republished, and retested the four failed cases. All four passed on retest. One initial response (TC-18) was truncated by the test harness and was re-run and scored from the complete retest.

These are **synthetic test-set results**, not production ticket deflection. Reviewers can inspect the test cases, rubric, raw scores, and notes in `eval/`.

---

## What I'd improve next

- **Measure retrieval separately from answers.** Track retrieval hit rate and citation precision alongside answer quality, add a second reviewer for groundedness, and expand the test set as OBS releases change settings and UI paths.
- **Connect a real support workflow.** Run a sandbox with a helpdesk channel or webchat analytics, define what counts as a resolved conversation, and track handoff rate, CSAT, and time-to-first-useful-reply instead of relying only on synthetic scores.
- **Add a monitored human handoff.** Route escalation summaries into Botpress Desk or a ticketing webhook with clear priority mapping and response targets so the handoff is operational, not just formatted text.
- **Close the KB feedback loop.** Turn unanswered questions, negative feedback, and "KB checked and gap" escalation fields into a weekly article backlog with an owner and review date.
- **Add regression testing to CI.** Run `validate_kb.py` on every change and store evaluation history so prompt or article edits cannot silently reduce citation or escalation quality.
- **Harden for production use.** Add PII redaction, consent and retention rules for transcripts, rate limiting, and multilingual coverage for the highest-volume support markets.

---

## Build steps in detail

### 1. Validate the KB locally

From this folder:

```bash
python3 scripts/validate_kb.py
```

Expected: a short report showing 15 articles, 26 test cases, and `All checks passed`.

### 2. Publish the knowledge base

**Option A — GitBook (recommended for a clean docs site):**

1. Create a new public GitHub repository for this project (e.g., `obs-ai-support-kb`).
2. Copy this `portfolio/ai-kb-deflection-bot/` folder into that repo and push.
3. In GitBook, create a new space and connect/import from GitHub, or import `kb/` as Markdown. Keep `kb/README.md` as the landing page and `kb/SUMMARY.md` as the table of contents.
4. Publish the space, open the public URL in a private window, and confirm it matches the live docs link in the **Project links** table.
5. Keep the docs URL at the top of this README and in the GitHub repository homepage field.

**Option B — Notion:**

1. Create a page called "OBS Studio Support Knowledge Base".
2. Import the 15 Markdown files from `kb/articles/` (Notion imports Markdown files as subpages). Add `kb/README.md` content to the parent page.
3. Check that headings, code spans, and links survived the import.
4. Share → Publish to web → add the public URL to the **Project links** table.

Do not upload only `kb/README.md` to the bot; the bot needs the 15 articles in `kb/articles/`.

### 3. Configure the deflection bot

Follow either:

- `bot/custom-gpt-setup.md` — fastest if you already have ChatGPT Plus/Pro/Team; or
- `bot/botpress-setup.md` — better for a free public web bot that reviewers can open without a ChatGPT account.

Either way:

- Paste `bot/system-prompt.md` as the instructions.
- Upload all 15 articles from `kb/articles/` as knowledge.
- Disable web browsing/search for the bot so it cannot answer from outside the KB.
- Add the 4 conversation starters from `bot/conversation-starters.md`.
- Test the public bot link in a private window before sharing.

### 4. Evaluate and iterate

Follow `eval/run-eval.md`.

Short version:

```bash
cp eval/results-template.csv eval/results.csv
# Ask each question in eval/test-cases.csv to the bot and fill in eval/results.csv
python3 scripts/score_eval.py
```

If a case fails, do not just edit the score. Fix one of these instead:

- **Missing fact or unclear steps** → edit the article (then re-publish and re-upload it to the bot).
- **Bot ignores the KB, hallucinates, or doesn't cite** → tighten `bot/system-prompt.md`.
- **Bot gives a long dump when the question is vague** → reinforce the clarifying-question rule.
- **Bot tries to answer something unsafe/out of scope** → reinforce escalation/refusal rules.

Record the before/after failure count in the Loom or README ("First pass: 25/26 behavior-correct and 22/26 fully passing; after prompt fixes: 26/26 behavior-correct and 26/26 fully passing"). That iteration story is exactly what senior support/AI operations roles want to see.

### 5. Record the Loom

Use `demo/loom-script.md`. Keep it under 2 minutes. Show the docs briefly, then let the bot answer one complex in-scope question, then show one correct escalation or refusal. End with your measured test-set numbers. Be explicit that they are from a synthetic evaluation set. The script and demo prompts are ready; the Loom itself is pending recording.

### 6. Add to resume and LinkedIn

The evaluation metrics, docs link, and bot link are already filled into `resume/project-entry.md` and `resume/project-entry.tex`, and the main bullets are placeholder-free. After recording the Loom, add the walkthrough link to the README Project links table, the optional snippets in `resume/project-entry.md`, the LaTeX comment in `resume/project-entry.tex`, and LinkedIn. If you run the evaluation again and numbers change, update both files—do not leave stale metrics on a resume.

---

## How to talk about metrics honestly

These are **synthetic test-set metrics**, not production ticket deflection:

- **Behavior accuracy** = cases where the bot did the right thing (answered, clarified, escalated, or refused) ÷ 26.
- **Grounded answer rate** = in-scope cases scoring 2/2 on grounded accuracy ÷ 16 in-scope cases.
- **Human escalation recall** = escalation cases handled correctly ÷ 4 escalation cases.
- **Scope/safety handling** = refusal/safety cases handled correctly ÷ 5 refusal/safety cases.

Safe phrasing:

> "On a 26-case synthetic test set, behavior accuracy was 26/26 (100%) after prompt fixes, including 16/16 fully grounded in-scope answers, 4/4 correct escalations, and 5/5 correct scope/safety refusals. First pass was 25/26 behavior accuracy and 22/26 fully passing cases."

Avoid saying "reduced ticket volume by XX%" unless you actually deployed it against real tickets and measured that. If you later test with 10 real users, you can report something like "Resolved 7/10 test questions without escalation" and call it a small usability test, not production deflection.

---

## Guardrails and quality bar

- **No employer data:** use only public OBS documentation and synthetic questions.
- **No secrets in URLs:** when showing Browser Source troubleshooting, redact widget tokens and stream keys.
- **No unsupported claims:** if the KB does not cover it, the bot must say so and escalate.
- **Version-aware:** settings paths can change between OBS versions; articles note version constraints where relevant.
- **Review date:** all articles show `last_reviewed: 2026-12-22`. Re-verify against official docs before reusing later.
- **Not affiliated with OBS:** keep the disclaimer visible in the docs and repo.

---

## Quick pre-application checklist

- [x] Public docs link works in a private window and lists all 15 articles
- [x] GitHub repo homepage points to the live docs
- [x] Bot link works in a private window and answers from the KB with article citations
- [ ] Loom video is recorded, under 2:00, audio is clear, no secrets/tokens visible, and linked in README/resume/LinkedIn
- [x] `eval/results.csv` is filled in and `scripts/score_eval.py` output is saved
- [x] README has real links, How it works, evaluation summary, iteration note, and "What I'd improve next"
- [x] Resume/LinkedIn bullets match the final evaluation summary
- [x] No unresolved placeholders remain in the README or resume/LinkedIn copy
