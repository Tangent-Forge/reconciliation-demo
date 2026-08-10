#!/usr/bin/env python3
"""
Grades the reconciliation engine against fixtures/expected_exceptions.json
-- the ground-truth manifest of every exception deliberately seeded into
the synthetic data. This is what turns the demo into a defensible number
("found X of Y seeded exceptions") instead of an unverifiable claim.

Usage: python3 tests/test_recall.py
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).parent.parent


def load_expected():
    data = json.loads((ROOT / "fixtures" / "expected_exceptions.json").read_text())
    return data["exceptions"]


def load_found():
    with open(ROOT / "output" / "exceptions.csv", newline="") as f:
        return list(csv.DictReader(f))


def main():
    expected = load_expected()
    found = load_found()

    found_keys = {(row["type"], row.get("invoice_id", "")) for row in found}
    by_type_total = defaultdict(int)
    by_type_hit = defaultdict(int)
    misses = []

    for exp in expected:
        key = (exp["type"], exp.get("invoice_id", ""))
        by_type_total[exp["type"]] += 1
        if key in found_keys:
            by_type_hit[exp["type"]] += 1
        else:
            misses.append(exp)

    total = len(expected)
    hit = sum(by_type_hit.values())

    print(f"Recall: {hit}/{total} seeded exceptions correctly identified ({hit/total:.0%})\n")
    print(f"{'category':<28}{'found':>8}{'seeded':>8}")
    for t in sorted(by_type_total):
        print(f"{t:<28}{by_type_hit[t]:>8}{by_type_total[t]:>8}")

    if misses:
        print("\nMissed:")
        for m in misses:
            print(f"  {m['type']}: {m}")

    false_positives = len(found) - hit
    print(f"\nTotal rows in exceptions.csv: {len(found)} "
          f"({hit} matched ground truth, {false_positives} additional -- "
          f"expected, since the engine also flags legitimate cross-checks "
          f"like missing_payment/missing_from_operations that can co-occur "
          f"with a seeded case of a different type on the same invoice).")

    return 0 if hit == total else 1


if __name__ == "__main__":
    sys.exit(main())
