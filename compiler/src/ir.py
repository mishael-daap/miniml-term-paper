"""Phase 4 — intermediate code generation.

The tree becomes a flat list of instructions, one per command, each remembering the
line it came from. Values stay as text: the generator writes Python source, so
converting `0.8` to a float here and back again is a rounding risk for nothing.

This is not three-address code. MiniML has no expressions, so there are no
temporaries to number — `architecture.md` records that decision and why it is not a
mistake. What it shares with TAC is the point: a hardware-neutral middle form the
optimizer can rewrite and the generator can lower.
"""

from dataclasses import dataclass

from . import ast_nodes as nodes

LOAD_DATA = "LOAD_DATA"
SELECT_FEATURES = "SELECT_FEATURES"
SET_TARGET = "SET_TARGET"
SET_MODEL = "SET_MODEL"
SET_SPLIT = "SET_SPLIT"
SET_SEED = "SET_SEED"
TRAIN = "TRAIN"
PREDICT = "PREDICT"
EVALUATE = "EVALUATE"


@dataclass(frozen=True)
class Instruction:
    opcode: str
    operands: tuple
    line: int

    def __str__(self):
        if not self.operands:
            return f"{self.opcode:<16}{self.line:>3}"
        shown = " ".join(str(item) for item in self.operands)
        return f"{self.opcode:<16}{self.line:>3}   {shown}"


def build(program):
    """Program tree to instruction list, in source order."""
    instructions = []

    for statement in program.statements:
        line = statement.line

        if isinstance(statement, nodes.Data):
            instructions.append(Instruction(LOAD_DATA, (statement.filename,), line))
        elif isinstance(statement, nodes.Features):
            instructions.append(
                Instruction(SELECT_FEATURES, tuple(statement.names), line)
            )
        elif isinstance(statement, nodes.Target):
            instructions.append(Instruction(SET_TARGET, (statement.name,), line))
        elif isinstance(statement, nodes.Model):
            instructions.append(Instruction(SET_MODEL, (statement.name,), line))
        elif isinstance(statement, nodes.Split):
            instructions.append(Instruction(SET_SPLIT, (statement.value,), line))
        elif isinstance(statement, nodes.Seed):
            instructions.append(Instruction(SET_SEED, (statement.value,), line))
        elif isinstance(statement, nodes.Train):
            instructions.append(Instruction(TRAIN, (), line))
        elif isinstance(statement, nodes.Predict):
            instructions.append(Instruction(PREDICT, (), line))
        elif isinstance(statement, nodes.Evaluate):
            instructions.append(Instruction(EVALUATE, (), line))

    return instructions


def format_list(instructions):
    """The instruction list as text, for report section 4.6."""
    if not instructions:
        return "(no instructions)"
    return "\n".join(str(instruction) for instruction in instructions)
