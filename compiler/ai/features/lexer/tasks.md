# Tasks: lexer

- [x] `src/errors.py`: `CompilerError` with `stage`, `line`, `message`, and `__str__` that prints
      `"<Stage> error, line <n>: <message>"`; then `LexicalError`, `SyntaxError`, `SemanticError`.
- [x] `src/lexer.py`: `Token` dataclass with `category`, `detail`, `lexeme`, `line`, `column`, and the
      `KEYWORDS` set.
- [x] The patterns: whitespace, comment, identifier run, numeric literal, operator, delimiter —
      compiled at module level, in the order from `spec.md`.
- [x] `tokenize(text)`: line loop, position loop, the seven branches, `EOF` with its line and column.
- [x] Identifier run → keyword or identifier, so `DECISION_TREE` is a keyword and `decision_tree` is
      not.
- [x] String literal scanning, with `unexpected character` when a `"` is unmatched.
- [x] Unknown character raises `LexicalError` on the right line, with the character in quotes.
- [x] `format_table(tokens)`: aligned `LINE  COL  CATEGORY  LEXEME` columns, widths computed from the
      data.
- [x] `src/cli.py` and `minimlc.py`: `--tokens FILE`, print the table, exit 0; on a compiler error
      print `str(err)` and exit 1.
- [x] `tests/test_lexer.py`: the exact expected token list for `samples/valid.miniml`, the expected
      `LexicalError` for `broken-1`, and clean tokenisation for `broken-2`, `-3` and `-4`.
- [x] Run all five samples through `minimlc.py --tokens` by hand and confirm the table and the one
      error look right in a terminal.
- [x] Save the `valid.miniml` token table to `samples/valid.tokens.txt` for the section 4.2
      screenshot.
