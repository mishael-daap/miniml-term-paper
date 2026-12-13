# MiniML compiler

A compiler for MiniML, a small machine-learning language. MiniML in, Python out.

```
START
DATA "students.csv"
FEATURES attendance, reading_hours, study_groups
TARGET passed
MODEL DECISION_TREE
SPLIT = 0.8
SEED = 42
TRAIN
PREDICT
EVALUATE
END
```

compiles to a pandas and scikit-learn program that loads the data, trains the model, predicts, and
prints an accuracy.

## Install

The compiler itself is Python 3 standard library only — nothing to install. Running the *generated*
program needs pandas and scikit-learn:

```bash
python3 -m venv .venv
.venv/bin/pip install pandas scikit-learn
```

On Ubuntu, plain `pip install` refuses with `externally-managed-environment`. That is PEP 668
protecting the system Python; the virtual environment above is the fix, not a workaround.

## Compile

From this folder:

```bash
python3 minimlc.py demo.miniml           # writes demo.py
python3 minimlc.py demo.miniml --run     # compiles and runs it
```

With the virtual environment, use `.venv/bin/python` instead of `python3` — that interpreter is the
one with pandas in it:

```bash
.venv/bin/python minimlc.py demo.miniml --run
```

A successful compile reports every phase:

```
[1/6] lexical analysis     ok   25 tokens
[2/6] syntax analysis      ok   9 statements
[3/6] semantic analysis    ok   target 'passed', model DECISION_TREE
[4/6] intermediate code    ok   9 instructions
[5/6] code optimization    ok   0 removed
[6/6] code generation      ok   demo.py
```

A failed one names the phase and the line, and stops:

```
[3/6] semantic analysis    Semantic error, line 6: PREDICT before TRAIN
```

## Stop at one phase

Each phase can print its own output, for Chapter Four of the report:

| Command | Shows | Report section |
| --- | --- | --- |
| `--tokens` | the token table | 4.2 |
| `--ast` | the syntax tree | 4.3 |
| `--symbols` | the symbol table | 4.4, 4.5 |
| `--ir` | instructions before and after optimization | 4.6, 4.7 |

```bash
python3 minimlc.py samples/valid.miniml --tokens
```

`--out PATH` writes the generated Python somewhere other than beside the source.

## Test

```bash
python3 tests/test_lexer.py       # 64 checks
python3 tests/test_parser.py      # 23
python3 tests/test_semantic.py    # 31
python3 tests/test_ir.py          # 24
python3 tests/test_codegen.py     # 25
python3 tests/run_tests.py        # the six cases, needs the venv
```

`run_tests.py` prints the pass/fail table for report section 4.10 and exits non-zero if anything
fails.

## Layout

| Path | What |
| --- | --- |
| `minimlc.py` | entry point |
| `src/lexer.py` | phase 1, lexical analysis |
| `src/parser.py` | phase 2, syntax analysis |
| `src/semantic.py` | phase 3, semantic analysis |
| `src/ir.py` | phase 4, intermediate code |
| `src/optimizer.py` | phase 5, optimization |
| `src/codegen.py` | phase 6, Python generation |
| `src/ast_nodes.py`, `symbols.py`, `errors.py` | shared, not phases |
| `spec/miniml.ebnf` | the grammar |
| `samples/` | test programs, the dataset, and its generator |
| `tests/` | the checks |
| `ai/` | planning docs: overview, architecture, roadmap, per-feature specs |

`students.csv` at the root is a copy of `samples/students.csv`, so `demo.miniml` can be compiled and
run from this folder without changing directory.
