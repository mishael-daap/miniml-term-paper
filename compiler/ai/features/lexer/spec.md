# Feature: lexer

## Purpose

Turn a MiniML source file into a list of tokens, each carrying its category, its lexeme, and where it
came from. This is phase 1, the first thing in the repo that takes input and gives output.

## User Flow

1. A student runs `python3 minimlc.py --tokens samples/valid.miniml`.
2. The terminal prints a table: line, column, category, lexeme — one row per token.
3. A stray character in the file prints one line, `Lexical error, line 2: unexpected character '@'`,
   and stops. No traceback, no partial table.
4. A builder screenshots that table for report section 4.2.

## Rules

### The five categories, plus the end marker

Exactly the notes' five: **keyword**, **identifier**, **operator**, **literal**, **delimiter**. Two
literal sub-kinds, string and numeric, because they are recognised by different patterns and the
report asks about them separately. Plus one `EOF` token, so the parser never has to check for the end
of the list.

### Recognition order

The scanner walks the line left to right and at each position tries, in this order:

1. space or tab → skip
2. `#` → skip to end of line (comment, trivia, not a token)
3. digit → numeric literal
4. letter or `_` → take the whole identifier run, then check it against the reserved word set: a
   match is a keyword, anything else is an identifier
5. `"` → string literal, up to the next `"` on the same line
6. `=` → operator, `,` → delimiter
7. anything else → lexical error, and stop

The identifier-then-check step is what makes `DECISION_TREE` a keyword and `decision_tree` an
identifier without a second pattern.

### Decisions

- **Line and column are on every token**, 1-based, column counted from the start of the line.
- **Newlines are trivia**, not tokens. The grammar does not need them, because every statement starts
  with a keyword, and making them tokens would force the parser to skip them everywhere. Line numbers
  live on the tokens instead, which is what error messages actually need.
- **Strings have no escape sequences.** A `"` inside a filename is impossible by design; the string
  ends at the next `"`. An unterminated string is a lexical error, not a syntax error, because the
  scanner cannot produce a complete token for it.
- **A numeric literal is `digits`, optionally `.` and more digits.** `0.8` is one token. `5.` is the
  number `5` followed by an error on the `.`, and `.8` is an error on the `.`. Both are deliberate:
  half a number is not a number.
- **The lexer never guesses.** It has no keyword context, no statement order, no idea what a feature
  is. Everything semantic waits for phase 3.
- **Errors are the only way out.** Any exception the scanner raises must be a `LexicalError` whose
  message is `Lexical error, line <n>: <what>`.

## Acceptance Criteria

- [x] `tokenize()` on `samples/valid.miniml` returns the token list recorded in
      `tests/test_lexer.py`, category for category, lexeme for lexeme, line for line.
- [x] `samples/broken-1-lexical.miniml` raises `LexicalError` with
      `Lexical error, line 2: unexpected character '@'`.
- [x] `samples/broken-2-syntax.miniml`, `-3-semantic` and `-4-order` all tokenise **cleanly**. The
      lexer is not allowed to catch faults that belong to later phases.
- [x] An unterminated string raises `Lexical error, line <n>: unterminated string`.
- [x] Every token, including `EOF`, has `line` and `column` set to a real position.
- [x] `python3 minimlc.py --tokens <file>` prints an aligned table and exits 0, or prints one error
      line and exits 1.
- [x] No third-party imports. `re`, `dataclasses` and `argparse` only.
- [x] The token table for `samples/valid.miniml` is stable enough to screenshot.
