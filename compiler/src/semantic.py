"""Phase 3 — semantic analysis.

The checks the parser cannot make. Six of them, one message each, and the first
failure stops the walk:

    S1  DATA before anything that needs it
    S2  TARGET set exactly once
    S3  features non-empty, no duplicates, target not among them
    S4  MODEL is DECISION_TREE or LOGISTIC_REGRESSION
    S5  order: SPLIT/SEED before TRAIN, TARGET before TRAIN,
        TRAIN before PREDICT, PREDICT before EVALUATE
    S6  SPLIT is 0 < n < 1, SEED is a whole number >= 0

The walk is in source order, so the message quotes the first thing a human reading
the file would hit.

It never opens the CSV. The compiler checks the program; the generated Python meets
the data.
"""

from . import ast_nodes as nodes
from .errors import SemanticError
from .symbols import DATASET, FEATURE, MODEL, SETTING, TARGET, SymbolTable

from .lexer import MODEL_NAMES as SUPPORTED_MODELS


def analyze(program):
    """Walk the tree and return a SymbolTable, or raise SemanticError."""
    table = SymbolTable()
    target_line = None

    for statement in program.statements:
        line = statement.line

        # S1 — the dataset must exist before anything that needs it
        if not isinstance(statement, nodes.Data) and table.dataset is None:
            keyword = _keyword_of(statement)
            raise SemanticError(f"DATA must come before {keyword}", line)

        if isinstance(statement, nodes.Data):
            table.dataset = statement.filename
            table.add(statement.filename, DATASET, line)

        elif isinstance(statement, nodes.Features):
            for name in statement.names:
                if name in table.features:
                    raise SemanticError(f"duplicate feature '{name}'", line)
                if name == table.target:
                    raise SemanticError(
                        f"target '{name}' cannot also be a feature", line
                    )
                table.features.append(name)
                table.add(name, FEATURE, line)

        elif isinstance(statement, nodes.Target):
            if target_line is not None:
                raise SemanticError(f"TARGET already set on line {target_line}", line)
            if statement.name in table.features:
                raise SemanticError(
                    f"target '{statement.name}' cannot also be a feature", line
                )
            table.target = statement.name
            target_line = line
            table.add(statement.name, TARGET, line)

        elif isinstance(statement, nodes.Model):
            if statement.name not in SUPPORTED_MODELS:
                raise SemanticError(
                    f"unknown model '{statement.name}' "
                    f"(expected DECISION_TREE or LOGISTIC_REGRESSION)",
                    line,
                )
            table.model = statement.name
            table.add(statement.name, MODEL, line)

        elif isinstance(statement, nodes.Split):
            if table.trained:
                raise SemanticError("SPLIT after TRAIN", line)
            value = _as_float(statement.value, line, "SPLIT must be a number")
            if not 0 < value < 1:
                raise SemanticError("SPLIT must be between 0 and 1", line)
            table.split = value
            table.add(statement.value, SETTING, line)

        elif isinstance(statement, nodes.Seed):
            if table.trained:
                raise SemanticError("SEED after TRAIN", line)
            value = _as_int(statement.value, line)
            if value < 0:
                raise SemanticError("SEED must be zero or more", line)
            table.seed = value
            table.add(statement.value, SETTING, line)

        elif isinstance(statement, nodes.Train):
            if table.target is None:
                raise SemanticError("TARGET must come before TRAIN", line)
            table.trained = True

        elif isinstance(statement, nodes.Predict):
            if not table.trained:
                raise SemanticError("PREDICT before TRAIN", line)
            table.predicted = True

        elif isinstance(statement, nodes.Evaluate):
            if not table.predicted:
                raise SemanticError("EVALUATE before PREDICT", line)
            table.evaluated = True

    # S2 — the target was never set at all
    if table.target is None:
        raise SemanticError("TARGET is missing")

    # the three commands the run cannot do without
    for done, name in (
        (table.trained, "TRAIN"),
        (table.predicted, "PREDICT"),
        (table.evaluated, "EVALUATE"),
    ):
        if not done:
            raise SemanticError(f"{name} is missing")

    return table


# --- helpers ----------------------------------------------------------------


def _keyword_of(statement):
    """The uppercase word that starts this statement, for S1's message."""
    name = type(statement).__name__.upper()
    return "MODEL" if name == "MODEL" else name


def _as_float(text, line, message):
    try:
        return float(text)
    except (TypeError, ValueError):
        raise SemanticError(message, line) from None


def _as_int(text, line):
    """A whole number, or SEED must be a whole number."""
    try:
        return int(text)
    except (TypeError, ValueError):
        raise SemanticError("SEED must be a whole number", line) from None
