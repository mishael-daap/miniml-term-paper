# Architecture

## Stack
- Frontend: none. A command-line entry point, `minimlc.py`.
- Backend: Python 3 standard library — `re`, `dataclasses`, `argparse`. No parser libraries.
- Database: none. Input is a `.miniml` text file, output is a `.py` file.
- Other: pandas and scikit-learn, used only by the *generated* Python, never by the compiler itself.

## System Structure

Six modules, one per phase of compilation. Nothing else counts as a module.

The notes count these six (notes 2 and 3); note 1 lists seven by putting "source code" at the top of
the same list. Source code is the input, not a phase, so MiniML is a six-phase compiler.

| Phase | Module | What it does |
| --- | --- | --- |
| 1. Lexical analysis | `src/lexer.py` | regular expressions and a hand-written scanner; source text to a token list, with line and column on every token |
| 2. Syntax analysis | `src/parser.py` | recursive descent, one function per grammar rule; tokens to an AST |
| 3. Semantic analysis | `src/semantic.py` | walks the AST, fills the symbol table, raises semantic errors |
| 4. Intermediate code generation | `src/ir.py` | AST to a flat list of instructions, one per command |
| 5. Code optimization | `src/optimizer.py` | the optimization pass over the IR |
| 6. Target code generation | `src/codegen.py` | IR to Python source text |

Phases 1 to 3 are the **front end** (it understands the program) and phases 5 and 6 are the
**back end** (it builds the output), with intermediate code generation as the boundary between
them — the notes' split, and the reason the IR exists at all.

## Data Flow
`program.miniml` → lexer (tokens) → parser (AST) → semantic analyser (AST + symbol table) →
IR builder → optimizer → code generator → `program.py` → `python program.py` → accuracy printed

## Supporting Files

Shared files and things that are not phases. They sit beside the six modules; they are never
counted as a phase and never appear in the phase list or the Chapter Three diagram.

- `src/ast_nodes.py` — dataclasses for each node type. Written by the syntax analysis work,
  read by syntax, semantic and IR.
- `src/symbols.py` — the symbol table: dataset, features, target, model, and which stages have
  run. Names enter it during lexical and syntax analysis, it is checked and completed during
  semantic analysis, and it is read again during code generation. The notes call it the
  compiler's address book, built and used across the first three phases and consulted before
  generation; that is what this file is.
- `src/errors.py` — the error handler. Like the symbol table, it is not a phase: it works across
  all six and is what lets each stage report `Syntax error, line 4: expected END` instead of a
  Python traceback. One error type per phase.
- `src/cli.py` and `src/runner.py` — the entry point that runs the six phases in order, and the
  launcher that executes the generated `.py`.
- `spec/miniml.ebnf` — the language grammar in EBNF. Source of truth for both the parser and
  report section 3.5.
- `samples/` — MiniML programs, valid and deliberately broken, plus `students.csv`.
- `tests/` — one script that runs every sample and compares against expected outcomes.

## Core Entities

- **Token** — category (keyword, identifier, operator, literal, delimiter), lexeme, line, column.
  The notes' five categories, and the lexeme/token distinction the notes draw.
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
- **The optimization is dead code elimination**, named as the notes name it, plus removal of
  duplicate statements (a second `DATA`, a second `TRAIN`) and anything after the last meaningful
  stage. Constant folding is what the notes use as their example, and it does not apply here,
  because this language has no arithmetic to fold.
- **The IR is a flat instruction list, not three-address code.** The notes teach TAC
  (`t1 = tax * 2`) because their examples are arithmetic. MiniML has no expressions, so each
  instruction is an opcode plus its operands: `("LOAD_DATA", "students.csv")`. Same job — a
  hardware-neutral middle form that the optimizer can rewrite and the generator can lower — with
  no temporaries to number.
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
