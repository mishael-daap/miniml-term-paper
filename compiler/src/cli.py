"""Command line for the MiniML compiler.

    python3 minimlc.py samples/valid.miniml              compile, write the .py
    python3 minimlc.py samples/valid.miniml --run        compile and run it
    python3 minimlc.py samples/valid.miniml --tokens     phase 1 only, token table
    python3 minimlc.py samples/valid.miniml --ast        phase 2 only, syntax tree
    python3 minimlc.py samples/valid.miniml --symbols    phase 3 only, symbol table
    python3 minimlc.py samples/valid.miniml --ir         phases 4 and 5, before/after

One flag, one stop point. Every failure is one line with a line number — never a
traceback, because a traceback on a projector reads as a broken program.
"""

import argparse
from pathlib import Path

from .codegen import generate
from .errors import CompilerError
from .ir import build, format_list
from .lexer import format_table, tokenize
from .optimizer import format_before_after, optimize
from .parser import format_tree, parse
from .runner import run
from .semantic import analyze
from .symbols import format_table as format_symbol_table


def build_parser():
    parser = argparse.ArgumentParser(
        prog="minimlc",
        description="Compile a MiniML program into Python.",
    )
    parser.add_argument("source", help="a .miniml file")

    stops = parser.add_mutually_exclusive_group()
    stops.add_argument(
        "--tokens", action="store_true", help="stop after phase 1 and print the tokens"
    )
    stops.add_argument(
        "--ast", action="store_true", help="stop after phase 2 and print the tree"
    )
    stops.add_argument(
        "--symbols",
        action="store_true",
        help="stop after phase 3 and print the symbol table",
    )
    stops.add_argument(
        "--ir",
        action="store_true",
        help="stop after phase 5 and print the instructions before and after",
    )

    parser.add_argument(
        "--run", action="store_true", help="run the generated program afterwards"
    )
    parser.add_argument(
        "--out", default=None, help="write the Python here instead of beside the source"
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


PHASES = {
    1: "lexical analysis",
    2: "syntax analysis",
    3: "semantic analysis",
    4: "intermediate code",
    5: "code optimization",
    6: "code generation",
}


def _step(number, detail):
    print(f"[{number}/6] {PHASES[number]:<20} ok   {detail}")


def main(argv=None):
    args = build_parser().parse_args(argv)
    text = read_source(args.source)

    # A stop flag already produces its own output, so the progress lines only
    # appear on a full compile. On a full compile every phase reports, so a
    # failure names the phase it happened in instead of falling out silently.
    report_steps = not (args.tokens or args.ast or args.symbols or args.ir)
    phase = 1

    try:
        tokens = tokenize(text)
        if report_steps:
            _step(phase, f"{len(tokens) - 1} tokens")
        if args.tokens:
            print(format_table(tokens))
            return 0

        phase = 2
        program = parse(tokens)
        if report_steps:
            _step(phase, f"{len(program.statements)} statements")
        if args.ast:
            print(format_tree(program))
            return 0

        phase = 3
        table = analyze(program)
        if report_steps:
            _step(phase, f"target '{table.target}', model {table.model}")
        if args.symbols:
            print(format_symbol_table(table))
            return 0

        phase = 4
        instructions = build(program)
        if report_steps:
            _step(phase, f"{len(instructions)} instructions")

        phase = 5
        optimized = optimize(instructions)
        if report_steps:
            _step(phase, f"{len(instructions) - len(optimized)} removed")
        if args.ir:
            print(format_before_after(instructions, optimized))
            return 0

        phase = 6
        source = generate(optimized, table, args.source)

    except CompilerError as error:
        if report_steps:
            print(f"[{phase}/6] {PHASES[phase]:<20} {error}")
        else:
            print(error)
        return 1

    destination = Path(args.out) if args.out else Path(args.source).with_suffix(".py")
    destination.write_text(source, encoding="utf-8")
    if report_steps:
        _step(phase, f"{destination.name}")
    else:
        print(f"{destination} written")

    if args.run:
        return run(destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
