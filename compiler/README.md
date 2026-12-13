# MiniML compiler

A compiler for MiniML, a small machine-learning language. MiniML in, Python out.

## What we built, in plain words

We built a translator. It reads a short program written in a tiny language we invented, called MiniML,
and it writes a Python program out the other side. That Python program loads a data file, trains a
model, guesses, and prints how right it was. So the person writing the program never touches Python,
pandas or scikit-learn at all, and that is the whole point, because writing those lines by hand every
single time is where people make mistakes.

MiniML has ten words. You need nine of them to make a program work.

```
START
DATA "students.csv"
FEATURES attendance, reading_hours
TARGET passed
MODEL DECISION_TREE
TRAIN
PREDICT
EVALUATE
END
```

Read it out loud and it already sounds like instructions, because it is: use this file, look at these
columns, guess this column, use a decision tree, train it, predict, score it. That is the language.

The compiler does not do the machine learning itself and it never opens the data file. Its job is to
produce the Python. The Python is what actually trains and predicts.

## The six parts, and what each one does

Nothing in a compiler is one big program. It is six small programs in a line, and each one hands its
work to the next. If one of them finds a mistake it stops there and says so, so you always know which
part complained.

| # | Part | What it does, plainly | What you see | Where we built it |
| --- | --- | --- | --- | --- |
| 1 | Lexical analysis | Cuts the text into words and sticks a label on each one: keyword, name, number, punctuation. | A table of every word and its label | [`lexer`](ai/features/lexer/spec.md) |
| 2 | Syntax analysis | Checks those words are in an order the rules allow, then builds a tree out of them. | The tree, or `Syntax error, line 9: expected END` | [`parser`](ai/features/parser-and-ast/spec.md) |
| 3 | Semantic analysis | Checks the program actually makes sense: is the file declared, is a target named, is the model real, is the order workable. Keeps a list of every name it meets. | One clear message per problem, plus a table of names | [`semantic`](ai/features/semantic-and-symbol-table/spec.md) |
| 4 | Intermediate code | Flattens the tree into a simple list of instructions, one per command, each remembering which line it came from. | The list of instructions | [`ir`](ai/features/ir-and-optimizer/spec.md) |
| 5 | Optimization | Removes instructions that cannot change the answer, like a setting given twice when only the last one counts. | The list before and after, with the removed ones marked | [`optimizer`](ai/features/ir-and-optimizer/spec.md) |
| 6 | Code generation | Writes the Python file, by hand, line by line. Then the runner executes it. | `demo.py`, and then the accuracy it prints | [`codegen`](ai/features/codegen-and-runner/spec.md) |

Two more things sit around those six. The [language itself](ai/features/language-and-fixtures/spec.md)
was decided first, because you cannot build a translator without agreeing on the words, and the
[test suite](ai/features/test-suite/spec.md) sits on top, running six cases and printing pass or fail
against each.

## Why it is built this way

Why not just turn the text into Python straight away? Because then every mistake would come out of one
big lump of code and you would have no idea where it went wrong. Six small parts means six places to
look, and each one has its own kind of mistake. A word that is not allowed is the first part's problem.
Words in the wrong order is the second part's problem. A program that reads fine but makes no sense is
the third part's problem. So when the compiler complains, the complaint already tells you where to go.

## What it is not

It is not a general-purpose language. It cannot do arithmetic, loops, or conditions, and it knows
about exactly two models, `DECISION_TREE` and `LOGISTIC_REGRESSION`. That is a limit we chose on
purpose, because the assignment is about learning how a compiler is put together, not about building a
second Python.

---

A successful compile looks like this:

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
