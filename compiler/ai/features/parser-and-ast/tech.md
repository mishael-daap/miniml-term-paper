# Technical Plan: parser-and-ast

## Components

| File | Job |
| --- | --- |
| `src/ast_nodes.py` | One frozen dataclass per node, all carrying `line`. `Program` holds the list. |
| `src/parser.py` | `parse(tokens) -> Program`, `format_tree(program) -> str`, and one `_parse_*` method per grammar rule. |
| `src/cli.py` | New `--ast` flag: tokenise, parse, print the tree. |
| `tests/test_parser.py` | The expected node list for `valid.miniml`, the exact error for `broken-2`, and the rule that `-3` and `-4` parse. |

## Data Model

```python
@dataclass(frozen=True)
class Program:    statements: list
@dataclass(frozen=True)
class Data:       filename: str;      line: int
@dataclass(frozen=True)
class Features:   names: list[str];   line: int
@dataclass(frozen=True)
class Target:     name: str;          line: int
@dataclass(frozen=True)
class Model:      name: str;          line: int
@dataclass(frozen=True)
class Split:      value: str;         line: int
@dataclass(frozen=True)
class Seed:       value: str;         line: int
@dataclass(frozen=True)
class Train:      line: int
@dataclass(frozen=True)
class Predict:    line: int
@dataclass(frozen=True)
class Evaluate:   line: int
```

`Split.value` and `Seed.value` are the lexeme text. Phase 3 converts and range-checks them.

## Flow

`tokens` → `Parser(tokens)` → `_program()` → `while not END: _statement()` → each rule consumes its
own tokens → `Program(statements)`.

The parser holds one cursor over the token list and three helpers: `peek()`, `advance()`, and
`expect(category, lexeme=None)` which raises `SyntaxError(expected, line)` on a mismatch.

## Notes

- **Position-based, not a token class per rule.** `expect(LITERAL, detail="string")` for a filename,
  `expect(IDENTIFIER)` for a name. Keeps one error-formatting function.
- **`format_tree` is pure** — takes a `Program`, returns a string. The CLI does the printing, the
  tests can compare strings.
- **The tree prints literals as text**, with the original quotes on the filename, so the screenshot
  shows what the student actually typed.
- **Nodes are frozen dataclasses**, so a later phase cannot quietly mutate the tree it was handed.
- **`--ast` implies `--tokens` ran first**; there is no partial-pipeline flag soup. One flag, one
  stop point, and the full compile arrives at feature 6.
