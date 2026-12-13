"""Checks for phase 3, semantic analysis and the symbol table.

    python3 tests/test_semantic.py
"""

import sys

from helpers import check, fail, parse_of, report

from src.errors import SemanticError
from src.lexer import tokenize
from src.parser import parse
from src.semantic import analyze
from src.symbols import format_table


def analyze_text(text):
    return analyze(parse(tokenize(text)))


BASE = 'START\nDATA "students.csv"\nFEATURES attendance\nTARGET passed\nMODEL DECISION_TREE\n'


def expect_error(text, expected):
    """Run analyze and check the exact message."""
    try:
        analyze_text(text)
    except SemanticError as error:
        check(expected, str(error) == expected, str(error))
    except Exception as error:  # noqa: BLE001 - any other type is a bug worth seeing
        fail(f"wrong error type for {expected!r}: {type(error).__name__}: {error}")
    else:
        fail(f"accepted a program that should have failed: {expected!r}")


def test_valid_table():
    table = analyze(parse_of("valid.miniml"))
    check("dataset", table.dataset == "students.csv", table.dataset)
    check(
        "features",
        table.features == ["attendance", "reading_hours", "study_groups"],
        table.features,
    )
    check("target", table.target == "passed")
    check("model", table.model == "DECISION_TREE")
    check("split", table.split == 0.8, table.split)
    check("seed", table.seed == 42, table.seed)
    check("trained", table.trained)
    check("predicted", table.predicted)
    check("evaluated", table.evaluated)
    check("entries recorded", len(table.entries) >= 8, len(table.entries))


def test_defaults_when_absent():
    text = BASE + "TRAIN\nPREDICT\nEVALUATE\nEND\n"
    table = analyze_text(text)
    check("default split", table.split == 0.8, table.split)
    check("default seed", table.seed == 42, table.seed)


def test_the_two_documented_messages():
    expect_error(
        'START\nDATA "students.csv"\nFEATURES attendance, reading_hours, passed\n'
        "TARGET passed\nMODEL DECISION_TREE\nTRAIN\nPREDICT\nEVALUATE\nEND\n",
        "Semantic error, line 4: target 'passed' cannot also be a feature",
    )
    expect_error(
        'START\nDATA "students.csv"\nFEATURES attendance, reading_hours\n'
        "TARGET passed\nMODEL DECISION_TREE\nPREDICT\nTRAIN\nEVALUATE\nEND\n",
        "Semantic error, line 6: PREDICT before TRAIN",
    )


def test_every_check_has_its_own_message():
    cases = [
        # S1
        'START\nFEATURES attendance\nTARGET passed\nMODEL DECISION_TREE\n'
        "TRAIN\nPREDICT\nEVALUATE\nEND\n",
        # S2 twice
        'START\nDATA "d.csv"\nFEATURES attendance\nTARGET passed\nTARGET other\n'
        "MODEL DECISION_TREE\nTRAIN\nPREDICT\nEVALUATE\nEND\n",
        # S3 duplicate feature
        'START\nDATA "d.csv"\nFEATURES a, a\nTARGET passed\nMODEL DECISION_TREE\n'
        "TRAIN\nPREDICT\nEVALUATE\nEND\n",
        # S4 unknown model
        'START\nDATA "d.csv"\nFEATURES attendance\nTARGET passed\nMODEL FOO\n'
        "TRAIN\nPREDICT\nEVALUATE\nEND\n",
        # S5 evaluate before predict
        'START\nDATA "d.csv"\nFEATURES attendance\nTARGET passed\n'
        "MODEL DECISION_TREE\nTRAIN\nEVALUATE\nEND\n",
        # S6 split out of range
        'START\nDATA "d.csv"\nFEATURES attendance\nTARGET passed\n'
        "MODEL DECISION_TREE\nSPLIT = 1.5\nTRAIN\nPREDICT\nEVALUATE\nEND\n",
        # S6 seed not a whole number
        'START\nDATA "d.csv"\nFEATURES attendance\nTARGET passed\n'
        "MODEL DECISION_TREE\nSEED = 4.2\nTRAIN\nPREDICT\nEVALUATE\nEND\n",
    ]

    messages = set()
    for text in cases:
        try:
            analyze_text(text)
        except SemanticError as error:
            messages.add(error.message)
            check("has a stage and a line or a reason", str(error).startswith("Semantic"))
        else:
            fail(f"accepted a program that should have failed: {text!r}")

    check("seven distinct messages", len(messages) == len(cases), sorted(messages))


def test_repeated_split_and_seed_are_legal():
    text = (
        BASE
        + "SPLIT = 0.5\nSEED = 7\nSPLIT = 0.8\nSEED = 42\nTRAIN\nPREDICT\nEVALUATE\nEND\n"
    )
    table = analyze_text(text)
    check("last split wins", table.split == 0.8, table.split)
    check("last seed wins", table.seed == 42, table.seed)


def test_missing_commands():
    expect_error(BASE + "PREDICT\nEVALUATE\nEND\n",
                 "Semantic error, line 6: PREDICT before TRAIN")
    expect_error(BASE + "TRAIN\nEVALUATE\nEND\n",
                 "Semantic error, line 7: EVALUATE before PREDICT")
    expect_error(
        # No TRAIN either, or S5 would complain about the order first and the
        # missing target would never be reached.
        'START\nDATA "d.csv"\nFEATURES a\nMODEL DECISION_TREE\nEND\n',
        "Semantic error: TARGET is missing",
    )
    expect_error(BASE + "TRAIN\nPREDICT\nEND\n",
                 "Semantic error: EVALUATE is missing")


def test_table_prints():
    text = format_table(analyze(parse_of("valid.miniml")))
    check("table has a header", text.splitlines()[0].startswith("NAME"), text.splitlines()[0])
    check("table shows split", "split: 0.8" in text)
    check("table shows stages", "trained=yes" in text)


def main():
    for name, function in sorted(globals().items()):
        if name.startswith("test_") and callable(function):
            function()
    return report("semantic")


if __name__ == "__main__":
    sys.exit(main())
