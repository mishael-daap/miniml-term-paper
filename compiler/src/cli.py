"""Command line for the MiniML compiler.

For now it does one thing: `--tokens FILE`, which prints the token table from
phase 1. The full pipeline gets wired in at feature 6, and this file is where that
switch goes, so `minimlc.py` stays a two-line launcher.
"""

import argparse
import sys

from .errors import CompilerError
from .lexer import format_table, tokenize


def build_parser():
    parser = argparse.ArgumentParser(
        prog="minimlc",
        description="Compile a MiniML program. Currently prints its tokens.",
    )
    parser.add_argument("source", help="a .miniml file")
    parser.add_argument(
        "--tokens",
        action="store_true",
        help="stop after lexical analysis and print the token table",
    )
    return parser


def read_source(path):
    """Read the file as UTF-8 text. A missing file is an error, not a traceback."""
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read()
    except OSError as error:
        print(f"Compiler error: cannot read {path}: {error.strerror}")
        raise SystemExit(1)


def main(argv=None):
    args = build_parser().parse_args(argv)
    text = read_source(args.source)

    try:
        tokens = tokenize(text)
    except CompilerError as error:
        # One line, no traceback. This is what the report screenshots.
        print(error)
        return 1

    if args.tokens:
        print(format_table(tokens))
        return 0

    print("Compiler error: only --tokens is wired up so far")
    return 1


if __name__ == "__main__":
    sys.exit(main())
