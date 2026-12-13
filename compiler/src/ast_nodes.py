"""The syntax tree.

One frozen dataclass per grammar rule. Every node carries the source line it came
from, because phase 3 and phase 4 both have to name a line when they object to
something.

Literal values stay as the text the student typed — `Split.value` is `"0.8"`, not
`0.8`. Converting and range-checking is phase 3's job, not the parser's, and the
tree printout then shows the source as written.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Program:
    statements: tuple


@dataclass(frozen=True)
class Data:
    filename: str  # without the surrounding quotes
    line: int


@dataclass(frozen=True)
class Features:
    names: tuple
    line: int


@dataclass(frozen=True)
class Target:
    name: str
    line: int


@dataclass(frozen=True)
class Model:
    name: str
    line: int


@dataclass(frozen=True)
class Split:
    value: str  # the lexeme, e.g. "0.8"
    line: int


@dataclass(frozen=True)
class Seed:
    value: str  # the lexeme, e.g. "42"
    line: int


@dataclass(frozen=True)
class Train:
    line: int


@dataclass(frozen=True)
class Predict:
    line: int


@dataclass(frozen=True)
class Evaluate:
    line: int


# Every node type, in the order the grammar lists them. Phase 3 and the tree
# printer both walk this list, so adding a statement means adding it here.
NODE_TYPES = (Data, Features, Target, Model, Split, Seed, Train, Predict, Evaluate)
