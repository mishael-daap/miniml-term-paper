# Tasks: codegen-and-runner

- [ ] `src/codegen.py`: `generate(instructions, table, source_name)` returning the whole Python file as
      a string, built line by line.
- [ ] `_header()`: source name, model, features, target, split, seed.
- [ ] `_imports()`: pandas, `train_test_split`, the chosen model class, `accuracy_score`.
- [ ] `_model()`: `DECISION_TREE` → `DecisionTreeClassifier(random_state=<seed>)`,
      `LOGISTIC_REGRESSION` → `LogisticRegression(max_iter=1000, random_state=<seed>)`.
- [ ] `_split()`: `test_size=1-split`, `random_state=<seed>`.
- [ ] `_data()`: `read_csv` with the filename exactly as written, features list, target name.
- [ ] `_train()` and `_evaluate()`: fit, predict, `accuracy_score`, `round(..., 4)`, `print`.
- [ ] `src/runner.py`: `run(path)` with `subprocess.run([sys.executable, path])`, forwarding output,
      returning the exit code.
- [ ] `src/cli.py`: default = full pipeline and write the file; `--run` executes it; `--out PATH`
      overrides the destination.
- [ ] `samples/valid-logistic-regression.miniml`: the LR twin of `valid.miniml`.
- [ ] `tests/test_codegen.py`: generated text for both models, byte-identical across two runs, and a
      grep that `ast`, `eval` and `exec` appear nowhere in `src/`.
- [ ] Compile and run both samples for real; confirm the accuracies print and are the same on a second
      run.
- [ ] Save `samples/students.py` and its run output to `samples/run-output.txt` for sections 4.8 and
      4.9.
