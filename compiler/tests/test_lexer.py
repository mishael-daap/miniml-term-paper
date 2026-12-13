"""Checks for phase 1, the lexer.

Run it directly — no test framework, nothing to install:

    python3 tests/test_lexer.py

The expected token list below was written from `samples/valid.miniml` by hand,
column by column, before the lexer was run against it. That is the point: a test
that copies whatever the code produces tests nothing.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.errors import LexicalError  # noqa: E402
from src.lexer import (  # noqa: E402
    DELIMITER,
    EOF,
    IDENTIFIER,
    KEYWORD,
    LITERAL,
    NUMERIC,
    OPERATOR,
    STRING,
    Token,
    format_table,
    tokenize,
)

SAMPLES = ROOT / "samples"


def K(lexeme, line, column):
    return Token(KEYWORD, "", lexeme, line, column)


def I(lexeme, line, column):  # noqa: E731 - short by design in a table
    return Token(IDENTIFIER, "", lexeme, line, column)


def S(lexeme, line, column):
    return Token(LITERAL, STRING, lexeme, line, column)


def N(lexeme, line, column):
    return Token(LITERAL, NUMERIC, lexeme, line, column)


def OP(lexeme, line, column):
    return Token(OPERATOR, "", lexeme, line, column)


def D(lexeme, line, column):
    return Token(DELIMITER, "", lexeme, line, column)


# samples/valid.miniml, token by token, read off the file with `nl -ba`.
# Lines 1-2 are the header comment and line 3 is blank, so START is line 4.
EXPECTED_VALID = [
    K("START", 4, 1),
    K("DATA", 5, 1),
    S('"students.csv"', 5, 6),
    K("FEATURES", 6, 1),
    I("attendance", 6, 10),
    D(",", 6, 20),
    I("reading_hours", 6, 22),
    D(",", 6, 35),
    I("study_groups", 6, 37),
    K("TARGET", 7, 1),
    I("passed", 7, 8),
    K("MODEL", 8, 1),
    K("DECISION_TREE", 8, 7),
    K("SPLIT", 9, 1),
    OP("=", 9, 7),
    N("0.8", 9, 9),
    K("SEED", 10, 1),
    OP("=", 10, 6),
    N("42", 10, 8),
    K("TRAIN", 11, 1),
    K("PREDICT", 12, 1),
    K("EVALUATE", 13, 1),
    K("END", 14, 1),
    Token(EOF, "", "", 15, 1),
]

checks = 0
failures = []


def check(name, condition, detail=""):
    global checks
    checks += 1
    if not condition:
        failures.append(f"{name}{': ' + detail if detail else ''}")


def sample(name):
    return (SAMPLES / name).read_text(encoding="utf-8")


def test_valid_program():
    got = tokenize(sample("valid.miniml"))
    check("valid.miniml length", len(got) == len(EXPECTED_VALID), f"{len(got)} tokens")
    for index, (got_token, want) in enumerate(zip(got, EXPECTED_VALID), start=1):
        check(f"valid.miniml token {index}", got_token == want, f"{got_token} != {want}")
    check("valid.miniml ends with EOF", got[-1].category == EOF)


def test_broken_1_lexical():
    try:
        tokenize(sample("broken-1-lexical.miniml"))
    except LexicalError as error:
        check(
            "broken-1 message",
            str(error) == "Lexical error, line 2: unexpected character '@'",
            str(error),
        )
    else:
        failures.append("broken-1-lexical did not raise LexicalError")


def test_later_phases_are_not_caught_here():
    """The lexer must not catch faults that belong to phases 2 and 3."""
    for name in (
        "broken-2-syntax.miniml",
        "broken-3-semantic.miniml",
        "broken-4-order.miniml",
    ):
        try:
            tokens = tokenize(sample(name))
        except LexicalError as error:
            failures.append(f"{name} raised {error} in the lexer")
            continue
        check(f"{name} tokenises", tokens[-1].category == EOF)
        check(f"{name} has tokens", len(tokens) > 1)


def test_unterminated_string():
    try:
        tokenize('START\nDATA "students.csv\nEND\n')
    except LexicalError as error:
        check(
            "unterminated string message",
            str(error) == "Lexical error, line 2: unterminated string",
            str(error),
        )
    else:
        failures.append("unterminated string did not raise LexicalError")


def test_positions_are_real():
    for token in tokenize(sample("valid.miniml")):
        check(f"position of {token.lexeme!r}", token.line >= 1 and token.column >= 1)


def test_keyword_versus_identifier():
    tokens = tokenize("TRAIN\ntrain\nDECISION_TREE\ndecision_tree\n")
    categories = [(t.category, t.lexeme) for t in tokens[:-1]]
    check(
        "case decides keyword or identifier",
        categories
        == [
            (KEYWORD, "TRAIN"),
            (IDENTIFIER, "train"),
            (KEYWORD, "DECISION_TREE"),
            (IDENTIFIER, "decision_tree"),
        ],
        categories,
    )


def test_trivia_and_number_rules():
    tokens = tokenize("# only a comment\n\t  \nSEED = 7\n")
    check(
        "comments and blanks are dropped",
        [(t.category, t.lexeme) for t in tokens[:-1]]
        == [(KEYWORD, "SEED"), (OPERATOR, "="), (LITERAL, "7")],
    )
    check("bare int is numeric", tokens[2].detail == NUMERIC)

    # half a number is not a number
    try:
        tokenize("SPLIT = 5.\n")
    except LexicalError as error:
        check(
            "trailing dot is an error",
            str(error) == "Lexical error, line 1: unexpected character '.'",
            str(error),
        )
    else:
        failures.append("5. did not raise LexicalError")


def test_table_has_a_header_and_one_row_per_token():
    table = format_table(tokenize(sample("valid.miniml")))
    rows = table.splitlines()
    check("table has header", rows[0].startswith("LINE"))
    check("table row count", len(rows) == len(EXPECTED_VALID) + 2, str(len(rows)))


def main():
    for name, function in sorted(globals().items()):
        if name.startswith("test_") and callable(function):
            function()

    if failures:
        print(f"FAILED — {len(failures)} of {checks} checks")
        for failure in failures:
            print(f"  - {failure}")
        return 1

    print(f"ok — {checks} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
