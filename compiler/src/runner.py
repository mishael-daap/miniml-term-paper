"""Runs a generated program and reports what happened.

A child process, not an import: a generated file that raises must not take the
compiler down with it. And its failure must not look like a silent pass or a raw
Python traceback — it comes back as one clean line with the reason, in the order
the pipeline ran.
"""

import subprocess
import sys

_MISSING_MODULE = "ModuleNotFoundError"


def run(path):
    """Execute the generated program. Returns its exit code.

    Success: forwards the program's output. Failure: prints the last line of the
    traceback as a compiler error, with an install hint when a library is missing.
    """
    completed = subprocess.run(
        [sys.executable, str(path)],
        capture_output=True,
        text=True,
    )

    if completed.stdout:
        print(completed.stdout, end="")

    if completed.returncode == 0:
        return 0

    stderr = completed.stderr.strip()
    if not stderr:
        print("Runtime error: the generated program failed with no message")
        return completed.returncode

    last_line = stderr.splitlines()[-1]

    if _MISSING_MODULE in stderr:
        print(f"Runtime error: a library is missing — {last_line}")
        print("Fix: install it with   pip install pandas scikit-learn")
    else:
        print(f"Runtime error: {last_line}")

    return completed.returncode
