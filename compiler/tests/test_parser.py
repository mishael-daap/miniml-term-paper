"""Checks for phase 2, the parser.

    python3 tests/test_parser.py
"""

import sys

import helpers
from helpers import check, fail, parse_of, report, sample

from src import ast_nodes as nodes
from src.errors import SyntaxError
from src.parser import format_tree, parse
from src.lexer import tokenize


def test_valid_program_structure():
    program = parse_of("valid.miniml")
    check("statement count", len(program.statements) == 9, len(program.statements))
    check(
        "node order",
        [type(s).__name__ for s in program.statements]
        == [
            "Data",
            "Features",
            "Target",
            "Model",
            "Split",
            "Seed",
            "Train",
            "Predict",
            "Evaluate",
        ],
    )
    check("lines carried", all(s.line > 0 for s in program.statements))


def test_valid_program_contents():
    program = parse_of("valid.miniml")
    by_type = {type(s).__name__: s for s in program.statements}

    check("dataset", by_type["Data"].filename == "students.csv", by_type["Data"].filename)
    check(
        "features",
        by_type["Features"].names
        == ("attendance", "reading_hours", "study_groups"),
        by_type["Features"].names,
    )
    check("target", by_type["Target"].name == "passed")
    check("model", by_type["Model"].name == "DECISION_TREE")
    check("split kept as text", by_type["Split"].value == "0.8", by_type["Split"].value)
    check("seed kept as text", by_type["Seed"].value == "42", by_type["Seed"].value)


def test_missing_end():
    try:
        parse_of("broken-2-syntax.miniml")
    except SyntaxError as error:
        check(
            "missing END message",
            str(error) == "Syntax error, line 9: expected END",
            str(error),
        )
    else:
        fail("broken-2-syntax was accepted by the parser")


def test_later_phases_are_not_caught_here():
    """Phase 3's faults must parse cleanly: a misnamed model, and PREDICT before TRAIN."""
    for name in ("broken-3-semantic.miniml", "broken-4-order.miniml"):
        try:
            program = parse_of(name)
        except SyntaxError as error:
            fail(f"{name} failed in the parser: {error}")
            continue
        # Seven statements: these samples leave out SPLIT and SEED on purpose, so
        # every run also exercises the defaults.
        check(f"{name} parses", len(program.statements) == 7, len(program.statements))


def test_unknown_model_parses():
    text = 'START\nDATA "students.csv"\nTARGET passed\nMODEL FOO\nEND\n'
    program = parse(tokenize(text))
    model = [s for s in program.statements if isinstance(s, nodes.Model)][0]
    check("MODEL FOO parses", model.name == "FOO", model.name)


def test_statement_after_end():
    text = 'START\nDATA "students.csv"\nEND\nTRAIN\n'
    try:
        parse(tokenize(text))
    except SyntaxError as error:
        check(
            "trailing statement refused",
            "line 4" in str(error),
            str(error),
        )
    else:
        fail("a statement after END was accepted")


def test_missing_start_and_bad_statement():
    for text, expected in (
        ('DATA "students.csv"\nEND\n', "expected START"),
        ('START\n"students.csv"\nEND\n', "expected a statement keyword"),
        ('START\nDATA\nEND\n', "expected a filename after DATA"),
        ("START\nFEATURES a,\nEND\n", "expected a name after ','"),
        ("START\nSPLIT 0.8\nEND\n", "expected '='"),
        ("START\nSEED =\nEND\n", "expected a number after '='"),
    ):
        try:
            parse(tokenize(text))
        except SyntaxError as error:
            check(f"{expected}", expected in str(error), str(error))
        else:
            fail(f"accepted a program that should have failed: {text!r}")


def test_tree_printing():
    tree = format_tree(parse_of("valid.miniml"))
    lines = tree.splitlines()
    check("tree top", lines[0] == "Program", lines[0])
    check("tree rows", len(lines) == 10, len(lines))
    check("tree names the dataset", '"students.csv"' in tree)


def main():
    for name, function in sorted(globals().items()):
        if name.startswith("test_") and callable(function):
            function()
    return report("parser")


if __name__ == "__main__":
    sys.exit(main())
