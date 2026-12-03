<!-- Fill this in during Phase 1 (see ai/workflow.md). When the content is final, delete all comments.
Done well when: an agent can implement features without re-asking "how do we do X?". Keep it high-level, not code-level. -->

# Architecture

## Stack
- Frontend: none. A command-line entry point, `minimlc.py`.
- Backend: Python 3 standard library — `re`, `dataclasses`, `argparse`. No parser libraries.
- Database: none. Input is a `.miniml` text file, output is a `.py` file.
- Other: pandas and scikit-learn, used only by the *generated* Python, never by the compiler itself.

## System Structure

Six modules, one per phase of compilation. Nothing else counts as a module.

| Phase | Module | What it does |
| --- | --- | --- |
| 1. Lexical analysis | `src/lexer.py` | regular expressions and a hand-written scanner; source text to a token list, with line and column on every token |
| 2. Syntax analysis | `src/parser.py` | recursive descent, one function per grammar rule; tokens to an AST |
| 3. Semantic analysis | `src/semantic.py` | walks the AST, fills the symbol table, raises semantic errors |
| 4. Intermediate code generation | `src/ir.py` | AST to a flat list of instructions, one per command |
| 5. Code optimization | `src/optimizer.py` | the optimization pass over the IR |
| 6. Target code generation | `src/codegen.py` | IR to Python source text |

## Data Flow
`program.miniml` → lexer (tokens) → parser (AST) → semantic analyser (AST + symbol table) →
IR builder → optimizer → code generator → `program.py` → `python program.py` → accuracy printed

## Supporting Files

Shared files and things that are not phases. They sit beside the six modules; they are never
counted as a phase and never appear in the phase list or the Chapter Three diagram.

- `src/ast_nodes.py` — dataclasses for each node type. Written by the syntax analysis work,
  read by syntax, semantic and IR.
- `src/symbols.py` — the symbol table: dataset, features, target, model, and which stages have
  run. Filled during semantic analysis, read again during code generation.
- `src/errors.py` — one error type per phase, so a syntax error never looks like a runtime error.
- `src/cli.py` and `src/runner.py` — the entry point that runs the six phases in order, and the
  launcher that executes the generated `.py`.
- `spec/miniml.ebnf` — the language grammar in EBNF. Source of truth for both the parser and
  report section 3.5.
- `samples/` — MiniML programs, valid and deliberately broken, plus `students.csv`.
- `tests/` — one script that runs every sample and compares against expected outcomes.

## Core Entities

- **Token** — type, value, line, column.
- **AST node** — one per command, plus the program node holding the statement list.
- **Symbol table entry** — name, kind (dataset, feature, target, model), and the stage that
  created it.
- **IR instruction** — an opcode and its operands, e.g. `("LOAD_DATA", "students.csv")`.
- **MiniML program** — the source file being compiled.

## Key Decisions

- **Hand-written lexer and parser.** The lecturer forbids importing a parser. Regular
  expressions for tokens, recursive descent for the grammar.
- **The DSL is line-based and keyword-first.** Each statement starts with one of eight uppercase
  keywords, which keeps both the grammar and the error messages simple.
- **Model names in full.** `DECISION_TREE` and `LOGISTIC_REGRESSION`, as printed on the lecturer's
  sheet. No abbreviations.
- **`PREDICT` uses a held-out split.** The generated code splits the data 80/20 with a fixed
  seed, predicts on the test half, and prints the predictions. No input syntax to design, and
  `EVALUATE` then has something honest to score.
- **The optimization is redundant and unreachable instruction elimination.** Duplicate
  statements (a second `DATA`, a second `TRAIN`) and anything after the last meaningful stage are
  removed. Constant folding does not apply here, because the language has no arithmetic.
- **Errors carry the stage and the line.** `Syntax error, line 4: expected END` rather than a
  stack trace. This is what makes the error screenshots in 4.2 to 4.10 legible.
- **A sample CSV ships with the repo.** `samples/students.csv`, 200 generated rows of attendance,
  reading_hours and performance. The demo never depends on a download.

## Constraints

- Python 3.10 or newer, standard library only, in the compiler.
- No `ply`, `lark`, `antlr`, `pyparsing` or `ast` module for parsing or generation.
- `ast` and `eval` are also out: the generated Python is text, written by hand.
- The lecturer's environment line says Colab or VS Code. We build in Zed. Run the final demo once
  in Colab so the screenshots match what the sheet asks for.
