# Technical Plan: lexer

## Components

| File | Job |
| --- | --- |
| `src/errors.py` | `CompilerError` base plus `LexicalError`, `SyntaxError`, `SemanticError`. Each formats `"<Stage> error, line <n>: <message>"` and nothing else. |
| `src/lexer.py` | `Token` dataclass, the reserved word set, the patterns, `tokenize(text)`, `format_table(tokens)`. |
| `minimlc.py` | Entry point. `--tokens FILE` for this feature; the full pipeline arrives in feature 6. |
| `src/cli.py` | Argument parsing, so `minimlc.py` stays a two-line launcher. |
| `tests/test_lexer.py` | The expected token list for `valid.miniml`, plus the four broken samples' expected lexical outcomes. |

## Data Model

```python
@dataclass(frozen=True)
class Token:
    category: str   # KEYWORD | IDENTIFIER | OPERATOR | LITERAL | DELIMITER | EOF
    lexeme: str     # the exact text, "" for EOF
    line: int       # 1-based
    column: int     # 1-based
```

Two literal sub-kinds are distinguished without adding a category: the token also carries a
`detail` field, `"string"` or `"numeric"`, empty for every other category. That keeps the category
list at the notes' five while letting the parser and the report tell `"students.csv"` from `0.8`.

```python
KEYWORDS = {
    "START", "DATA", "FEATURES", "TARGET", "MODEL", "SPLIT", "SEED",
    "TRAIN", "PREDICT", "EVALUATE", "END",
    "DECISION_TREE", "LOGISTIC_REGRESSION",
}
```

## Flow

`text` → line loop → position loop → one of seven branches → `Token` appended → `EOF` appended →
`format_table` or the parser.

## Notes

- **One regex per class, tried in a fixed order**, not one giant alternation. Ordered attempts make
  the error message trivially good ("unexpected character '@'") and make the report's token table
  explainable line by line.
- **Compiled patterns at module level**, so the loop does not recompile per character.
- **`tokenize` returns a new list every call** and keeps no state, so the same file tokenises twice
  identically and an evaluator can re-run it live.
- **`format_table` pads by column width**, computed from the data, so the screenshot stays aligned
  whatever the file. Columns: `LINE  COL  CATEGORY  LEXEME`.
- **Exit codes:** 0 on a clean tokenise, 1 on a compiler error. The CLI prints the error's `str()` and
  nothing else — no traceback, ever, because a traceback in the demo reads as a broken program.
- **Python's own `SyntaxError` must never escape.** `src/errors.py` defines MiniML's own
  `SyntaxError`, imported explicitly in every module that raises it.
