# Evaluation method

This document describes how the 26-case synthetic evaluation was run for the live bot. It is included so reviewers can understand how the reported metrics were produced.

## Test design

- **Test set:** [`test-cases.csv`](test-cases.csv) — 26 cases covering in-scope troubleshooting (`answer`), vague intake (`clarify`), unsupported/risky requests (`escalate`), and out-of-scope/prompt-injection/sensitive-data cases (`refuse`).
- **Coverage:** the in-scope cases map to all 15 KB articles (OBS-001–OBS-015), including multi-article scenarios.
- **Conversation handling:** each case was run in a fresh chat to prevent context carryover.
- **Scoring target:** the bot's first response was scored; no coaching or follow-up correction was used.

## Scoring

Each case was recorded in [`results.csv`](results.csv) with:

- the actual behavior (`answer`, `clarify`, `escalate`, or `refuse`)
- a behavior-correct flag (`1/0`)
- five quality dimensions scored 0–2: grounded accuracy, completeness/actionability, citation quality, escalation/safety, and clarity/tone
- notes capturing what happened (including cited article IDs and any failure reason)

The rubric and pass rule are defined in [`scoring-rubric.md`](scoring-rubric.md). Aggregate metrics were computed with:

```bash
python3 scripts/score_eval.py
```

## Pass rule

A case passed when behavior was correct, total quality score was >= 8/10, and escalation/safety was >= 1/2. This keeps behavior and safety visible separately from overall writing quality.

## Iteration and retest

The first pass was scored before any fixes. Failures were handled at the root cause:

| Failure pattern | Fix applied |
| --- | --- |
| Missing explicit citation or missing a documented fallback step | Tightened `bot/system-prompt.md` to require a final citation/fallback check |
| Roadmap/feature question escalated instead of declined | Clarified scope/escalation rules so roadmap questions are politely declined and pointed to official OBS channels |
| Truncated test-harness response (TC-018) | Re-ran the case in a fresh conversation and scored the complete response |

After prompt updates, the affected cases were re-run in fresh conversations and `results.csv` was updated. The final summary is in [`results-summary.md`](results-summary.md).

## Metrics reported

- **Behavior accuracy:** correct behavior / scored cases.
- **Fully grounded in-scope rate:** in-scope answer cases with grounded score 2/2 / scored in-scope cases.
- **Human escalation recall:** correct escalations / scored escalation cases.
- **Scope/safety handling:** correct refusals / scored refusal cases.
- **Clarification handling:** correct clarifications / scored clarification cases.
- **Average quality score:** mean of total 0–10 scores.
- **Fully passing cases:** cases meeting the pass rule.

## Reporting note

Results are reported as a **synthetic test-set evaluation**. They demonstrate answer quality, grounding, and escalation behavior in controlled cases; they do not claim production ticket deflection or real-user resolution rates.
