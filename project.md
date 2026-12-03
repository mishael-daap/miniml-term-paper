---
type: project
status: active
due: 2026-12-04
---

# Term Paper — BU-CSC 403 Compiler Construction

Group practical term paper. Everything for the submission lives in this folder.

## Title

Design and Implementation of a Mini Domain-Specific Compiler for Machine Learning Using Python
Code Generation

## Course

- Course title: Compiler Construction
- Course code: BU-CSC 403
- Lecturer: Dr. Adekola F.F.
- Department: Computer Science, School of Computing
- University: Babcock University, Ilishan-Remo
- Handout date: 13 November 2026
- Submission date: Friday 4 December 2026

## Requirements at a glance

- Recommended length: 20 pages, references included.
- Language: the MiniML DSL we define, compiled by a Python 3 program.
- Environment: the handout says Google Colab or Visual Studio Code. We build in Zed, so run the
  final demo once in Colab for the screenshots.
- Expected outcome: a functional mini compiler, built by the group. Importing an existing
  parser or compiler fails the practical.
- Report format: markdown here, converted to Word in Google Docs.
- Referencing: APA 7th edition, 3 textbooks reviewed in Chapter Two.

## Group members

| # | Name | Matric no. |
|---|---|---|
| 33 | Michael Kolapo Kwashie | `[ ]` |
| 34 | Mishael Da'ap | 23/1127 |
| 35 | Mogaji Cesera Niniola | `[ ]` |
| 36 | Mohammed Adelana Sowunmi | `[ ]` |
| 37 | Molokwu Uchechukwu Emmanuel | `[ ]` |
| 38 | Nezianya Emmanuella | `[ ]` |
| 39 | Nsek Ofonime Paulinus | `[ ]` |
| 40 | Nsude Thelma Ezinne | `[ ]` |

Names are from the roster and tidied into title case. Matric numbers are blank except mine.
Check both against the class list before the title page is printed.

## Assignments

Eight members, two sides. **Builders** write the compiler: five people, each owning one phase of
the compilation process — or two, where the work is small. Builders write no documentation.

**Writers** write the documentation: three people, and they work closely with the builders. A
writer sits with the builder until they understand what was built and why, takes the terminal
transcript and the screenshot, and then writes the section. A builder answers questions and hands
over evidence; that is the whole of their documentation duty. If the report claims something the
code does not do, either the builder fixes the code or the writer cuts the claim.

Builders and writers are paired below. **One writer per builder, always.** A writer may look
after several builders; a builder never answers to two writers. Each builder names the one writer
they answer to, and each writer names every builder they sit with.

How each builder gets there is their own business. The phase, what it must produce, and the
screenshot the report needs are what is fixed.

### Builder 1 — Lexical analysis

Writer: Writer 1.

Turns the text of a program into tokens: keywords, names, strings, operators, separators and
numbers, each one carrying the line it came from. Also settles the language itself — the grammar,
one valid sample program and four deliberately broken ones — because every other phase depends on
that.

Output: a sample program goes in, a token table comes out. That table is the screenshot for
section 4.2.

### Builder 2 — Syntax analysis

Writer: Writer 1.

Checks the tokens against the grammar and builds a tree out of them, so that every later phase
works on structure instead of on text.

Output: a valid program prints its tree; a broken one prints one clean line naming the line and
what was expected, never a Python traceback. Both are screenshots for section 4.3.

### Builder 3 — Semantic analysis

Writer: Writer 2.

Checks meaning, which the parser cannot: is the data declared, is a target set, do the features
exist, is the model one of the two allowed, and are the commands in a workable order. Keeps a
record of every name it meets as it goes.

Output: each broken program fails with its own message, and the record of names prints. Both are
screenshots for sections 4.4 and 4.5.

### Builder 4 — Intermediate code generation and code optimization

Writer: Writer 2.

Two phases in one pair of hands, because the second reads exactly what the first writes. The tree
becomes a flat list of instructions, one per command, each remembering its line. Then one pass
drops duplicates and anything that can never be reached after the last meaningful stage.

Output: the instruction list before and after, side by side, showing the dropped lines. That pair
is the screenshot for sections 4.6 and 4.7.

### Builder 5 — Target code generation

Writer: Writer 3.

Turns the instruction list into runnable Python, written by hand — no library that parses or
evaluates code for us. The generated program loads the data, splits it, trains the chosen model,
predicts, and prints accuracy.

Output: a program in, a Python file out, and running that file prints the score. Screenshots for
sections 4.8 and 4.9. Section 4.10 needs the lecturer's six test cases run as one script, with
pass or fail against each.

### Shared, unassigned

Two jobs belong to nobody yet: joining the six phases into one command, and running the six test
cases. Whoever gets there first takes them. If nobody has by Thursday night, Builder 5 takes both.

### Writer 1

Works with Builder 1 and Builder 2.

- 3.4 Design of the MiniML Programming Language — the language command by command, with her
  sample program and a line on what each command means.
- 3.5 Language Grammar Specification — the grammar the compiler actually accepts, written out
  as EBNF rules and extended past her minimum.
- 4.2 Implementation of the Lexical Analyser — keywords, identifiers, strings, operators,
  separators and numeric values; a sample source file beside the token output.
- 4.3 Implementation of the Syntax Analyser — the grammar being enforced, the syntax tree, and one
  clean syntax error.
- 1.1 Background to the Study — what a language is, what a compiler does to a source program, and
  why Python is a sensible target for a small compiler.
- 1.2 Statement of the Problem — how machine-learning code gets written by hand today, the six or
  seven lines that repeat every time, and what a small dedicated language removes.
- 1.3 Aim and Objectives — the aim in one sentence, then the lecturer's eight objectives as she
  wrote them.
- 1.4 Significance of the Study — what the exercise is worth as compiler practice, and what
  automating this kind of code means outside the classroom.
- 1.5 Scope of the Study — her eight limits: CSV loading, feature selection, target declaration,
  Decision Tree and Logistic Regression, training, prediction, accuracy, Python generation.
- 1.6 Definition of Key Terms — compiler, DSL, lexical analysis, syntax analysis, semantic
  analysis, AST, intermediate representation, code optimization, code generation.

### Writer 2

Works with Builder 3 and Builder 4.

- 3.6 Design of the Symbol Table — what is stored about each identifier, feature, target and
  model.
- 3.7 Design of the Intermediate Representation — how MiniML commands become flat instructions
  before Python is written.
- 4.4 Implementation of Semantic Analysis — the five checks, each with its own failure message.
- 4.5 Symbol Table Implementation — what is stored against each name, and where it is read back
  from.
- 4.6 Intermediate Code Generation — the syntax tree turned into a flat instruction list.
- 4.7 Code Optimization — the one technique used, before and after, and why it fits this compiler.
- 2.1 Introduction to Compiler Construction — what compiler construction is for and why it still
  matters.
- 2.2 Overview of Compiler Architecture — the six phases, and how each one feeds the next.
- 2.3 Traditional and Modern Compilers — traditional compilation against modern approaches,
  including source-to-source compilation. This is the section that justifies outputting Python
  instead of machine code.
- 2.4 Domain-Specific Programming Languages — what a DSL is, with examples of DSLs in real use.
- 2.5 Python as a Target Language — Python's place in software and in machine learning, and why it
  is a good target.
- 2.6 Review of Related Systems and Technologies — Python compiler architecture, scikit-learn,
  pandas, NumPy, existing parsing tools.
- 2.7 Identified Research Gap — one paragraph, pointing straight at Chapter Three.

### Writer 3

Works with Builder 5.

- 3.1 Analysis of the Existing Approach — how machine-learning programs are written in Python
  today, and which instructions repeat every time.
- 3.2 Proposed System — MiniML, and how it turns a student's own instructions into Python.
- 3.3 System Architecture — the diagram: source program → lexical analysis → syntax analysis →
  semantic analysis → symbol table → intermediate code generation → code optimization → Python
  code generation → generated program → execution and output.
- 3.8 System Flowchart — the whole process as a flowchart, error paths included.
- 4.8 Python Code Generation — the instruction list to executable Python, with a sample generated
  file.
- 4.9 System Execution — the generated program loading the data, training, predicting and printing
  accuracy.
- 4.10 System Testing and Results — her six test cases as a table, pass or fail against each, with
  an explanation of what was observed.
- 5.1 Summary — what was designed, built and tested, in one pass.
- 5.2 Conclusion — whether the aim was met, and what each phase proved.
- 5.3 Recommendations — her list to start from: more algorithms, conditionals and loops, complex
  expressions, a graphical interface, other target languages, stronger optimization.
- 4.1 Development Environment — her table: Python 3, Colab or VS Code, regular expressions,
  recursive-descent parser, Python data structures, scikit-learn, pandas, NumPy.
- Title page — university, school, department, course title and code, the term paper title, group
  names and matric numbers.
- Table of contents — every chapter and section, numbered as in the chapter files.
- Reference list — every citation used in all five chapters, one list, APA 7th, alphabetical.

## What is where

- `Term Paper BU-CSC 403.md` — the lecturer's handout, unedited.
- `project.md` — this file: metadata, group, requirements.
- `chapters/` — the five chapter files, her headings in her order.
- `compiler/` — the code, with its own `ai/` planning folder.
- `compiler/samples/` — MiniML programs and the demo dataset.
