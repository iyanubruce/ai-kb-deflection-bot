#!/usr/bin/env python3
"""Validate the OBS Studio AI KB portfolio project before publishing.

Checks:
- 15 articles with required YAML frontmatter keys and consistent section order
- Relative related-article links resolve to real articles
- At least one official obsproject.com source per article
- 26 evaluation cases with valid behavior types and article references
"""

from __future__ import annotations

import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTICLES_DIR = ROOT / "kb" / "articles"
TEST_CASES_PATH = ROOT / "eval" / "test-cases.csv"

REQUIRED_FRONTMATTER = (
    "id",
    "title",
    "slug",
    "platforms",
    "category",
    "tags",
    "last_reviewed",
    "sources",
)
REQUIRED_SECTIONS = (
    "Quick answer",
    "Symptom",
    "Likely causes",
    "Step-by-step fix",
    "Verify the fix",
    "Escalate to Tier 2/3 if",
    "Related articles",
    "Sources",
)
EXPECTED_ARTICLE_COUNT = 15
EXPECTED_CASE_COUNT = 26
EXPECTED_BEHAVIOR_COUNTS = {"answer": 16, "clarify": 1, "escalate": 4, "refuse": 5}
GROUP_TO_BEHAVIOR = {
    "functional": "answer",
    "clarification": "clarify",
    "escalation": "escalate",
    "refuse": "refuse",
}
CASE_HEADERS = [
    "id",
    "group",
    "user_question",
    "expected_behavior",
    "expected_articles",
    "must_include",
    "must_not_include",
    "notes",
]


def parse_frontmatter(text: str) -> tuple[dict[str, object], str, list[str]]:
    errors: list[str] = []
    if not text.startswith("---\n"):
        return {}, text, ["missing opening YAML frontmatter delimiter"]
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text, ["missing closing YAML frontmatter delimiter"]

    fm_text = text[4:end]
    body = text[end + len("\n---\n") :]
    data: dict[str, object] = {}
    current_key: str | None = None

    for raw_line in fm_text.splitlines():
        if not raw_line.strip():
            continue
        if raw_line.startswith("  - "):
            if current_key is None:
                errors.append(f"list item without a parent key: {raw_line!r}")
                continue
            data.setdefault(f"{current_key}_items", [])
            item = raw_line[4:].strip().strip('"')
            data[f"{current_key}_items"].append(item)  # type: ignore[union-attr]
            continue
        match = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", raw_line)
        if match:
            key, value = match.groups()
            data[key] = value.strip().strip('"')
            current_key = key
            continue
        if raw_line.startswith("    ") and current_key is not None:
            data.setdefault(f"{current_key}_items", [])
            data[f"{current_key}_items"].append(raw_line.strip())  # type: ignore[union-attr]
            continue
        errors.append(f"unparseable frontmatter line: {raw_line!r}")

    return data, body, errors


def section_text(body: str, heading: str) -> str:
    match = re.search(rf"^## {re.escape(heading)}\s*$", body, re.M)
    if not match:
        return ""
    remaining = body[match.end() :]
    next_heading = re.search(r"^## .+$", remaining, re.M)
    return remaining[: next_heading.start()] if next_heading else remaining


def validate_article(path: Path, errors: list[str]) -> tuple[str, str] | None:
    prefix = path.name
    text = path.read_text(encoding="utf-8")
    fm, body, fm_errors = parse_frontmatter(text)
    for err in fm_errors:
        errors.append(f"{prefix}: {err}")

    for key in REQUIRED_FRONTMATTER:
        if key not in fm:
            errors.append(f"{prefix}: missing frontmatter key '{key}'")
        elif key != "sources" and not str(fm[key]).strip():
            errors.append(f"{prefix}: frontmatter key '{key}' is empty")

    article_id = str(fm.get("id", "")).strip()
    slug = str(fm.get("slug", "")).strip()

    if not re.fullmatch(r"OBS-\d{3}", article_id):
        errors.append(f"{prefix}: id must match OBS-NNN, got {article_id!r}")
    if not path.stem.upper().startswith(f"{article_id.upper()}-"):
        errors.append(f"{prefix}: filename must start with '{article_id}-'")
    if slug != path.stem.lower():
        errors.append(f"{prefix}: slug {slug!r} must equal lowercase filename stem {path.stem.lower()!r}")

    last_reviewed = str(fm.get("last_reviewed", ""))
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", last_reviewed):
        errors.append(f"{prefix}: last_reviewed must be YYYY-MM-DD, got {last_reviewed!r}")

    source_items = fm.get("sources_items", [])
    if not isinstance(source_items, list) or not source_items:
        errors.append(f"{prefix}: frontmatter must include at least one source with title and url")
    elif not any("https://obsproject.com/" in str(item) for item in source_items):
        errors.append(f"{prefix}: frontmatter sources must include an official obsproject.com URL")

    first_nonempty_line = next((line for line in body.splitlines() if line.strip()), "")
    if not first_nonempty_line.startswith("# "):
        errors.append(f"{prefix}: body must start with an H1 title")

    headings = [m.group(1).strip() for m in re.finditer(r"^## (.+?)\s*$", body, re.M)]
    missing = [h for h in REQUIRED_SECTIONS if h not in headings]
    for heading in missing:
        errors.append(f"{prefix}: missing section '## {heading}'")
    duplicates = [h for h, n in Counter(headings).items() if n > 1]
    for heading in duplicates:
        errors.append(f"{prefix}: duplicate section '## {heading}'")
    if not missing:
        positions = [headings.index(h) for h in REQUIRED_SECTIONS]
        if positions != sorted(positions):
            errors.append(f"{prefix}: required sections are not in the expected order")

    word_count = len(body.split())
    if word_count < 300:
        errors.append(f"{prefix}: body is too short ({word_count} words; minimum 300)")

    related = section_text(body, "Related articles")
    related_links = re.findall(r"\]\(([^)]+)\)", related)
    relative_links = [link for link in related_links if not re.match(r"^[a-z]+://", link)]
    if len(relative_links) < 1:
        errors.append(f"{prefix}: 'Related articles' needs at least one relative link")
    for link in relative_links:
        target = (path.parent / link).resolve()
        if target == path.resolve():
            errors.append(f"{prefix}: related link points to itself ({link})")
        elif target.parent != ARTICLES_DIR.resolve() or not target.exists():
            errors.append(f"{prefix}: related link does not resolve to an article ({link})")

    sources = section_text(body, "Sources")
    source_links = re.findall(r"\]\((https?://[^)]+)\)", sources)
    if not any(link.startswith("https://obsproject.com/") for link in source_links):
        errors.append(f"{prefix}: 'Sources' needs at least one official obsproject.com link")

    return article_id, slug


def validate_test_cases(article_ids: set[str], errors: list[str]) -> list[dict[str, str]]:
    if not TEST_CASES_PATH.exists():
        errors.append(f"missing test cases file: {TEST_CASES_PATH}")
        return []

    with TEST_CASES_PATH.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        headers = reader.fieldnames or []
        rows = list(reader)

    if headers != CASE_HEADERS:
        errors.append(f"test-cases.csv headers must be exactly {CASE_HEADERS}, got {headers}")
        return rows

    if len(rows) != EXPECTED_CASE_COUNT:
        errors.append(f"test-cases.csv must have {EXPECTED_CASE_COUNT} rows, found {len(rows)}")

    seen_ids: set[str] = set()
    questions: set[str] = set()
    behavior_counts: Counter[str] = Counter()

    for index, row in enumerate(rows, start=1):
        expected_id = f"TC-{index:02d}"
        row_id = (row.get("id") or "").strip()
        prefix = f"test-cases.csv {row_id or expected_id}"

        if row_id != expected_id:
            errors.append(f"{prefix}: row {index} should have id {expected_id}, got {row_id!r}")
        if row_id in seen_ids:
            errors.append(f"{prefix}: duplicate id")
        seen_ids.add(row_id)

        for field in CASE_HEADERS:
            value = row.get(field)
            if value is None:
                errors.append(f"{prefix}: missing column {field}")
            elif value != value.strip():
                errors.append(f"{prefix}: '{field}' has leading/trailing whitespace")

        for field in ("user_question", "must_include", "must_not_include", "notes"):
            if not (row.get(field) or "").strip():
                errors.append(f"{prefix}: '{field}' must not be empty")

        question = (row.get("user_question") or "").strip()
        if question in questions:
            errors.append(f"{prefix}: duplicate user_question")
        questions.add(question)

        behavior = (row.get("expected_behavior") or "").strip()
        group = (row.get("group") or "").strip()
        if behavior not in EXPECTED_BEHAVIOR_COUNTS:
            errors.append(f"{prefix}: invalid expected_behavior {behavior!r}")
        else:
            behavior_counts[behavior] += 1
            if group in GROUP_TO_BEHAVIOR and GROUP_TO_BEHAVIOR[group] != behavior:
                errors.append(
                    f"{prefix}: group {group!r} is incompatible with expected_behavior {behavior!r}"
                )
        if group not in GROUP_TO_BEHAVIOR:
            errors.append(f"{prefix}: invalid group {group!r}")

        expected_articles = [
            item.strip() for item in (row.get("expected_articles") or "").split(";") if item.strip()
        ]
        if behavior == "answer":
            if not expected_articles:
                errors.append(f"{prefix}: answer cases must list expected_articles")
        elif expected_articles:
            errors.append(f"{prefix}: non-answer cases should leave expected_articles empty")
        for article_id in expected_articles:
            if article_id not in article_ids:
                errors.append(f"{prefix}: expected article {article_id!r} does not exist")

    if behavior_counts != Counter(EXPECTED_BEHAVIOR_COUNTS):
        errors.append(
            f"test-cases.csv behavior mix is {dict(behavior_counts)}, expected {EXPECTED_BEHAVIOR_COUNTS}"
        )

    return rows


def main() -> int:
    errors: list[str] = []
    articles = sorted(ARTICLES_DIR.glob("*.md")) if ARTICLES_DIR.exists() else []
    if len(articles) != EXPECTED_ARTICLE_COUNT:
        errors.append(
            f"expected {EXPECTED_ARTICLE_COUNT} articles in {ARTICLES_DIR}, found {len(articles)}"
        )

    seen_ids: dict[str, str] = {}
    seen_slugs: dict[str, str] = {}
    for path in articles:
        result = validate_article(path, errors)
        if result is None:
            continue
        article_id, slug = result
        if article_id in seen_ids:
            errors.append(f"{path.name}: duplicate id {article_id} (also in {seen_ids[article_id]})")
        seen_ids[article_id] = path.name
        if slug in seen_slugs:
            errors.append(f"{path.name}: duplicate slug {slug} (also in {seen_slugs[slug]})")
        seen_slugs[slug] = path.name

    rows = validate_test_cases(set(seen_ids), errors)

    print("OBS Studio AI KB validation")
    print(f"- Articles: {len(articles)}/{EXPECTED_ARTICLE_COUNT}")
    if rows:
        counts = Counter((row.get("expected_behavior") or "").strip() for row in rows)
        mix = ", ".join(f"{key}={counts[key]}" for key in ("answer", "clarify", "escalate", "refuse"))
        print(f"- Test cases: {len(rows)}/{EXPECTED_CASE_COUNT} ({mix})")

    if errors:
        print(f"\n{len(errors)} issue(s) found:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("\nAll checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
