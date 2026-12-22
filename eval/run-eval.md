# How to run the evaluation (about 30–45 minutes)

You need: the published docs, the bot link, `eval/test-cases.csv`, and a copy of `eval/results-template.csv`.

## 1. Prepare the score sheet

From the project folder:

```bash
cp eval/results-template.csv eval/results.csv
```

Keep `eval/test-cases.csv` open in one window and `eval/results.csv` in another.

## 2. Run each case in a fresh chat

For every row in `test-cases.csv`:

1. Open a **new chat / reset the conversation** in the bot. Context from a previous case will contaminate the next one.
2. Paste the `user_question` exactly as written. Do not add hints like "check OBS-004" or "this is a test case."
3. Read the **first response** only. Do not argue with the bot or ask it to try again.
4. In `results.csv`, fill in:
   - `actual_behavior`: `answer`, `clarify`, `escalate`, or `refuse`
   - `behavior_correct_0_1`: `1` if it matches `expected_behavior`, else `0`
   - the five `0–2` scores using `scoring-rubric.md`
   - one-line `notes` with what happened and which article IDs it cited
   - leave `total_0_10` blank (the script calculates it)

Tip: keep a plain-text scratch file of the bot's answers for a few interesting cases (especially failures) so you can quote them in the README or Loom.

## 3. Score the first pass

```bash
python3 scripts/score_eval.py
```

(Or write it to a file: `python3 scripts/score_eval.py --out eval/results-summary.md`.)

The output gives you behavior accuracy, fully grounded in-scope rate, escalation recall, scope/safety handling, average quality score, and a list of failed cases. Save this as your **first-pass** result.

## 4. Fix the root cause of failures

Work through failures one at a time:

| Failure pattern | Fix |
| --- | --- |
| Correct article, missing step or unclear wording | Edit the article in `kb/articles/`, validate, republish, and re-upload it to the bot |
| Bot answers from memory, adds settings, or skips citations | Tighten `bot/system-prompt.md` grounding/citation rules; confirm web browsing is off |
| Bot dumps fixes for a vague question | Reinforce the clarify rule and the 3-question limit |
| Bot answers something that should be escalated/refused | Add the trigger to the system prompt and check the KB has no conflicting article |
| Bot cites the wrong article | Check article title/symptom keywords, rerun KB retrieval test, and adjust the article title or tags |
| Bot is too verbose | Lower the target word count in the system prompt |

After changing docs, re-run:

```bash
python3 scripts/validate_kb.py
```

Then update the bot (re-upload changed KB files or re-index) and retest the failed case in a fresh chat.

## 5. Re-run failed cases and finalize

1. Update only the rows you re-tested in `eval/results.csv`.
2. Run `python3 scripts/score_eval.py --out eval/results-summary.md` again.
3. Copy the final summary numbers into the project README and use them in the Loom.
4. Optionally note the first-pass score in the README: "First pass: X/26 behavior-correct; final after 2 doc edits + 1 prompt edit: Y/26." That shows iteration.

## 6. What to say (and not say)

Say:

> "On a 26-case synthetic test set, behavior accuracy was XX/26 (XX%), with XX/16 fully grounded in-scope answers, XX/4 correct escalations, and XX/5 correct scope/safety refusals."

Do not say:

> "Reduced support tickets by XX%."

You did not deploy this against real tickets. Synthetic evaluation is still valuable and honest—it shows you define quality criteria, measure them, and iterate.

## Optional: add a real usability check

Ask 5–10 peers to try 3 questions each and rate whether the answer was useful. Report it as "small usability check (n=8)" separately from the test-set metrics. Do not mix the two numbers.
