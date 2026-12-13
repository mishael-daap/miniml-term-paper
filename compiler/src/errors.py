"""Compiler errors, one type per phase.

Every error the compiler raises is one of these, and every one prints as a single
line:

    Lexical error, line 2: unexpected character '@'

Never a Python traceback. The report's error screenshots in sections 4.2 to 4.10
depend on this, and so does a live defence, because a traceback on screen reads as
a broken program rather than a caught mistake.

Python has its own SyntaxError. Ours shadows it on purpose: modules that raise
syntax errors import SyntaxError from here, so `raise SyntaxError(...)` always
means a MiniML syntax error and never Python's.
"""


class CompilerError(Exception):
    """Base for every error this compiler reports.

    stage  — the phase that caught it: Lexical, Syntax, Semantic.
    line   — the source line, 1-based. None only if the error has no position.
    message — the rest of the line, lowercase, no full stop.
    """

    stage = "Compiler"

    def __init__(self, message, line=None):
        self.message = message
        self.line = line
        super().__init__(message)

    def __str__(self):
        if self.line is None:
            return f"{self.stage} error: {self.message}"
        return f"{self.stage} error, line {self.line}: {self.message}"


class LexicalError(CompilerError):
    """Phase 1 could not make a token out of the text."""

    stage = "Lexical"


class SyntaxError(CompilerError):  # noqa: A001 - deliberately shadows the builtin
    """Phase 2 could not fit the tokens to the grammar."""

    stage = "Syntax"


class SemanticError(CompilerError):
    """Phase 3 found tokens in a legal order that still do not make sense."""

    stage = "Semantic"
