"""The six test cases, run as one script.

    python3 tests/run_tests.py

Prints one row per case and a summary, then exits 0 if all six passed and 1 if any
failed. Report section 4.10 is the screenshot of this table.

Run it before any demonstration: it is the quickest proof the compiler still works.
"""

import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import cases


def main():
    rows = []
    passed = 0

    for case in cases.CASES:
        ok, detail = cases.check_case(case)
        passed += 1 if ok else 0
        rows.append((case.name, case.sample, "PASS" if ok else "FAIL", detail))

    widths = [max(len(str(row[index])) for row in rows) for index in range(3)]
    header = ("CASE", "SAMPLE", "RESULT")

    print(
        f"{header[0]:<{widths[0]}}  {header[1]:<{widths[1]}}  {header[2]:<{widths[2]}}  DETAIL"
    )
    print(
        f"{'-' * widths[0]}  {'-' * widths[1]}  {'-' * widths[2]}  {'-' * 40}"
    )

    for name, sample, result, detail in rows:
        detail = detail.splitlines()[0] if detail else ""
        print(
            f"{name:<{widths[0]}}  {sample:<{widths[1]}}  {result:<{widths[2]}}  {detail[:70]}"
        )

    print()
    print(f"{passed} of {len(cases.CASES)} passed")
    return 0 if passed == len(cases.CASES) else 1


if __name__ == "__main__":
    sys.exit(main())
