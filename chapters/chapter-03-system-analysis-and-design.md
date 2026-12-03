# Chapter Three — System Analysis and Design

Target: 4 pages. This chapter describes the compiler before it is built, so it gets written from
the design as the code goes, not afterwards.

## 3.1 Analysis of the Existing Approach

How machine-learning programs are written in Python today, and which instructions repeat every
time.

## 3.2 Proposed System

MiniML, and how it turns a student's own instructions into Python.

## 3.3 System Architecture

Diagram: source program → lexical analyser → syntax analyser → semantic analyser → symbol table
→ intermediate code generator → code optimizer → Python code generator → generated program →
execution and output.

## 3.4 Design of the MiniML Programming Language

The language itself, command by command, with her sample program and a line on what each command
means.

## 3.5 Language Grammar Specification

EBNF rules, extended past her minimum to cover what the compiler actually accepts.

## 3.6 Design of the Symbol Table

What gets stored about each identifier, feature, target and model.

## 3.7 Design of the Intermediate Representation

How MiniML instructions become structured intermediate instructions before Python is written.

## 3.8 System Flowchart

Flowchart of the whole process, error paths included.
