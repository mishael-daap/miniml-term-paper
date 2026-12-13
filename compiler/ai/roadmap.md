# Roadmap

Ordered so the compiler is runnable end to end early, and so each item produces the screenshot
its report section needs.

## 1. language-and-fixtures
- **Status**: completed
- **Goal**: the MiniML grammar in EBNF, `samples/students.csv`, one valid program and four
  deliberately broken ones, so every later stage has something to chew on.

## 2. lexer
- **Status**: completed
- **Goal**: source text to a token list with line and column, printable as a table for report
  section 4.2.

## 3. parser-and-ast
- **Status**: in development
- **Goal**: recursive descent to an AST, printed as a tree, with a clean syntax error for
  section 4.3.

## 4. semantic-and-symbol-table
- **Status**: in development
- **Goal**: dataset declared, target set, features valid, model supported, order correct —
  each with its own message, for sections 4.4 and 4.5.

## 5. ir-and-optimizer
- **Status**: in development
- **Goal**: a flat instruction list from the AST, then dead code elimination — one pass that drops
  duplicate and unreachable instructions — for sections 4.6 and 4.7.

## 6. codegen-and-runner
- **Status**: in development
- **Goal**: IR to a runnable `.py` that loads, trains, predicts and prints accuracy, plus a CLI
  that does the whole pipeline in one command, for sections 4.8 and 4.9.

## 7. test-suite
- **Status**: in development
- **Goal**: the lecturer's six test cases run as one script with pass or fail per case, for
  section 4.10.
