# Technical Plan: test-suite

## Components

| File | Job |
| --- | --- |
| `tests/run_tests.py` | The six cases, the table, the summary, the exit code. |
| `tests/cases.py` | One function per case, each returning `(passed, detail)` — kept apart so the harness stays short enough to screenshot. |
| `tests/tmp/` | Scratch output, gitignored. Created and cleaned per run. |

The per-phase tests from features 2 to 6 (`test_lexer.py`, `test_parser.py`, …) stay. They check units;
this suite checks the lecturer's six cases end to end. Both run, neither replaces the other.

## Data Model

```python
Case(name, sample, expected_kind, expected_text)
# expected_kind is "compiles" or one of "Lexical" / "Syntax" / "Semantic"
```

## Flow

`run_tests.py` → for each case: copy the sample into a temp dir, invoke the compiler through
`subprocess` (not by importing it, so each case gets a clean interpreter) → capture stdout, stderr and
the exit code → compare → print a row → count → summary.

## Notes

- **`subprocess`, not imports.** A case that crashes the interpreter must be reported as a failed case,
  not take the suite down. It also proves the CLI works, which is what a demonstrator actually runs.
- **Every path from `__file__`.** The suite must run from any working directory, because it will be run
  from Colab, from VS Code, and from a terminal in a hurry.
- **Temp directory per case**, removed on exit, so a stale `students.py` from an earlier run cannot
  make a failure case look like a success.
- **Message matching is exact, `line N` included.** A looser match would let a wrong line number pass,
  and the line number is half of what section 4.2 to 4.4 are showing off.
- **The suite exits 1 on any failure** so it can be used as a smoke test before a demonstration.
