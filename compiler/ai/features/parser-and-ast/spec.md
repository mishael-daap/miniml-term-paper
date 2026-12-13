# Feature: parser-and-ast

## Purpose

Check that the tokens follow the MiniML grammar and turn them into a tree, so that every later phase
works on structure instead of on text. This is phase 2, the syntax analyser.

## User Flow

1. `python3 minimlc.py --ast samples/valid.miniml` prints the program as an indented tree.
2. A program with a missing `END` prints one line, `Syntax error, line 9: expected END`, and exits 1.
3. A builder screenshots both — the tree and the one error — for report section 4.3.

## Rules

### One function per grammar rule

Recursive descent, straight off `spec/miniml.ebnf`. `parse_program` takes the token list and returns
a `Program`; each statement rule is its own function. There is no lookahead table and no grammar
table: the shape of the code mirrors the shape of the EBNF, which is what makes the report's section
4.3 explainable.

### The tree

```python
Program(statements=[...])
Data(filename="students.csv", line=5)
Features(names=["attendance", "reading_hours", "study_groups"], line=6)
Target(name="passed", line=7)
Model(name="DECISION_TREE", line=8)
Split(value="0.8", line=9)
Seed(value="42", line=10)
Train(line=11)
Predict(line=12)
Evaluate(line=13)
```

Every node carries its own `line`, so phase 3 can blame the right one. Literal values stay as text
(`"0.8"`, not `0.8`): turning them into numbers, and checking the ranges, is phase 3's job.

### Syntax errors, and the words they use

Every message is `Syntax error, line <n>: <what was expected>`. The vocabulary is fixed, so the
report's screenshots and the tests agree:

| Where it happens | Message tail |
| --- | --- |
| program does not start with `START` | `expected START` |
| program does not end with `END` | `expected END` |
| a statement starts with an identifier or a literal | `expected a statement keyword` |
| `DATA` with nothing after it | `expected a filename after DATA` |
| `FEATURES` with no name | `expected a name after FEATURES` |
| a feature list with a trailing comma | `expected a name after ','` |
| `TARGET` with nothing after it | `expected a name after TARGET` |
| `MODEL` with nothing after it | `expected a model name after MODEL` |

The two model names are keywords, so they reach the parser as `KEYWORD` tokens, while any other name
after `MODEL` arrives as an identifier. Both routes make the same node, and phase 3 decides whether
the name is one of the two.
| `SPLIT` or `SEED` without `=` | `expected '='` |
| `SPLIT =` with no number | `expected a number after '='` |

The blame line is the line of the token that was found, or the last line of the file when the
problem is that the file ended (`END` missing). It is always a token's own line — never a guess.

### What the parser deliberately does not do
- **No semantic checks.** `MODEL FOO` parses: `FOO` is an identifier and the grammar accepts it. So
  does `TARGET passed` with `passed` also in `FEATURES`. Phase 3 objects to both.
- **No recovery.** The first error stops the parse. One clean line beats three lines the reader has
  to untangle.
- **No newline tokens.** Statements start with a keyword, so the parse does not need line breaks.

## Acceptance Criteria

- [ ] `samples/valid.miniml` parses to a `Program` with 9 statements, in source order.
- [ ] The printed tree shows every node with its line, and is stable enough to screenshot.
- [ ] `samples/broken-2-syntax.miniml` raises `SyntaxError` with
      `Syntax error, line 9: expected END`.
- [ ] `samples/broken-3-semantic.miniml` and `samples/broken-4-order.miniml` parse **cleanly**.
- [ ] `samples/broken-1-lexical.miniml` still fails in phase 1 — the parser never sees it.
- [ ] `MODEL FOO` parses (phase 3 rejects it later).
- [ ] A statement after `END` raises `Syntax error, line <n>: expected END`-class error, not a crash.
- [ ] No traceback escapes: every failure is a `CompilerError` with a line.
