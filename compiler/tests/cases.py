"""The six test cases from the brief, as data.

Each case runs the compiler in a fresh temporary directory through subprocess, so a
case that crashes the interpreter is reported as a failed case rather than taking
the suite down with it.
"""

import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "samples"
COMPILER = ROOT / "minimlc.py"

ACCURACY = re.compile(r"accuracy:\s*([0-9]*\.?[0-9]+)")


@dataclass(frozen=True)
class Case:
    name: str
    sample: str
    kind: str  # "compiles" | "Lexical" | "Syntax" | "Semantic"
    expected: str  # exact message for failures, "" for successes


CASES = (
    Case("valid decision tree", "valid.miniml", "compiles", ""),
    Case("valid logistic regression", "valid-logistic-regression.miniml", "compiles", ""),
    Case(
        "lexical failure",
        "broken-1-lexical.miniml",
        "Lexical",
        "Lexical error, line 2: unexpected character '@'",
    ),
    Case(
        "syntax failure",
        "broken-2-syntax.miniml",
        "Syntax",
        "Syntax error, line 9: expected END",
    ),
    Case(
        "semantic failure",
        "broken-3-semantic.miniml",
        "Semantic",
        "Semantic error, line 4: target 'passed' cannot also be a feature",
    ),
    Case(
        "order failure",
        "broken-4-order.miniml",
        "Semantic",
        "Semantic error, line 6: PREDICT before TRAIN",
    ),
)


def compile_in(workdir, sample_name):
    """Copy a sample in, compile it, return (exit code, output, written files)."""
    shutil.copy(SAMPLES / sample_name, workdir / sample_name)
    shutil.copy(SAMPLES / "students.csv", workdir / "students.csv")

    completed = subprocess.run(
        [sys.executable, str(COMPILER), sample_name],
        cwd=workdir,
        capture_output=True,
        text=True,
    )
    written = sorted(p.name for p in Path(workdir).glob("*.py"))
    return completed.returncode, (completed.stdout + completed.stderr).strip(), written


def check_case(case):
    """Run one case. Returns (passed, detail)."""
    with tempfile.TemporaryDirectory() as directory:
        workdir = Path(directory)
        code, output, written = compile_in(workdir, case.sample)

        if case.kind == "compiles":
            if code != 0:
                return False, f"compile failed: {output}"
            if not written:
                return False, "no .py written"

            run = subprocess.run(
                [sys.executable, written[0]],
                cwd=workdir,
                capture_output=True,
                text=True,
            )
            if run.returncode != 0:
                return False, f"generated program failed: {run.stderr.strip()[:200]}"

            match = ACCURACY.search(run.stdout)
            if not match:
                return False, f"no accuracy printed: {run.stdout.strip()[:120]}"

            accuracy = float(match.group(1))
            if not 0.0 <= accuracy <= 1.0:
                return False, f"accuracy {accuracy} is not a fraction"
            return True, f"accuracy {accuracy}"

        # a failure case: exact message, and nothing left behind
        if code == 0:
            return False, "compiled instead of failing"
        if case.expected not in output:
            return False, f"expected {case.expected!r}, got {output[:160]!r}"
        if written:
            return False, f"left {', '.join(written)} behind"
        return True, output
