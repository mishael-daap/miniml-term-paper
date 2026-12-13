#!/usr/bin/env python3
"""MiniML compiler — entry point.

    python3 minimlc.py --tokens samples/valid.miniml

Six phases live in src/, one module each. This file only hands over to src/cli.py.
"""

from src.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
