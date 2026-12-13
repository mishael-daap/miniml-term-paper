# Tasks: semantic-and-symbol-table

- [ ] `src/symbols.py`: `Entry`, `SymbolTable` with the fields and the three stage flags, plus
      `format_table()` printing name, kind and line.
- [ ] `src/semantic.py`: `analyze(program)` returning a `SymbolTable`, walking statements in source
      order.
- [ ] S1: `DATA` before anything that needs it, message naming the keyword that came too early.
- [ ] S2: `TARGET` missing, and `TARGET` twice (quoting the first line).
- [ ] S3: target also a feature; duplicate feature.
- [ ] S4: model must be `DECISION_TREE` or `LOGISTIC_REGRESSION`; the grammar lets any identifier
      through, so this check is the only thing that rejects `MODEL FOO`.
- [ ] S5: `SPLIT`/`SEED` before `TRAIN`, `TRAIN` before `PREDICT`, `PREDICT` before `EVALUATE`.
- [ ] S6: `SPLIT` range, `SEED` whole number, with Python's `ValueError` wrapped into a
      `SemanticError`.
- [ ] `src/cli.py`: `--symbols` prints the table.
- [ ] `tests/test_semantic.py`: one case per check, exact message and line asserted; plus the
      `valid.miniml` table compared field by field.
- [ ] Run `broken-3` and `broken-4` through the CLI and confirm the two messages match `tests/samples.md`
      word for word.
- [ ] Save the `valid.miniml` symbol table to `samples/valid.symbols.txt` for section 4.5.
