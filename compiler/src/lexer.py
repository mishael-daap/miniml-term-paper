"""Phase 1 — lexical analysis.

Source text in, token list out. Every token carries its category, its lexeme, and
where in the file it came from. The five categories are the ones the notes name:
keyword, identifier, operator, literal, delimiter, plus an EOF marker so the
parser never has to test for the end of the list.

What this module refuses to know: statement order, what a feature is, whether a
model name is allowed. That is phase 3's job. Catch a fault too early here and the
report's error per phase stops being honest.
"""

import re
from dataclasses import dataclass

from .errors import LexicalError

# --- the five categories, plus the end marker --------------------------------

KEYWORD = "KEYWORD"
IDENTIFIER = "IDENTIFIER"
OPERATOR = "OPERATOR"
LITERAL = "LITERAL"
DELIMITER = "DELIMITER"
EOF = "EOF"

# literal sub-kinds, carried in Token.detail
STRING = "string"
NUMERIC = "numeric"

# --- the reserved words ------------------------------------------------------
# The ten statement keywords plus the two model names. A model name is a keyword:
# a reserved word with a special meaning, in the notes' words. Nothing else is
# uppercase, so `train` is an identifier.

KEYWORDS = {
    "START",
    "DATA",
    "FEATURES",
    "TARGET",
    "MODEL",
    "SPLIT",
    "SEED",
    "TRAIN",
    "PREDICT",
    "EVALUATE",
    "END",
    "DECISION_TREE",
    "LOGISTIC_REGRESSION",
}

# The two of those that can follow MODEL. Phase 2 accepts an identifier here as
# well, so a misnamed model reaches phase 3 and gets a semantic message rather
# than a syntax one.
MODEL_NAMES = ("DECISION_TREE", "LOGISTIC_REGRESSION")

# --- the patterns, compiled once --------------------------------------------
# One per class, tried in a fixed order, rather than one giant alternation: the
# order is what makes the error message good and the token table explainable.

_IDENTIFIER_RUN = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
_NUMERIC_LITERAL = re.compile(r"[0-9]+(?:\.[0-9]+)?")

_OPERATORS = {"=": OPERATOR}
_DELIMITERS = {",": DELIMITER}
_BLANKS = " \t"


@dataclass(frozen=True)
class Token:
    """One lexeme, and the category it was put in.

    category — one of the five above, or EOF.
    detail   — "string" or "numeric" for literals, "" for everything else.
    lexeme   — the exact text from the file, "" for EOF.
    line     — 1-based.
    column   — 1-based, counted in characters from the start of the line.
    """

    category: str
    detail: str
    lexeme: str
    line: int
    column: int

    def __str__(self):
        return f"{self.category} {self.lexeme!r} (line {self.line}, col {self.column})"


def tokenize(text):
    """Turn source text into a list of tokens, ending with EOF.

    Raises LexicalError, with the line, on the first character that belongs to no
    pattern.
    """
    tokens = []

    for line_number, line in enumerate(text.splitlines(), start=1):
        position = 0
        end_of_line = len(line)

        while position < end_of_line:
            char = line[position]

            # 1. blanks
            if char in _BLANKS:
                position += 1
                continue

            # 2. comment: the rest of the line is trivia
            if char == "#":
                break

            # 3. numeric literal
            if char.isdigit():
                match = _NUMERIC_LITERAL.match(line, position)
                tokens.append(
                    Token(LITERAL, NUMERIC, match.group(), line_number, position + 1)
                )
                position = match.end()
                continue

            # 4. identifier run, then keyword check
            if char.isalpha() or char == "_":
                match = _IDENTIFIER_RUN.match(line, position)
                word = match.group()
                category = KEYWORD if word in KEYWORDS else IDENTIFIER
                tokens.append(Token(category, "", word, line_number, position + 1))
                position = match.end()
                continue

            # 5. string literal, no escapes, ends at the next quote on this line
            if char == '"':
                closing = line.find('"', position + 1)
                if closing < 0:
                    raise LexicalError("unterminated string", line_number)
                lexeme = line[position : closing + 1]
                tokens.append(
                    Token(LITERAL, STRING, lexeme, line_number, position + 1)
                )
                position = closing + 1
                continue

            # 6. operator and delimiter
            if char in _OPERATORS:
                tokens.append(Token(OPERATOR, "", char, line_number, position + 1))
                position += 1
                continue
            if char in _DELIMITERS:
                tokens.append(Token(DELIMITER, "", char, line_number, position + 1))
                position += 1
                continue

            # 7. nothing matches
            raise LexicalError(f"unexpected character {char!r}", line_number)

    # Newlines are trivia, so EOF sits on the line after the last one.
    tokens.append(Token(EOF, "", "", text.count("\n") + 1, 1))
    return tokens


def format_table(tokens):
    """The token list as an aligned table, for the terminal and for section 4.2.

    Columns are padded to the widest value present, so the table stays aligned
    whatever the file it is given.
    """
    header = ("LINE", "COL", "CATEGORY", "LEXEME")
    rows = [
        (str(t.line), str(t.column), t.category, t.lexeme or "-") for t in tokens
    ]

    widths = [
        max(len(header[i]), *(len(row[i]) for row in rows)) if rows else len(header[i])
        for i in range(4)
    ]

    def line(values):
        return "  ".join(v.ljust(widths[i]) for i, v in enumerate(values)).rstrip()

    output = [line(header), line(tuple("-" * w for w in widths))]
    output.extend(line(row) for row in rows)
    return "\n".join(output)
