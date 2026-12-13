"""The symbol table.

The compiler's address book: one row per name the program declared, and the three
stage flags. Filled during semantic analysis, printed for report section 4.5, and
read by code generation for the two values that have defaults (`split`, `seed`).

Everything else in code generation comes from the optimized instruction list,
because after phase 5 the IR is the truth about what the program does.
"""

from dataclasses import dataclass, field

DATASET = "dataset"
FEATURE = "feature"
TARGET = "target"
MODEL = "model"
SETTING = "setting"


@dataclass(frozen=True)
class Entry:
    name: str
    kind: str
    line: int


@dataclass
class SymbolTable:
    dataset: str | None = None
    features: list = field(default_factory=list)
    target: str | None = None
    model: str | None = None
    split: float = 0.8
    seed: int = 42

    trained: bool = False
    predicted: bool = False
    evaluated: bool = False

    entries: list = field(default_factory=list)

    def add(self, name, kind, line):
        self.entries.append(Entry(name, kind, line))

    def line_of(self, kind):
        """The line the first entry of this kind was declared on, or None."""
        for entry in self.entries:
            if entry.kind == kind:
                return entry.line
        return None

    def stages(self):
        """The three flags, as words, for the table."""
        return [
            ("trained", self.trained),
            ("predicted", self.predicted),
            ("evaluated", self.evaluated),
        ]


def format_table(table):
    """The symbol table as an aligned block, for report section 4.5."""
    rows = [("NAME", "KIND", "LINE")]
    rows.extend((entry.name, entry.kind, str(entry.line)) for entry in table.entries)

    widths = [
        max(len(row[index]) for row in rows) for index in range(len(rows[0]))
    ]

    lines = [
        "  ".join(value.ljust(widths[index]) for index, value in enumerate(row)).rstrip()
        for row in rows
    ]
    lines.insert(1, "  ".join("-" * width for width in widths))

    lines.append("")
    lines.append(f"split: {table.split}    seed: {table.seed}")
    lines.append(
        "stages: "
        + ", ".join(f"{name}={'yes' if done else 'no'}" for name, done in table.stages())
    )
    return "\n".join(lines)
