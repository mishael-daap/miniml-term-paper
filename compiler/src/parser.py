"""Phase 2 — syntax analysis.

Tokens in, syntax tree out. Recursive descent, one method per rule in
`spec/miniml.ebnf`, so the code and the grammar have the same shape and report
section 4.3 can be read next to `spec/miniml.ebnf` line for line.

What this phase deliberately does not do: semantic checks. `MODEL FOO` parses,
because `FOO` is an identifier and the grammar accepts an identifier there. Phase 3
is what rejects it. Catch it here and the report's one-error-per-phase stops being
honest.
"""

from . import ast_nodes as nodes
from .errors import SyntaxError
from .lexer import (
    DELIMITER,
    EOF,
    IDENTIFIER,
    KEYWORD,
    LITERAL,
    MODEL_NAMES,
    NUMERIC,
    OPERATOR,
    STRING,
)


def parse(tokens):
    """Turn a token list into a Program. Raises SyntaxError on the first fault."""
    return Parser(tokens).program()


class Parser:
    def __init__(self, tokens):
        self.tokens = list(tokens)
        self.position = 0

    # --- cursor ------------------------------------------------------------

    def peek(self):
        return self.tokens[self.position]

    def advance(self):
        token = self.tokens[self.position]
        self.position += 1
        return token

    def at_keyword(self, lexeme):
        token = self.peek()
        return token.category == KEYWORD and token.lexeme == lexeme

    def expect_keyword(self, lexeme):
        if not self.at_keyword(lexeme):
            raise SyntaxError(f"expected {lexeme}", self.peek().line)
        return self.advance()

    def expect(self, category, description, detail=None):
        """Take the next token if it matches, otherwise fail with `description`.

        `description` is the tail of the message, so the vocabulary in spec.md is
        the vocabulary in the output: "expected a name after TARGET".
        """
        token = self.peek()
        if token.category != category or (detail and token.detail != detail):
            raise SyntaxError(f"expected {description}", token.line)
        return self.advance()

    # --- rules -------------------------------------------------------------

    def program(self):
        self.expect_keyword("START")
        statements = []

        while not self.at_keyword("END"):
            if self.peek().category == EOF:
                # The file ran out. Blame the line the file ended on.
                raise SyntaxError("expected END", self.peek().line)
            statements.append(self.statement())

        self.advance()  # END

        if self.peek().category != EOF:
            raise SyntaxError("expected end of file", self.peek().line)

        return nodes.Program(tuple(statements))

    def statement(self):
        token = self.peek()
        if token.category != KEYWORD:
            raise SyntaxError("expected a statement keyword", token.line)

        handler = self.STATEMENTS.get(token.lexeme)
        if handler is None:
            raise SyntaxError("expected a statement keyword", token.line)
        return handler(self)

    def data(self):
        keyword = self.expect_keyword("DATA")
        filename = self.expect(LITERAL, "a filename after DATA", detail=STRING)
        return nodes.Data(filename.lexeme[1:-1], keyword.line)

    def features(self):
        keyword = self.expect_keyword("FEATURES")
        names = [self.expect(IDENTIFIER, "a name after FEATURES").lexeme]

        while self.peek().category == DELIMITER:
            self.advance()
            names.append(self.expect(IDENTIFIER, "a name after ','").lexeme)

        return nodes.Features(tuple(names), keyword.line)

    def target(self):
        keyword = self.expect_keyword("TARGET")
        name = self.expect(IDENTIFIER, "a name after TARGET")
        return nodes.Target(name.lexeme, keyword.line)

    def model(self):
        keyword = self.expect_keyword("MODEL")
        # Two model names are keywords, so they arrive as KEYWORD tokens; anything
        # else has to be an identifier, and phase 3 decides whether it is a model we
        # support. Both routes end in the same node.
        token = self.peek()
        if token.category == IDENTIFIER or (
            token.category == KEYWORD and token.lexeme in MODEL_NAMES
        ):
            self.advance()
        else:
            raise SyntaxError("expected a model name after MODEL", token.line)
        return nodes.Model(token.lexeme, keyword.line)

    def split(self):
        keyword = self.expect_keyword("SPLIT")
        self.expect(OPERATOR, "'='", )
        value = self.expect(LITERAL, "a number after '='", detail=NUMERIC)
        return nodes.Split(value.lexeme, keyword.line)

    def seed(self):
        keyword = self.expect_keyword("SEED")
        self.expect(OPERATOR, "'='")
        value = self.expect(LITERAL, "a number after '='", detail=NUMERIC)
        return nodes.Seed(value.lexeme, keyword.line)

    def train(self):
        keyword = self.expect_keyword("TRAIN")
        return nodes.Train(keyword.line)

    def predict(self):
        keyword = self.expect_keyword("PREDICT")
        return nodes.Predict(keyword.line)

    def evaluate(self):
        keyword = self.expect_keyword("EVALUATE")
        return nodes.Evaluate(keyword.line)

    STATEMENTS = {
        "DATA": data,
        "FEATURES": features,
        "TARGET": target,
        "MODEL": model,
        "SPLIT": split,
        "SEED": seed,
        "TRAIN": train,
        "PREDICT": predict,
        "EVALUATE": evaluate,
    }


# --- printing ---------------------------------------------------------------


def describe(node):
    """One line of the tree, without indentation."""
    name = type(node).__name__

    if isinstance(node, nodes.Data):
        return f'Data "{node.filename}" (line {node.line})'
    if isinstance(node, nodes.Features):
        return f"Features {', '.join(node.names)} (line {node.line})"
    if isinstance(node, nodes.Target):
        return f"Target {node.name} (line {node.line})"
    if isinstance(node, nodes.Model):
        return f"Model {node.name} (line {node.line})"
    if isinstance(node, nodes.Split):
        return f"Split {node.value} (line {node.line})"
    if isinstance(node, nodes.Seed):
        return f"Seed {node.value} (line {node.line})"
    return f"{name} (line {node.line})"


def format_tree(program):
    """The tree as text: Program at the top, one indented line per statement."""
    lines = ["Program"]
    lines.extend(f"  {describe(statement)}" for statement in program.statements)
    return "\n".join(lines)
