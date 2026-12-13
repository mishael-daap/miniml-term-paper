# Technical Plan: language-and-fixtures

## Components

This feature writes no compiler code. It produces the files the six phases read.

| Path | Job |
| --- | --- |
| `spec/miniml.ebnf` | The grammar. Source of truth for `src/parser.py` and report section 3.5. |
| `samples/valid.miniml` | The program every phase demo runs on. |
| `samples/broken-1-lexical.miniml` | Proves the lexer fails cleanly. |
| `samples/broken-2-syntax.miniml` | Proves the parser fails cleanly. |
| `samples/broken-3-semantic.miniml` | Proves check 3 (features vs target). |
| `samples/broken-4-order.miniml` | Proves check 5 (command order). |
| `samples/students.csv` | The dataset, 200 rows, shipped. |
| `samples/make_students_csv.py` | Regenerates the CSV byte for byte. Standard library only. |
| `tests/samples.md` | Manifest: sample → stage → expected message → what it proves. |

## Data Model

`students.csv` header and sample row:

```
student_id,attendance,reading_hours,study_groups,previous_score,passed
S0001,78,9.5,2,64,1
```

Generator shape:

```python
rng = random.Random(2026)
for i in range(1, 201):
    attendance = rng.randint(40, 100)
    reading_hours = round(rng.uniform(0, 25), 1)
    study_groups = rng.randint(0, 5)
    previous_score = rng.randint(20, 100)
    # passed is a function of the four, plus noise, so the models have something to learn
    signal = 0.35 * attendance + 1.6 * reading_hours + 2.0 * study_groups + 0.25 * previous_score
    passed = 1 if signal + rng.gauss(0, 6) > 62 else 0
```

`passed` must not be a coin flip. A model that has nothing to learn scores about 50 percent, and a
50 percent accuracy in section 4.9 reads like a broken compiler. The weights above put the base rate
roughly between a quarter and three quarters, which is realistic for a class of students.

## Flow

`make_students_csv.py` → `students.csv` (once, committed) → `valid.miniml` reads it →
lexer → parser → semantic → IR → optimizer → codegen → generated `.py` → accuracy.

## Notes

- **Line endings and encoding.** UTF-8, LF, one statement per line, file ends with a newline. Fixed
  now so the parser never has to guess and the screenshots match across machines.
- **`#` comments are trivia.** The lexer drops them, so the parser never sees them. Cheapest possible
  way to give the token table a sixth thing to show.
- **Strings have no escapes.** No `\"` inside a filename. If a path ever needs one, the language
  changes and this file says so first.
- **`students.csv` is committed, not generated at demo time.** The handout's environment is Colab or
  VS Code; a download in the middle of a demonstration is a way to lose marks.
- **Numeric literals are lexed as `NUMBER` and converted during semantic analysis**, where the
  `SPLIT` range and the `SEED` integer rule are checked. The lexer stays dumb on purpose.
- **Section 3.4 and 3.5 of the report lift straight from this feature**, so the prose and the parser
  cannot drift apart.
