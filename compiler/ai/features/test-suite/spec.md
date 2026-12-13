# Feature: test-suite

## Purpose

One script that runs the six test cases and prints a pass or fail against each, so section 4.10 of the
report is a table the code produced rather than a table someone typed. This is the last feature.

## User Flow

1. `python3 tests/run_tests.py`
2. Six rows print: case name, what was expected, what happened, PASS or FAIL.
3. A summary line: `6 of 6 passed`, and exit 0. Any failure exits 1.
4. A builder screenshots the table for section 4.10.

## Rules

### The six cases

| # | Case | Sample | Expected |
| --- | --- | --- | --- |
| 1 | valid decision tree | `valid.miniml` | compiles, writes Python, runs, accuracy in 0..1 |
| 2 | valid logistic regression | `valid-logistic-regression.miniml` | same, with `LogisticRegression` |
| 3 | lexical failure | `broken-1-lexical.miniml` | `Lexical error, line 2: unexpected character '@'`, no output file |
| 4 | syntax failure | `broken-2-syntax.miniml` | `Syntax error, line 9: expected END`, no output file |
| 5 | semantic failure | `broken-3-semantic.miniml` | `Semantic error, line 4: target 'passed' cannot also be a feature`, no output file |
| 6 | order failure | `broken-4-order.miniml` | `Semantic error, line 6: PREDICT before TRAIN`, no output file |

Two successes and four failures — the handout's "successful and unsuccessful compilation", with one
failure per phase plus the ordering rule.

### How a case is checked

Each case is a small function returning `(passed, detail)`. Success cases run the real pipeline into a
temporary directory and then run the generated file, checking the printed accuracy with a regex and
that it lies between 0 and 1. Failure cases assert the exact message **and** that no `.py` was
written — a compiler that prints an error and leaves half a file behind has still failed.

### No framework

Plain `assert`-free checks collecting failures in a list, a table printed at the end, exit code 0 or
1. Nothing to install, which is what the handout's Colab/VS Code line requires.

## Acceptance Criteria

- [ ] `python3 tests/run_tests.py` prints six rows and a summary, exit 0 when all pass.
- [ ] Cases 1 and 2 produce an accuracy that a regex finds and that is between 0 and 1.
- [ ] Cases 3 to 6 match their message character for character, including `line N`.
- [ ] Cases 3 to 6 leave no `.py` file behind.
- [ ] Re-running the suite twice gives the same six results — no dependence on wall clock, network or
      the working directory.
- [ ] A deliberately broken expectation (checked once by hand during the build) makes the suite exit 1,
      proving the harness can fail.
- [ ] The suite runs from the `compiler/` directory and from anywhere else, resolving paths from
      `__file__`.
