# Technical Plan: codegen-and-runner

## Components

| File | Job |
| --- | --- |
| `src/codegen.py` | `generate(instructions, table, source_name) -> str`, plus one small function per section of the file it writes. |
| `src/runner.py` | `run(path)` via `subprocess.run`, returns the exit code and forwards output. |
| `src/cli.py` | Default action becomes the full pipeline; new `--run`; `--out PATH` to choose the output file. |
| `tests/test_codegen.py` | Generated text compared for both models; determinism; no `ast`/`eval`. |
| `samples/valid-logistic-regression.miniml` | New fixture, the LR twin of `valid.miniml`. |

## Data Model

Input is the optimized instruction list plus the `SymbolTable` — the table carries `split` and `seed`
after defaults are applied, so codegen never re-derives them.

Output is one string. The CLI writes it with `Path.write_text(..., encoding="utf-8")`.

## Flow

`[Instruction]` + `SymbolTable` → `generate` → Python source string → written beside the source as
`<stem>.py` → optionally `runner.run` → accuracy on stdout.

## Notes

- **Line assembly, not string templates.** `_header()`, `_imports()`, `_data()`, `_split()`,
  `_model()`, `_train()`, `_evaluate()` each return a list of lines; `generate` concatenates. That
  keeps the generated file readable and the codegen source readable, which matters for section 4.8.
- **The header comment records the choices** — model, features, target, split, seed — so a marked
  printout of the `.py` shows what the MiniML source said without flipping back.
- **`accuracy_score` rather than `.score`**, because the report's numbers should be visibly the same
  thing the notebook computes, and `accuracy_score(y_test, predictions)` is the phrase a marker
  recognises.
- **`round(..., 4)`** so the printed accuracy is stable between runs rather than 14 decimals of
  sklearn internals.
- **The child process is never imported.** A generated file that raises must not corrupt the
  compiler's own state, and `subprocess` also lets the run happen in the same terminal for the
  screenshot.
- **Output path defaults next to the source**, not the working directory, so the CSV can be found
  with the relative path the student wrote.
- **The compiler does not execute anything unless `--run` is passed**, so the default action is safe
  to demonstrate.
