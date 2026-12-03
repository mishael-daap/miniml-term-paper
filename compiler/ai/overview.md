<!-- Fill this in during Phase 1 (see ai/workflow.md). When the content is final, delete all comments.
Done well when: a stranger understands the project in under 30 seconds, with no architecture or implementation details leaking in. -->

# Overview

## Product
MiniML is a mini compiler that reads a small machine-learning language and writes working
Python. Eight commands describe a dataset, a model and a run; the output is a `.py` file that
pandas and scikit-learn can execute.

## Target Users
- Students in BU-CSC 403 who would otherwise write the same pandas and scikit-learn lines by hand.
- Lecturers marking a compiler-construction project: they get one command that shows every stage.

## Problem
Training a model in Python means six or seven near-identical lines every time: load a CSV, pick
features, name the target, build the model, fit, predict, score. The repetition is the point of
attack. A dedicated language makes each of those one word.

## Core Features
- A MiniML program is lexed into tokens.
- A recursive-descent parser turns tokens into an AST, and reports syntax errors.
- A semantic analyser checks declarations and command order against a symbol table.
- The AST becomes a flat intermediate representation.
- One optimization pass removes redundant and unreachable instructions.
- The IR becomes runnable Python, which is then executed to prove it works.

## Constraints
- BU-CSC 403 term paper, group of 8, due Friday 4 December 2026.
- Python 3, written in Zed, report in markdown converted to Google Docs.
- No importing an existing parser or compiler. The lexer and parser are hand-written.
- Scope is fixed by the lecturer: CSV loading, feature selection, target declaration,
  Decision Tree and Logistic Regression, training, prediction, accuracy, Python generation.
- Every stage has to be screenshotable for Chapter Four of the report.

## Delivery

- **Due:** Friday 4 December 2026.
- **Code:** `compiler/`, this folder. Written in Zed.
- **Report:** one level up, `../`, with the five chapters in `../chapters/`.
- **Group:** 8 members, roster numbers 33-40.
