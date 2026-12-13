"""MiniML compiler package.

Six phases, one module each:

    lexer.py      phase 1, lexical analysis
    parser.py     phase 2, syntax analysis
    semantic.py   phase 3, semantic analysis
    ir.py         phase 4, intermediate code generation
    optimizer.py  phase 5, code optimization
    codegen.py    phase 6, target code generation

Shared files that are not phases: errors.py, ast_nodes.py, symbols.py.
"""
