# Tasks: parser-and-ast

- [ ] `src/ast_nodes.py`: the ten node dataclasses plus `Program`, all frozen, every leaf carrying
      `line`.
- [ ] `src/parser.py`: the `Parser` class with the token cursor and `peek()`, `advance()`,
      `expect()`.
- [ ] `expect()` raises `SyntaxError(<expected text>, line)` using the fixed vocabulary in `spec.md`.
- [ ] `_program()`: `START`, then statements until `END`, then `END`, then EOF.
- [ ] The nine statement rules: `_data`, `_features`, `_target`, `_model`, `_split`, `_seed`,
      `_train`, `_predict`, `_evaluate`.
- [ ] `_features()` handles the identifier list with delimiters, including the trailing-comma error.
- [ ] `MODEL` accepts any identifier, so a misnamed model parses and phase 3 gets to reject it.
- [ ] `format_tree()`: one line per node, indented, literals shown as typed.
- [ ] `src/cli.py`: `--ast` runs phases 1 and 2 and prints the tree.
- [ ] `tests/test_parser.py`: expected node list for `valid.miniml`, exact error for `broken-2`,
      clean parse for `broken-3` and `-4`, plus `MODEL FOO` parsing.
- [ ] Run all five samples plus `MODEL FOO` by hand; confirm the tree and the error read well.
- [ ] Save the tree for `valid.miniml` to `samples/valid.ast.txt` for the section 4.3 screenshot.
