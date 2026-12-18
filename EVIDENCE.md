# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: 2ef740c04789c76d9d859ab69b48214e3182589a
- Reused lab files, tests and examples: calculator.py, test_calculator.py, check.sh, ci.yml, Dockerfile, requirements-dev.txt (from labs), plus supplied batch_calculator.py, batch_runner.py, data/, EVIDENCE.md
- Feature branch and PR: coursework - https://github.com/Ifada-J10/Calculator/tree/coursework , evidence/pr-review.pdf
- Self-review: Checked the diff on GitHub. `process_calculation` checks errors in the R2 order (`UNKNOWN_OPERATION` -> `INVALID_NUMBER` -> `DIVISION_BY_ZERO`), trims whitespace, keeps operations case sensitive, and calls the imported lab functions without changing `batch_runner.py`. Outcome: approved.

## 2. Test failure, diagnosis and fix

- Requirement and retained test: R1 / R5 (`test_batch_calculator.py::test_process_add_missing`)
- Expected result and actual failure: Expected `process_calculation("add", "4", "6")` to return `("OK", 10, "")`. Before the fix it raised `NotImplementedError: Complete process_calculation for the coursework` because the stub wasn't finished.
- Before/fix commits: 3596f7ee92bc34ca77a0d40506ededdb74ee8a0f / e320d5597bfa7bfaba1e6a7b3334d76612513781
- Failing/passing local runs:
  - Before: `python3 -m pytest -v > evidence/local-before.txt 2>&1` (1 failed, 6 passed; `evidence/local-before.txt`)
  - After: `python3 -m pytest -v > evidence/local-after.txt 2>&1` (7 passed; `evidence/local-after.txt`)
- Failing/passing CI runs:
  - Failing: https://github.com/Ifada-J10/Calculator/actions/runs/49997875019 (saved as `evidence/ci-before.pdf` and `evidence/ci-before.txt`)
  - Passing: https://github.com/Ifada-J10/Calculator/actions/runs/50001666334/job/154129203440 (saved as `evidence/ci-after.pdf` and `evidence/ci-after.txt`)
- CI diagnosis: Event `pull_request`, runner `ubuntu-latest`, job `tests`, failed step `Run the tests`. Log output: `FAILED test_batch_calculator.py::test_process_add_missing - NotImplementedError: Complete process_calculation for the coursework` (1 failed, 6 passed).
- Cause and implementation fix: The stub in `batch_calculator.py` raised `NotImplementedError`. Implemented `process_calculation` to trim whitespace, validate inputs in R2 order, and call the functions from `calculator.py`.

## 3. Repeatable checks and local hook

- Common check script: `scripts/check.sh` (used locally, by the pre-commit hook, and in `.github/workflows/ci.yml`)
- Prerequisites and hook: `chmod +x scripts/check.sh hooks/pre-commit && git config core.hooksPath hooks`
- Blocked commit attempt: Added a temporary `test_temp_fail` (`assert False`) to `test_batch_calculator.py`, staged it, and tried `git commit`. The hook ran `scripts/check.sh`, pytest failed, and the commit was blocked (`evidence/hook-blocked.txt`).
- Permitted commit after the fix: Removed the temp test with `git restore --staged --worktree test_batch_calculator.py` and committed `scripts/check.sh`, `hooks/pre-commit`, and `.github/workflows/ci.yml`. `scripts/check.sh` passed and the commit went through.
- Hook limitations and independent CI checks: The local hook only runs if `core.hooksPath` is set and can be skipped with `--no-verify`. GitHub Actions runs on every push and PR on a clean `ubuntu-latest` runner, so checks still run even if the hook is bypassed locally.

## 4. Native and container batch runs

- Native normal/mixed runs:
  `python3 batch_runner.py data/normal.csv evidence/normal-results.csv > evidence/normal-stdout.txt 2> evidence/normal-stderr.txt`
  `python3 batch_runner.py data/mixed.csv evidence/mixed-results.csv > evidence/mixed-stdout.txt 2> evidence/mixed-stderr.txt`
- Saved outputs: evidence/normal-results.csv, evidence/normal-stdout.txt, evidence/mixed-results.csv, evidence/mixed-stdout.txt, evidence/mixed-stderr.txt
- Container build/run commands and image tag: Built `sccm4910-batch:1.0` with `podman build -t sccm4910-batch:1.0 .`. Ran both CSVs using `podman run --rm -v "$(pwd)/data:/data:ro" -v "$(pwd)/evidence:/out:rw" sccm4910-batch:1.0 /data/<file>.csv /out/container-<file>-results.csv` (stdout/stderr saved in `evidence/container-*-stdout.txt` and `evidence/container-*-stderr.txt`).
- Input/output transfer: Input CSVs are mounted read-only at `/data` from `./data`. Outputs write to `./evidence` via `/out` (read-write). `diff` showed the container CSVs matched the native ones.
- Mixed-run interpretation: Exited with status `0`. Stdout (`evidence/mixed-stdout.txt`) printed `Processed 8 records: 4 succeeded, 4 failed.` Stderr (`evidence/mixed-stderr.txt`) logged `Record 2: DIVISION_BY_ZERO`, `Record 4: UNKNOWN_OPERATION`, `Record 5: INVALID_NUMBER`, and `Record 8: INVALID_NUMBER`. Even though Record 2 failed (`ERROR,,DIVISION_BY_ZERO` in `evidence/mixed-results.csv`), valid rows after it (Records 3, 6, 7) still processed and returned `OK`.
- Python version and Docker environment: Python 3.12.3 (pytest 9.1.1 in `/opt/python-venv/sccm-4910`), Docker CLI emulated via Podman 4.9.3.

## 5. Container checks in CI during development

- Checked-out source commit and CI run: `3f7032b` (https://github.com/Ifada-J10/Calculator/actions/runs/50180885530)
- Test gate, image build and smoke-test outcomes: `Run the tests` (`./scripts/check.sh`) runs first, then `docker build -t sccm4910-batch:1.0 .`, then the smoke test on `/data/normal.csv` compared with `diff -u`.
- Smoke fixture and expected-output check: Mounts `data/normal.csv` read-only at `/data`, writes `/out/normal-results.csv`, and checks it matches `evidence/normal-results.csv`.
- Failure handling: Steps run in order inside the `tests` job, so a failing pytest check stops the workflow before the Docker build runs. Any `diff -u` mismatch returns a non-zero exit code and fails CI.

## 6. Reproduction notes

- Checkout tested during development: `coursework` branch (after committing Sections 1-5)
- Documented setup and commands tried: Python 3.12.3 (`pytest 9.1.1`), ran `./scripts/check.sh`, enabled hooks with `git config core.hooksPath hooks`, ran `batch_runner.py` natively and in `sccm4910-batch:1.0` with Podman 4.9.3.
- Outcome and any limitations: Native and container runs produced identical CSV outputs (`diff` was empty). Local hooks need manual `core.hooksPath` setup and can be skipped with `--no-verify`, so GitHub Actions CI acts as the real gate.

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
