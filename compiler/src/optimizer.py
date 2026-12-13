"""Phase 5 — code optimization.

One rule: keep only the last SET_SPLIT and the last SET_SEED. Semantic rule S6 says
the last one wins, so the earlier ones cannot change the result — dropping them is
dead code elimination, and it is provably safe.

What is deliberately not attempted, and why, is in
`ai/features/ir-and-optimizer/spec.md`: this language has no arithmetic, so there is
nothing to constant-fold, no common subexpression to share and no expensive
operation to reduce. The one rule that applies is the one that runs.
"""

from .ir import SET_SEED, SET_SPLIT

DROP_SUPERSEDED = (SET_SPLIT, SET_SEED)


def optimize(instructions):
    """Return a new list with superseded SET_SPLIT/SET_SEED instructions removed.

    Pure: the list handed in is never mutated, so the caller can print the
    before-list afterwards and the screenshot is honest by construction.
    """
    keep = [True] * len(instructions)

    for opcode in DROP_SUPERSEDED:
        positions = [
            index
            for index, instruction in enumerate(instructions)
            if instruction.opcode == opcode
        ]
        for index in positions[:-1]:
            keep[index] = False

    return [
        instruction
        for index, instruction in enumerate(instructions)
        if keep[index]
    ]


def format_before_after(before, after):
    """The two lists side by side, with a gutter marking what was dropped.

    `-` marks an instruction the optimizer removed, `=` marks one that survived.
    Report section 4.7 needs to show the work, not just claim it.
    """
    kept = after
    width = max((len(str(instruction)) for instruction in before), default=0)

    lines = [
        f"{'BEFORE':<{width}}   {'':2} AFTER",
        f"{'-' * width}   {'--'}{'-' * width}",
    ]

    for instruction in before:
        survived = any(instruction is kept_one for kept_one in kept)
        gutter = "=" if survived else "-"
        right = str(instruction) if survived else "(removed)"
        lines.append(f"{str(instruction):<{width}}   {gutter}  {right}")

    if not before:
        lines.append("(no instructions)")

    lines.append("")
    dropped = len(before) - len(after)
    lines.append(f"{len(before)} instructions in, {len(after)} out, {dropped} dropped")
    return "\n".join(lines)
