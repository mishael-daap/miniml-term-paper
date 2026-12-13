"""Regenerate samples/students.csv byte for byte.

The handout's environment is Colab or VS Code and the demo must not depend on a
download, so the CSV is committed. This script is how it was made and how it is
rebuilt. Standard library only.

    python3 make_students_csv.py

The seed is fixed, so running this twice gives the same file. `passed` is a
function of the four features plus noise, so the models have something to learn:
a randomly filled column would score about 50 percent accuracy, and 50 percent in
report section 4.9 reads like a broken compiler rather than a working one.
"""

import csv
import random

SEED = 2026
ROWS = 200
PATH = "students.csv"

HEADER = [
    "student_id",
    "attendance",
    "reading_hours",
    "study_groups",
    "previous_score",
    "passed",
]


def make_row(rng, index):
    """One student: four features, and a pass that depends on them."""
    attendance = rng.randint(40, 100)
    reading_hours = round(rng.uniform(0.0, 25.0), 1)
    study_groups = rng.randint(0, 5)
    previous_score = rng.randint(20, 100)

    signal = (
        0.35 * attendance
        + 1.6 * reading_hours
        + 2.0 * study_groups
        + 0.25 * previous_score
    )
    passed = 1 if signal + rng.gauss(0, 6) > 62 else 0

    return [
        f"S{index:04d}",
        attendance,
        f"{reading_hours:.1f}",
        study_groups,
        previous_score,
        passed,
    ]


def main():
    rng = random.Random(SEED)
    rows = [make_row(rng, i) for i in range(1, ROWS + 1)]

    with open(PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(HEADER)
        writer.writerows(rows)

    passed = sum(int(r[5]) for r in rows)
    print(f"wrote {PATH}: {len(rows)} rows, {passed} passed ({passed / len(rows):.2%})")


if __name__ == "__main__":
    main()
