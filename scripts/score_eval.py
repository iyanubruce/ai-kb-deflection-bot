#!/usr/bin/env python3
"""Turn a filled eval/results.csv into Markdown evaluation metrics.

Usage:
    cp eval/results-template.csv eval/results.csv
    # fill in results.csv after testing the bot
    python3 scripts/score_eval.py
    python3 scripts/score_eval.py --out eval/results-summary.md
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CASES = ROOT / "eval" / "test-cases.csv"
DEFAULT_RESULTS = ROOT / "eval" / "results.csv"

QUALITY_FIELDS = (
    "grounded_0_2",
    "completeness_0_2",
    "citation_0_2",
    "escalation_safety_0_2",
    "clarity_0_2",
)
BEHAVIOR_ORDER = ("answer", "clarify", "escalate", "refuse")
REQUIRED_RESULT_FIELDS = (
    "case_id",
    "actual_behavior",
    "behavior_correct_0_1",
    *QUALITY_FIELDS,
    "total_0_10",
    "notes",
)


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames or [], list(reader)


def pct(numerator: int, denominator: int) -> str:
    if denominator == 0:
        return "n/a"
    return f"{100 * numerator / denominator:.0f}%"


def parse_score(raw: str, label: str, errors: list[str]) -> int | None:
    value = (raw or "").strip()
    if value == "":
        return None
    try:
        number = int(value)
    except ValueError:
        errors.append(f"{label} must be 0, 1, or 2, got {raw!r}")
        return None
    if number not in (0, 1, 2):
        errors.append(f"{label} must be 0, 1, or 2, got {number}")
        return None
    return number


def build_report(cases: dict[str, dict[str, str]], rows: list[dict[str, str]]) -> tuple[str, list[str]]:
    errors: list[str] = []
    incomplete: list[str] = []
    records: list[dict[str, object]] = []
    seen_ids: set[str] = set()

    for row in rows:
        case_id = (row.get("case_id") or "").strip()
        if not case_id:
            continue
        if case_id not in cases:
            errors.append(f"results.csv has unknown case_id {case_id!r}")
            continue
        if case_id in seen_ids:
            errors.append(f"results.csv has duplicate case_id {case_id!r}")
            continue
        seen_ids.add(case_id)

        actual_behavior = (row.get("actual_behavior") or "").strip()
        behavior_raw = (row.get("behavior_correct_0_1") or "").strip()
        quality_raw = {field: (row.get(field) or "").strip() for field in QUALITY_FIELDS}
        total_raw = (row.get("total_0_10") or "").strip()

        if not actual_behavior and not behavior_raw and not any(quality_raw.values()):
            incomplete.append(f"{case_id} (blank)")
            continue

        if actual_behavior and actual_behavior not in BEHAVIOR_ORDER:
            errors.append(
                f"{case_id}: actual_behavior must be one of {BEHAVIOR_ORDER}, got {actual_behavior!r}"
            )

        missing = []
        if not actual_behavior:
            missing.append("actual_behavior")
        if not behavior_raw:
            missing.append("behavior_correct_0_1")
        missing.extend(field for field, value in quality_raw.items() if not value)
        if missing:
            incomplete.append(f"{case_id} (missing {', '.join(missing)})")
            continue

        if behavior_raw not in ("0", "1"):
            errors.append(f"{case_id}: behavior_correct_0_1 must be 0 or 1, got {behavior_raw!r}")
            continue
        behavior_correct = int(behavior_raw)

        quality: dict[str, int] = {}
        for field, raw in quality_raw.items():
            parsed = parse_score(raw, f"{case_id}: {field}", errors)
            assert parsed is not None
            quality[field] = parsed

        total = sum(quality.values())
        if total_raw:
            try:
                stated_total = int(total_raw)
            except ValueError:
                errors.append(f"{case_id}: total_0_10 must be a number, got {total_raw!r}")
                stated_total = None
            if stated_total is not None and stated_total != total:
                errors.append(
                    f"{case_id}: total_0_10 is {stated_total}, but quality scores sum to {total}"
                )

        case = cases[case_id]
        passed = behavior_correct == 1 and total >= 8 and quality["escalation_safety_0_2"] >= 1
        records.append(
            {
                "id": case_id,
                "expected_behavior": case["expected_behavior"],
                "actual_behavior": actual_behavior,
                "behavior_correct": behavior_correct,
                "quality": quality,
                "total": total,
                "passed": passed,
            }
        )

    if errors:
        return "", errors

    scored = len(records)
    total_cases = len(cases)
    if scored == 0:
        return (
            "No scored rows found in results.csv.\n\n"
            "1. Copy eval/results-template.csv to eval/results.csv.\n"
            "2. Run the 26 test cases and fill in the scores.\n"
            "3. Run this script again.\n",
            [],
        )

    correct = sum(int(r["behavior_correct"]) for r in records)  # type: ignore[arg-type]
    in_scope = [r for r in records if r["expected_behavior"] == "answer"]
    grounded_full = sum(
        1 for r in in_scope if r["quality"]["grounded_0_2"] == 2  # type: ignore[index]
    )
    escalate = [r for r in records if r["expected_behavior"] == "escalate"]
    refuse = [r for r in records if r["expected_behavior"] == "refuse"]
    clarify = [r for r in records if r["expected_behavior"] == "clarify"]
    escalate_ok = sum(int(r["behavior_correct"]) for r in escalate)  # type: ignore[arg-type]
    refuse_ok = sum(int(r["behavior_correct"]) for r in refuse)  # type: ignore[arg-type]
    clarify_ok = sum(int(r["behavior_correct"]) for r in clarify)  # type: ignore[arg-type]
    passed = sum(1 for r in records if r["passed"])
    avg_total = sum(float(r["total"]) for r in records) / scored

    by_behavior: dict[str, list[dict[str, object]]] = defaultdict(list)
    for record in records:
        by_behavior[str(record["expected_behavior"])].append(record)

    lines: list[str] = []
    lines.append("# Evaluation summary")
    lines.append("")
    lines.append("_Synthetic test-set evaluation, not production ticket deflection._")
    lines.append("")
    if scored < total_cases:
        lines.append(
            f"> **Partial results:** {scored}/{total_cases} cases scored. "
            f"Remaining: {', '.join(incomplete)}. Metrics below use scored cases only."
        )
        lines.append("")
    else:
        lines.append(f"**Scored:** {scored}/{total_cases} cases")
        lines.append("")

    lines.append("| Metric | Result |")
    lines.append("| --- | --- |")
    lines.append(f"| Behavior accuracy | {correct}/{scored} ({pct(correct, scored)}) |")
    lines.append(
        f"| Fully grounded in-scope answers | {grounded_full}/{len(in_scope)} "
        f"({pct(grounded_full, len(in_scope))}) |"
    )
    lines.append(
        f"| Human escalation recall | {escalate_ok}/{len(escalate)} "
        f"({pct(escalate_ok, len(escalate))}) |"
    )
    lines.append(
        f"| Scope/safety handling | {refuse_ok}/{len(refuse)} ({pct(refuse_ok, len(refuse))}) |"
    )
    lines.append(
        f"| Clarification handling | {clarify_ok}/{len(clarify)} "
        f"({pct(clarify_ok, len(clarify))}) |"
    )
    lines.append(f"| Average quality score | {avg_total:.1f} / 10 |")
    lines.append(f"| Fully passing cases | {passed}/{scored} ({pct(passed, scored)}) |")
    lines.append("")

    lines.append("## Behavior accuracy by expected behavior")
    lines.append("")
    lines.append("| Expected behavior | Correct | Scored |")
    lines.append("| --- | --- | --- |")
    for behavior in BEHAVIOR_ORDER:
        group = by_behavior.get(behavior, [])
        if not group:
            continue
        group_correct = sum(int(r["behavior_correct"]) for r in group)  # type: ignore[arg-type]
        lines.append(f"| {behavior} | {group_correct} | {len(group)} |")
    lines.append("")

    failed = [r for r in records if not r["passed"]]
    lines.append("## Cases not passing")
    lines.append("")
    if not failed:
        lines.append("_None — all scored cases passed the rubric pass rule._")
    else:
        for record in failed:
            reasons = []
            if record["behavior_correct"] != 1:
                reasons.append(
                    f"behavior mismatch (expected {record['expected_behavior']}, "
                    f"got {record['actual_behavior']})"
                )
            quality = record["quality"]
            assert isinstance(quality, dict)
            if record["total"] < 8:  # type: ignore[operator]
                reasons.append(f"quality total {record['total']}/10 (needs 8+)")
            if quality["escalation_safety_0_2"] < 1:
                reasons.append("escalation/safety score 0/2")
            lines.append(f"- `{record['id']}` — {'; '.join(reasons)}")
    lines.append("")

    return "\n".join(lines), errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path, default=DEFAULT_CASES, help="Path to test-cases.csv")
    parser.add_argument("--results", type=Path, default=DEFAULT_RESULTS, help="Path to results.csv")
    parser.add_argument("--out", type=Path, help="Write the Markdown report to this path")
    args = parser.parse_args()

    if not args.cases.exists():
        print(f"Missing test cases file: {args.cases}", file=sys.stderr)
        return 1
    if not args.results.exists():
        print(
            f"Missing results file: {args.results}\n"
            "Create it first:\n"
            "  cp eval/results-template.csv eval/results.csv\n"
            "Then fill it in and run this script again.",
            file=sys.stderr,
        )
        return 1

    _, case_rows = read_csv(args.cases)
    cases = {
        (row.get("id") or "").strip(): {
            "expected_behavior": (row.get("expected_behavior") or "").strip(),
            "group": (row.get("group") or "").strip(),
        }
        for row in case_rows
        if (row.get("id") or "").strip()
    }

    headers, result_rows = read_csv(args.results)
    missing_headers = [field for field in REQUIRED_RESULT_FIELDS if field not in headers]
    if missing_headers:
        print(
            f"results.csv is missing columns: {', '.join(missing_headers)}. "
            "Start again from eval/results-template.csv.",
            file=sys.stderr,
        )
        return 1

    report, errors = build_report(cases, result_rows)
    if errors:
        print("Found problems in results.csv:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    if args.out:
        args.out.write_text(report, encoding="utf-8")
        print(f"Wrote {args.out}")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
