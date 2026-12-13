# Tasks: language-and-fixtures

- [x] Create the folder skeleton: `spec/`, `samples/`, `tests/`.
- [x] Write `spec/miniml.ebnf`: the program rule, the nine statement rules, the token classes, and a
      comment header naming the source (`compiler/ai/features/language-and-fixtures/spec.md`).
- [x] Write `samples/valid.miniml`: all ten statement keywords plus `DECISION_TREE`, three features
      plus the target, one string literal, `SPLIT`, `SEED`, a `#` comment, and `students.csv` as the
      data file.
- [x] Write `samples/broken-1-lexical.miniml`: a stray `@`, everything else valid. Record the line.
- [x] Write `samples/broken-2-syntax.miniml`: valid tokens, `END` missing. Record the line the parser
      should blame.
- [x] Write `samples/broken-3-semantic.miniml`: `passed` appears in both `FEATURES` and `TARGET`.
- [x] Write `samples/broken-4-order.miniml`: `PREDICT` before `TRAIN`.
- [x] Write `samples/make_students_csv.py` with `random.Random(2026)` and the `passed` signal from
      `tech.md`, then generate `samples/students.csv`.
- [x] Verify the CSV: 200 rows, six columns, `passed` base rate between 0.25 and 0.75, and
      regenerating produces an identical file (`diff`).
- [x] Write `tests/samples.md`: one row per sample — file, stage, line, expected message, what it
      proves.
- [x] Walk each sample by hand against `spec/miniml.ebnf` and confirm it fails only where it is
      meant to; fix whatever does not hold.
