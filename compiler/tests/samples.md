# Samples — what each one must prove

Every sample in `samples/` and the one outcome it exists to produce. Feature 7's test suite reads
this file; until then it is the checklist a builder walks by hand.

Line numbers count the first line of the file as line 1. `EOF` means the line after the last line of
the file.

| # | File | Stage | Fails at | Must print | Proves |
| --- | --- | --- | --- | --- | --- |
| 1 | `valid.miniml` | none | — | accuracy, and a generated `.py` beside it | all six phases run end to end |
| 2 | `broken-1-lexical.miniml` | 1, lexical | line 2 | `Lexical error, line 2: unexpected character '@'` | the scanner stops at an illegal character before the parser ever sees a token |
| 3 | `broken-2-syntax.miniml` | 2, syntax | EOF (line 9) | `Syntax error, line 9: expected END` | the parser names the line and the missing token, and never prints a traceback |
| 4 | `broken-3-semantic.miniml` | 3, semantic | line 4 | `Semantic error, line 4: target 'passed' cannot also be a feature` | check S3: the target may not appear in FEATURES |
| 5 | `broken-4-order.miniml` | 3, semantic | line 6 | `Semantic error, line 6: PREDICT before TRAIN` | check S5: command order |

## What each broken sample is otherwise

Each one is valid everywhere except its own stage, so a builder always knows which phase is at fault:

- **2, lexical** — everything else is a legal program; only `@` on line 2 is not a token.
- **3, syntax** — every token is legal and in a legal order; only `END` is missing.
- **4, semantic** — it parses cleanly; `passed` is a legal identifier in both places.
- **5, semantic** — it parses cleanly; `PREDICT` and `TRAIN` are both legal words in legal positions.

## Notes for whoever writes the tests

- Samples 2 to 5 omit `SPLIT` and `SEED` on purpose, so every run also exercises the defaults
  (`0.8` and `42`).
- `valid.miniml` uses one model name, `DECISION_TREE`. `LOGISTIC_REGRESSION` gets its own case in
  feature 7, because a single `MODEL` statement cannot carry both.
- No sample reads the network. `students.csv` is committed in this folder.
- `students.csv` is 200 rows, six columns, and `make_students_csv.py` rebuilds it identically
  (`diff` clean, `passed` base rate 58.5 percent).
