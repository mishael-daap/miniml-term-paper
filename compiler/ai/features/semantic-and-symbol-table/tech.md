# Technical Plan: semantic-and-symbol-table

## Components

| File | Job |
| --- | --- |
| `src/symbols.py` | `SymbolTable` dataclass: one entry per name, plus the three stage flags, plus `format_table`. |
| `src/semantic.py` | `analyze(program) -> SymbolTable`, the six checks, and the message for each. |
| `src/cli.py` | New `--symbols` flag. |
| `tests/test_semantic.py` | One case per check, each asserting the exact message and line. |

## Data Model

```python
@dataclass
class Entry:
    name: str        # "students.csv", "passed", "DECISION_TREE"
    kind: str        # dataset | feature | target | model | split | seed
    line: int

@dataclass
class SymbolTable:
    dataset: str | None = None
    features: list[str] = field(default_factory=list)
    target: str | None = None
    model: str | None = None
    split: float = 0.8
    seed: int = 42
    lines: dict[str, int] = field(default_factory=dict)   # field name -> source line
    trained: bool = False
    predicted: bool = False
    evaluated: bool = False
    entries: list[Entry] = field(default_factory=list)
```

## Flow

`Program` → walk statements in order → each statement either fills the table or raises →
`SymbolTable` → `format_table` (section 4.5) or `ir.build` (phase 4).

The walk is one `for` loop with a small dispatch on node type, and a local `seen` dict holding the
line each command was first seen on, which is what S2 and S5 quote.

## Notes

- **Checks run in source order, not in check order.** A program with a duplicate feature on line 3
  and a bad model on line 8 reports the feature first, because that is what a human reading the file
  would hit first.
- **Order checks are stateful, not sorted afterwards.** `TRAIN` sets `trained`; `PREDICT` with
  `trained` false raises. This is what lets the message say `PREDICT before TRAIN` and quote the
  right line.
- **`SPLIT`/`SEED` repeat legally**, so the table simply overwrites, and the superseded instructions
  stay in the IR for phase 5 to remove. No warning: this is by design, not sloppiness.
- **Numbers parsed with `float()`/`int()` and wrapped.** A `ValueError` from Python must never
  escape as a Python traceback; it becomes `Semantic error, line n: SEED must be a whole number`.
- **The symbol table is returned, not printed**, so phase 6 can read `split` and `seed` without
  re-parsing anything.
