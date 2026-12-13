# Feature: ir-and-optimizer

## Purpose

Turn the tree into a flat list of instructions, then run one pass that removes instructions which
cannot affect the result. Two phases in one feature, because the optimizer reads exactly what the IR
builder writes. Report sections 4.6 and 4.7.

## User Flow

1. `python3 minimlc.py --ir samples/valid.miniml` prints the nine instructions, one per line, each
   with its source line.
2. On `samples/redundant.miniml` the same command prints the list **before** and **after**, side by
   side, with the dropped instructions marked.
3. A builder screenshots that pair for section 4.7.

## Rules

### The instruction set

One opcode per command, operands as a tuple, plus the source line:

| Opcode | Operands | From |
| --- | --- | --- |
| `LOAD_DATA` | `(filename,)` | `DATA` |
| `SELECT_FEATURES` | `(name, name, ...)` | `FEATURES` |
| `SET_TARGET` | `(name,)` | `TARGET` |
| `SET_MODEL` | `(model,)` | `MODEL` |
| `SET_SPLIT` | `(value,)` | `SPLIT` |
| `SET_SEED` | `(value,)` | `SEED` |
| `TRAIN` | `()` | `TRAIN` |
| `PREDICT` | `()` | `PREDICT` |
| `EVALUATE` | `()` | `EVALUATE` |

The IR is **not** three-address code, and `architecture.md` says why: this language has no
expressions, so there are no temporaries to number. It is still a hardware-neutral middle form that
the optimizer can rewrite and the generator can lower, which is the point of an IR.

### What the optimizer removes

One thing only: **superseded `SET_SPLIT` and `SET_SEED` instructions**. If either appears twice, the
earlier one cannot change the result, because semantic rule S6 declares the last one the winner. That
is dead code elimination, and the notes' term is the one used in the report.

An "instructions after `EVALUATE`" rule was considered and dropped: semantic rule S5 already forbids
anything but `DATA` after `EVALUATE`, and a second `DATA` would make the symbol table disagree with
the IR about which file is loaded. One rule that is provably safe beats two where one is unreachable.

Nothing else is considered. No constant folding — there is no arithmetic to fold, which is exactly
why the notes' first optimization example does not apply here. No common subexpression elimination
and no strength reduction, for the same reason. The report says so in one sentence rather than
pretending.

The pass must be provably safe: it only drops an instruction whose removal cannot change the final
accuracy. The one rule above meets that test and nothing else is attempted.

## Acceptance Criteria

- [ ] `samples/valid.miniml` produces exactly 9 instructions, `LOAD_DATA` first, `EVALUATE` last, and
      the optimizer changes nothing.
- [ ] `samples/redundant.miniml` (new fixture: two `SPLIT`, two `SEED`) loses exactly 2 instructions,
      and both lists print side by side.
- [ ] Every instruction keeps its source line, so the after-list can say what went.
- [ ] The printed before/after pair is aligned and stable enough to screenshot.
- [ ] The optimizer is a pure function: same list in, same list out, input not mutated.
- [ ] A program with nothing to remove prints an unchanged after-list and does not crash.
