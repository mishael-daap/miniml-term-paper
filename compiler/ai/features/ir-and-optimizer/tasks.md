# Tasks: ir-and-optimizer

- [ ] `src/ir.py`: `Instruction`, `build(program)` mapping each node to its opcode, `format_list`.
- [ ] `src/optimizer.py`: `optimize(instructions)` keeping only the last `SET_SPLIT` and the last
      `SET_SEED`, and changing nothing else.
- [ ] `format_before_after(before, after)`: aligned pair with a `-` gutter on dropped lines.
- [ ] `samples/redundant.miniml`: two `SPLIT`, two `SEED` — and it must pass `analyze()` cleanly.
- [ ] `src/cli.py`: `--ir` builds, optimizes and prints the pair.
- [ ] `tests/test_ir.py`: the exact 9-instruction list for `valid.miniml`, lines included.
- [ ] `tests/test_optimizer.py`: `valid.miniml` unchanged; `redundant.miniml` loses exactly 2; input
      list not mutated.
- [ ] Confirm `python3 minimlc.py --ir samples/valid.miniml` shows no `-` lines, and
      `--ir samples/redundant.miniml` shows two.
- [ ] Save both outputs to `samples/valid.ir.txt` and `samples/redundant.ir.txt` for sections 4.6
      and 4.7.
