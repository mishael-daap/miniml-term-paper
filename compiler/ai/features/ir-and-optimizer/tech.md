# Technical Plan: ir-and-optimizer

## Components

| File | Job |
| --- | --- |
| `src/ir.py` | `Instruction` dataclass, `build(program) -> list[Instruction]`, `format_list`. |
| `src/optimizer.py` | `optimize(instructions) -> list[Instruction]`, purely functional. |
| `src/cli.py` | New `--ir` flag: build, optimize, print before and after. |
| `tests/test_ir.py`, `tests/test_optimizer.py` | Instruction lists compared exactly; dropped counts asserted. |
| `samples/redundant.miniml` | New fixture, the only sample with anything to optimize away. |

## Data Model

```python
@dataclass(frozen=True)
class Instruction:
    opcode: str          # LOAD_DATA | SELECT_FEATURES | ... | EVALUATE
    operands: tuple      # (filename,) ("a", "b") () ...
    line: int
```

```python
SET_SPLIT ('0.8',) line 9
SELECT_FEATURES ('attendance', 'reading_hours', 'study_groups') line 6
EVALUATE () line 13
```

## Flow

`Program` → `build` → `[Instruction]` → `optimize` → `[Instruction]` → `codegen.generate` (phase 6).
The IR is also what `format_list` prints for sections 4.6 and 4.7.

## Notes

- **Operands stay as text** (`'0.8'`, not `0.8`). The generator writes source text, so converting
  twice is wasted work and a rounding risk.
- **Duplicate detection is by opcode for the `SET_*` group only.** `TRAIN` twice is not dropped —
  semantic analysis already owns command order, and a second `TRAIN` would be a program that trains
  twice, which is a different complaint.
- **The optimizer returns a new list.** The before-list is printed from the original, so the
  screenshot is honest by construction.
- **`samples/redundant.miniml` must pass semantic analysis.** That is the point: legal program,
  wasteful instructions, and the pass is allowed to clean them because semantic analysis declared the
  last `SPLIT` the winner.
- **Dropped instructions are reported, not just removed** — `format_before_after` marks each removed
  line with a `-` in the gutter and each survivor with `=`, so section 4.7 shows work rather than a
  claim.
