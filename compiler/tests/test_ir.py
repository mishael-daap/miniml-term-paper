"""Checks for phases 4 and 5, the instruction list and the optimization pass.

    python3 tests/test_ir.py
    python3 tests/test_optimizer.py
"""

import sys

from helpers import check, fail, parse_of, report

from src.ir import (
    EVALUATE,
    LOAD_DATA,
    PREDICT,
    SELECT_FEATURES,
    SET_MODEL,
    SET_SEED,
    SET_SPLIT,
    SET_TARGET,
    TRAIN,
    Instruction,
    build,
    format_list,
)
from src.optimizer import format_before_after, optimize


# --- phase 4 -----------------------------------------------------------------


def test_valid_instruction_list():
    instructions = build(parse_of("valid.miniml"))
    check("count", len(instructions) == 9, len(instructions))
    check(
        "opcodes",
        [i.opcode for i in instructions]
        == [
            LOAD_DATA,
            SELECT_FEATURES,
            SET_TARGET,
            SET_MODEL,
            SET_SPLIT,
            SET_SEED,
            TRAIN,
            PREDICT,
            EVALUATE,
        ],
    )
    check("first is LOAD_DATA", instructions[0].operands == ("students.csv",))
    check(
        "features operand",
        instructions[1].operands == ("attendance", "reading_hours", "study_groups"),
        instructions[1].operands,
    )
    check("last is EVALUATE", instructions[-1].opcode == EVALUATE)
    check("lines carried", all(i.line > 0 for i in instructions))
    check("values stay as text", instructions[4].operands == ("0.8",))


def test_list_prints():
    text = format_list(build(parse_of("valid.miniml")))
    check("one line per instruction", len(text.splitlines()) == 9, len(text.splitlines()))


# --- phase 5 -----------------------------------------------------------------


def test_valid_is_unchanged():
    instructions = build(parse_of("valid.miniml"))
    optimized = optimize(instructions)
    check("nothing dropped from valid", len(optimized) == len(instructions))
    check("same order", [i.opcode for i in optimized] == [i.opcode for i in instructions])


def test_redundant_loses_two():
    instructions = build(parse_of("redundant.miniml"))
    optimized = optimize(instructions)

    check("two dropped", len(instructions) - len(optimized) == 2, len(instructions) - len(optimized))
    check("nothing dropped from valid", len(optimized) == 9, len(optimized))

    splits = [i for i in optimized if i.opcode == SET_SPLIT]
    seeds = [i for i in optimized if i.opcode == SET_SEED]
    check("one split survives", len(splits) == 1, len(splits))
    check("the last split survives", splits[0].operands == ("0.8",), splits[0].operands)
    check("one seed survives", len(seeds) == 1, len(seeds))
    check("the last seed survives", seeds[0].operands == ("42",), seeds[0].operands)


def test_optimizer_is_pure():
    instructions = build(parse_of("redundant.miniml"))
    before = list(instructions)
    optimized = optimize(instructions)
    check("input list untouched", instructions == before)
    check("input length untouched", len(instructions) == len(before))
    check("new list returned", optimized is not instructions)


def test_nothing_to_do():
    program = parse_of("valid.miniml")
    check("empty list is fine", optimize([]) == [])
    empty_text = format_before_after([], optimize([]))
    check("empty pair prints something", "no instructions" in empty_text)


def test_before_after_marks_drops():
    instructions = build(parse_of("redundant.miniml"))
    text = format_before_after(instructions, optimize(instructions))
    check("marks a drop", "-  (removed)" in text)
    check("marks survivors", "=  " in text)
    check("counts the drop", "2 dropped" in text, text.splitlines()[-1])


def main():
    for name, function in sorted(globals().items()):
        if name.startswith("test_") and callable(function):
            function()
    return report("ir and optimizer")


if __name__ == "__main__":
    sys.exit(main())
