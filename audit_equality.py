"""Validate the existing Forage equality workbook without modifying it."""
from __future__ import annotations

import argparse
from collections import Counter
import json
from numbers import Real
from pathlib import Path

from openpyxl import load_workbook

FIELDS = ("Factory", "Job Role", "Equality Score", "Equality class")


def classify(score: Real) -> str:
    if (not isinstance(score, Real) or isinstance(score, bool)
            or not -100 <= score <= 100 or int(score) != score):
        raise ValueError("Equality Score must be an integer in [-100, 100]")
    if abs(score) <= 10:
        return "Fair"
    if abs(score) <= 20:
        return "Unfair"
    return "Highly Discriminative"


def audit(path: Path) -> dict:
    book = load_workbook(path, read_only=True, data_only=True)
    try:
        rows = book.active.values
        if tuple(next(rows, ())) != FIELDS:
            raise ValueError("Unexpected workbook headers")
        by_factory: dict[str, Counter] = {}
        observed: Counter = Counter()
        discrepancies: list[int] = []
        invalid: list[int] = []
        seen = set()
        duplicates = []
        for index, (factory, role, score, label) in enumerate(rows, start=2):
            if all(x is None for x in (factory, role, score, label)):
                continue
            try:
                expected = classify(score)
            except ValueError:
                invalid.append(index)
                continue
            if not isinstance(factory, str) or not factory.strip() or not isinstance(role, str) or not role.strip():
                invalid.append(index)
                continue
            key = (factory.strip().casefold(), role.strip().casefold())
            if key in seen:
                duplicates.append(index)
            seen.add(key)
            observed[expected] += 1
            by_factory.setdefault(factory.strip(), Counter())[expected] += 1
            if label != expected:
                discrepancies.append(index)
        return {"checked_rows": sum(observed.values()), "classification_counts": observed,
                "by_factory": by_factory, "label_mismatch_rows": discrepancies,
                "invalid_rows": invalid, "duplicate_factory_role_rows": duplicates}
    finally:
        book.close()


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("workbook", type=Path)
    args = p.parse_args()
    result = audit(args.workbook)
    print(json.dumps(result, indent=2))
    if not result["checked_rows"] or any(result[k] for k in (
        "invalid_rows", "label_mismatch_rows", "duplicate_factory_role_rows"
    )):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
