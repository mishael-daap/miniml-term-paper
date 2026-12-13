"""Shared bits for the per-phase checks.

Each test file is runnable on its own — `python3 tests/test_parser.py` — with no
framework and nothing to install, because the handout's environment is Colab or VS
Code and a demonstration cannot depend on pip.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "samples"

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

_checks = 0
_failures = []


def check(name, condition, detail=""):
    global _checks
    _checks += 1
    if not condition:
        _failures.append(f"{name}{': ' + str(detail) if detail else ''}")


def fail(message):
    _failures.append(message)


def sample(name):
    """The text of a sample program."""
    return (SAMPLES / name).read_text(encoding="utf-8")


def tokens_of(name):
    from src.lexer import tokenize

    return tokenize(sample(name))


def parse_of(name):
    from src.parser import parse

    return parse(tokens_of(name))


def report(label):
    """Print the result and return an exit code."""
    if _failures:
        print(f"FAILED — {len(_failures)} of {_checks} checks in {label}")
        for failure in _failures:
            print(f"  - {failure}")
        return 1

    print(f"ok — {_checks} checks passed in {label}")
    return 0
