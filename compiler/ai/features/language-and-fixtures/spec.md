# Feature: language-and-fixtures

## Purpose

Fix MiniML in writing, and ship the files every later phase is tested against: a grammar, a valid
program, four programs that each break one stage, and a dataset that needs no download.

Nothing compiles yet. This feature is the ground the other six stand on.

## User Flow

1. A builder opens `spec/miniml.ebnf` and knows exactly what the parser must accept.
2. A builder runs the lexer on `samples/valid.miniml` and gets a token table for section 4.2.
3. A builder runs any later stage on a broken sample and gets the one error that sample was built to
   prove, on a known line.
4. A builder runs the generated Python against `samples/students.csv` and gets an accuracy without
   a single download.

## Rules

### The eight commands, and the two the handout did not give

The handout lists `START`, `DATA`, `FEATURES`, `TARGET`, `MODEL`, `TRAIN`, `PREDICT`, `EVALUATE`,
`END`. That is eight statements and no numbers and no operators — yet section 4.2 asks the lexer to
identify operators and numeric values. So the language gets two more statements, both of which the
compiler already needed:

- `SPLIT = 0.8` — the fraction held back for testing. The architecture already fixed an 80/20 split;
  this makes it speakable, defaults to `0.8`, allowed range `0 < n < 1`.
- `SEED = 42` — the fixed seed the architecture already requires, so an evaluator reproduces the
  accuracy. Integer `>= 0`, defaults to `42`.

`=` is therefore the one operator, and it is the assignment operator, the name the notes give it. It gives
the lexer a real operator token, gives it real numeric literals, and adds no arithmetic, so constant
folding stays impossible and the one optimization stays dead-code elimination.

### Grammar

```
<program>         ::= START <statement>* END EOF

<statement>       ::= <data_stmt> | <features_stmt> | <target_stmt> | <model_stmt>
                    | <split_stmt> | <seed_stmt> | <train_stmt> | <predict_stmt>
                    | <evaluate_stmt>

<data_stmt>       ::= DATA <string_literal>
<features_stmt>   ::= FEATURES <identifier_list>
<identifier_list> ::= <identifier> ( "," <identifier> )*
<target_stmt>     ::= TARGET <identifier>
<model_stmt>      ::= MODEL <identifier>
<split_stmt>      ::= SPLIT "=" <numeric_literal>
<seed_stmt>       ::= SEED "=" <numeric_literal>
<train_stmt>      ::= TRAIN
<predict_stmt>    ::= PREDICT
<evaluate_stmt>   ::= EVALUATE
```

### Token classes — in the notes' five categories

The notes name five categories of token: keyword, identifier, operator, literal and delimiter. MiniML
uses those five and no more.

| Class | Rule | Examples |
| --- | --- | --- |
| **Keyword** — a reserved word | one of twelve uppercase words: the ten statements plus the two model names | `START`, `EVALUATE`, `DECISION_TREE` |
| **Identifier** | `[A-Za-z_][A-Za-z0-9_]*`, not a keyword | `attendance` |
| **Operator** — assignment operator | `=` | `=` |
| **Literal** — string literal | `"` any characters except `"` and newline `"`, no escapes | `"students.csv"` |
| **Literal** — numeric literal | `[0-9]+(\.[0-9]+)?` | `0.8`, `42` |
| **Delimiter** | `,` | `,` |

**Comments are not tokens.** A `#` to the end of the line is trivia. The scanner strips it with the
whitespace, which is what the notes mean by lexical analysis "strips away human conveniences like
spaces and comments".

The two model names are keywords, not a category of their own: a keyword is a reserved word with a
special meaning, and `DECISION_TREE` is exactly that.

### Token and lexeme

The notes separate the two, so MiniML does too. A **lexeme** is the text found in the program; a
**token** is the category that text is put in. `attendance` and `reading_hours` are different lexemes
and the same token category, identifier. Every token therefore carries four fields: category, lexeme,
line, column.

### How each class is recognised

The notes list five recognition rules, and MiniML uses those five:

| Class | Recognised by |
| --- | --- |
| Keyword | a reserved list of words |
| Identifier | the naming rule `[A-Za-z_][A-Za-z0-9_]*` |
| Numeric literal | a numerical pattern, `[0-9]+(\.[0-9]+)?` |
| Operator | defined symbols — here, `=` alone |
| Delimiter | punctuation marks — here, `,` alone |

### Which grammar type each part is

The notes place token recognition under Type 3 (regular) grammars and program structure under Type 2
(context-free). MiniML follows that split: the six token patterns above are regular expressions, and
the statement grammar below is context-free, parsed by recursive descent.

Keywords are uppercase only, so `train` is an identifier, not `TRAIN`. A newline ends a statement,
which is what lets the parser report `Syntax error, line 4: expected END`.

### Semantic rules — five checks, five messages

1. `DATA` is declared before anything that needs the dataset.
2. `TARGET` is set, exactly once.
3. `FEATURES` is non-empty, has no duplicates, and does not list the target.
4. `MODEL` names `DECISION_TREE` or `LOGISTIC_REGRESSION`. The grammar accepts any identifier after
   `MODEL` and this check rejects the rest, so a misnamed model produces a semantic message rather
   than a syntax error that says "expected a model name" about a word the grammar never listed.
5. Order is workable: `SPLIT` and `SEED` before `TRAIN`, `TRAIN` before `PREDICT`, `PREDICT` before
   `EVALUATE`.

`SPLIT` and `SEED` may each appear more than once; the last one before `TRAIN` wins, and phase 5
removes the superseded earlier ones as dead code — that is what gives the optimizer something real
to drop. `SPLIT` is between 0 and 1, `SEED` is a whole number, defaults are `0.8` and `42`. The
compiler never opens the data file — it checks the program, not the data. Reading the CSV belongs to
the generated Python.

### The dataset

`samples/students.csv`, 200 rows, six columns, generated by `samples/make_students_csv.py` with
`random.Random(2026)` so it can be regenerated byte for byte:

| Column | Type | Range | Role |
| --- | --- | --- | --- |
| `student_id` | text | `S0001`–`S0200` | identifier, never a feature |
| `attendance` | int | 40–100 | feature |
| `reading_hours` | float, 1 dp | 0.0–25.0 | feature |
| `study_groups` | int | 0–5 | feature |
| `previous_score` | int | 20–100 | feature |
| `passed` | int, `0`/`1` | — | target |

`passed` is `0` or `1` on purpose: it is categorical, so accuracy means something for both models,
and it needs no label encoding in the generated Python.

### The five samples

| File | Stage it must fail at |
| --- | --- |
| `samples/valid.miniml` | none — compiles all the way and prints an accuracy |
| `samples/broken-1-lexical.miniml` | lexical, on a stray `@` |
| `samples/broken-2-syntax.miniml` | syntax, `END` missing |
| `samples/broken-3-semantic.miniml` | semantic, target also listed in `FEATURES` |
| `samples/broken-4-order.miniml` | semantic, `PREDICT` before `TRAIN` |

Each broken sample is valid everywhere except its own stage, so a builder always knows which stage
is at fault.

## Acceptance Criteria

- [x] `spec/miniml.ebnf` accepts every statement in `samples/valid.miniml` and nothing else.
- [x] `samples/valid.miniml` uses all ten statement keywords plus `DECISION_TREE`, one string literal,
      four identifiers, two numeric literals, two `=`, five `,` and one `#` comment.
      (`LOGISTIC_REGRESSION` cannot share a program with `DECISION_TREE`, since `MODEL` appears once;
      it gets its own case in feature 7.)
- [x] Four broken samples exist, each failing exactly one stage, each with the failure line recorded.
- [x] `samples/students.csv` has 200 data rows and the six columns above, and regenerating it with
      `make_students_csv.py` gives an identical file.
- [x] `tests/samples.md` lists every sample with the stage it must fail at and the message it must
      print.
- [x] No sample needs the network.
