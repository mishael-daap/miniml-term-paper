# Feature: semantic-and-symbol-table

## Purpose

Check the meaning the parser cannot: is the dataset declared, is the target set, are the features
sane, is the model one of the two, is the order workable. Along the way it records every name in a
symbol table. This is phase 3.

## User Flow

1. `python3 minimlc.py --symbols samples/valid.miniml` prints the symbol table for report section 4.5.
2. Each broken sample prints its own message and stops, one line, with the line number:
   - `samples/broken-3-semantic.miniml` → `Semantic error, line 4: target 'passed' cannot also be a
     feature`
   - `samples/broken-4-order.miniml` → `Semantic error, line 6: PREDICT before TRAIN`
3. A builder screenshots the five messages for section 4.4 and the symbol table for 4.5.

## Rules

### The six checks, and the exact message each one prints

| # | Rule | On failure |
| --- | --- | --- |
| S1 | `DATA` comes before anything that needs the dataset | `Semantic error, line <n>: DATA must come before <KEYWORD>` |
| S2 | `TARGET` is set, exactly once | missing: `Semantic error: TARGET is missing` · twice: `Semantic error, line <n>: TARGET already set on line <m>` |
| S3a | the target is not also a feature | `Semantic error, line <n>: target '<name>' cannot also be a feature` |
| S3b | no duplicate features | `Semantic error, line <n>: duplicate feature '<name>'` |
| S4 | the model is one of the two | `Semantic error, line <n>: unknown model '<NAME>' (expected DECISION_TREE or LOGISTIC_REGRESSION)` |
| S5 | order is workable | `Semantic error, line <n>: PREDICT before TRAIN` (and the same shape for the other two) |
| S6 | `SPLIT` is 0 < n < 1, `SEED` is a whole number | `Semantic error, line <n>: SPLIT must be between 0 and 1` · `Semantic error, line <n>: SEED must be a whole number` |

Checks that have no line to blame (`TARGET` missing, `TRAIN` missing) print without one, which the
error class already supports.

### Order, precisely

`SPLIT` and `SEED` must come before `TRAIN`. Then `TRAIN`, `PREDICT`, `EVALUATE` in that order. A
repeat of `SPLIT` or `SEED` is legal: the last one before `TRAIN` wins. That is deliberate — it gives
the optimizer in phase 5 something real to drop.

### The symbol table

| Field | Filled by |
| --- | --- |
| `dataset` | `DATA`, the filename without its quotes |
| `features` | `FEATURES`, in source order |
| `target` | `TARGET` |
| `model` | `MODEL` |
| `split` | `SPLIT`, default `0.8` |
| `seed` | `SEED`, default `42` |
| `trained` / `predicted` / `evaluated` | set as the corresponding command is met |

Each entry also records the line it was created on, and the report's section 4.5 table shows that.

### What phase 3 does not do

- **It never opens the CSV.** Column names are not checked against the file. The compiler checks the
  program; the generated Python meets the data.
- **It does not type-check features.** There is no type system in MiniML.
- **It does not report two errors.** First one wins, one line, stop.

## Acceptance Criteria

- [ ] `samples/valid.miniml` produces a symbol table with `dataset="students.csv"`, three features,
      `target="passed"`, `model="DECISION_TREE"`, `split=0.8`, `seed=42`, and all three stage flags
      set.
- [ ] `broken-3` raises exactly `Semantic error, line 4: target 'passed' cannot also be a feature`.
- [ ] `broken-4` raises exactly `Semantic error, line 6: PREDICT before TRAIN`.
- [ ] All six checks can be triggered, one small sample or inline string each, and each prints its own
      message — no two checks share a message.
- [ ] Defaults appear when `SPLIT`/`SEED` are absent (`samples/broken-2` style programs, minus their
      own fault).
- [ ] `--symbols` prints a stable, aligned table.
- [ ] No traceback escapes; every failure is a `SemanticError` with a line where a line exists.
