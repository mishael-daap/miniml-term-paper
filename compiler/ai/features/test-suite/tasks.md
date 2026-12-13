# Tasks: test-suite

- [ ] `tests/cases.py`: the six `Case` entries from `spec.md`, sample file, expected kind, expected
      message.
- [ ] A helper that runs the compiler on a sample in a fresh temp directory and returns
      `(exit_code, stdout, stderr, files_written)`.
- [ ] Cases 1 and 2: compile, run the generated file, regex the accuracy, check `0 <= accuracy <= 1`.
- [ ] Cases 3 to 6: exact message match **and** no `.py` written.
- [ ] `tests/run_tests.py`: the table, the summary line, exit 0 or 1.
- [ ] Paths resolved from `__file__`; temp directory cleaned on exit; `tests/tmp/` gitignored.
- [ ] Run it twice in a row and confirm six identical results.
- [ ] Break one expectation on purpose, confirm exit 1 and a FAIL row, then put it back.
- [ ] Save the passing table to `samples/test-suite.txt` for section 4.10.
