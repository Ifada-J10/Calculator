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
- Self-review: Checked the diff on GitHub and verified process_calculation checks errors in the exact R2 order (UNKWON_OPERATION -> INVALID_NUMBER -> DIVISION_BY_ZERO), trims whitespace, keeps operation case sensitive and uses the imported lab functions without modifying batch_runner.py. Outcome: approved and ready to continue

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R1 / R5 — `test_batch_calculator.py::test_process_add_missing`
- Expected result and actual failure: Expected `process_calculation("add", "4", "6")` to return `("OK", 10, "")`. Before the fix, it raised `NotImplementedError: Complete process_calculation for the coursework` because the supplied stub was unfinished.
- Before/fix commits: [3596f7ee92bc34ca77a0d40506ededdb74ee8a0f] / [e320d5597bfa7bfaba1e6a7b3334d76612513781]
- Failing/passing local runs:
  - Before: `python3 -m pytest -v > evidence/local-before.txt 2>&1` (1 failed, 6 passed — `evidence/local-before.txt`)
  - After: `python3 -m pytest -v > evidence/local-after.txt 2>&1` (7 passed — `evidence/local-after.txt`)
- Failing/passing CI runs:
  - Failing: https://github.com/Ifada-J10/Calculator/actions/runs/49997875019 (saved as `evidence/ci-before.pdf` and `evidence/ci-before.txt`)
  - Passing: https://github.com/Ifada-J10/Calculator/actions/runs/50001666334/job/154129203440 (saved as `evidence/ci-after.pdf` and `evidence/ci-after.txt`)
- CI diagnosis:Event `pull_request`, runner `ubuntu-latest`, job `tests`, failed step `Run the tests`. Useful log message: `FAILED test_batch_calculator.py::test_process_add_missing - NotImplementedError: Complete process_calculation for the coursework` (`1 failed, 6 passed`)
- Cause and implementation fix: The stub in `batch_calculator.py` raised `NotImplementedError`. Replaced it with `process_calculation`, trimming whitespace, validating operation/operands/zero-division in R2 order, and calling the imported lab functions from `calculator.py`

## 3. Repeatable checks and local hook

- Common check script: `scripts/check.sh` (invoked locally via `./scripts/check.sh`, by the pre-commit hook, and in CI via `.github/workflows/ci.yml`)
- Prerequisites and hook: chmod +x scripts/check.sh hooks/pre-commit && git config core.hooksPath hooks
- Blocked commit attempt: Added a temporary `test_temp_fail` (`assert False`) to `test_batch_calculator.py`, staged it, and ran `git commit`. The hook executed `scripts/check.sh`, failed pytest, and blocked the commit (saved in `evidence/hook-blocked.txt`)
- Permitted commit after the fix: Removed the temporary test with `git restore --staged --worktree test_batch_calculator.py` and committed `scripts/check.sh`, `hooks/pre-commit`, and `.github/workflows/ci.yml`; the hook passed `./scripts/check.sh` and allowed the commit
- Hook limitations and independent CI checks: Local Git hooks only run on machines where `core.hooksPath` is configured and can be bypassed with `--no-verify`. Independent CI checks in GitHub Actions run automatically on every push and pull request on a clean `ubuntu-latest` runner, ensuring tests pass regardless of local setup

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: python3 batch_runner.py data/normal.csv evidence/normal-results.csv > evidence/normal-stdout.txt 2> evidence/normal-stderr.txt 
			    python3 batch_runner.py data/mixed.csv evidence/mixed-results.csv > evidence/mixed-stdout.txt 2> evidence/mixed-stderr.txt
- Saved outputs: evidence/normal-results.csv, evidence/normal-stdout.txt, evidence/mixed-results.csv, evidence/mixed-stdout.txt, evidence/mixed-stderr.txt
- Container build/run commands and image tag: Built `sccm4910-batch:1.0` with `podman build -t sccm4910-batch:1.0 .`. Ran both CSVs via `podman run --rm -v "$(pwd)/data:/data:ro" -v "$(pwd)/evidence:/out:rw" sccm4910-batch:1.0 /data/<file>.csv /out/container-<file>-results.csv` (stdout/stderr saved to `evidence/container-*-stdout.txt` and `evidence/container-*-stderr.txt`)
- Input/output transfer: Input CSVs are bind-mounted read-only from `./data` to `/data`, and output CSVs are written to `./evidence` via the read-write bind mount at `/out`. Outputs matched the native runs identically via `diff`
- Mixed-run interpretation: The batch completed with exit status `0` and printed `Processed 8 records: 4 succeeded, 4 failed.` to stdout (`evidence/mixed-stdout.txt`). Expected errors were logged to stderr (`evidence/mixed-stderr.txt`): `Record 2: DIVISION_BY_ZERO`, `Record 4: UNKNOWN_OPERATION`, `Record 5: INVALID_NUMBER`, and `Record 8: INVALID_NUMBER`. Despite Record 2 failing with `DIVISION_BY_ZERO` (written as `ERROR,,DIVISION_BY_ZERO` in `evidence/mixed-results.csv`), subsequent valid records (Records 3, 6, and 7) still processed normally and returned `OK` with their calculated results
- Python version and Docker environment: Python 3.12.3 (pytest 9.1.1 in /opt/python-venv/sccm-4910), Docker CLI emulated via Podman 4.9.3.

## 5. Container checks in CI during development

- Checked-out source commit and CI run: 
- Test gate, image build and smoke-test outcomes: `Run the tests` (`./scripts/check.sh`) runs first and gates the Docker build (`docker build -t sccm4910-batch:1.0 .`) and smoke test, which runs `/data/normal.csv` inside the container and compares output with `diff -u``Run the tests` (`./scripts/check.sh`) runs first and gates the Docker build (`docker build -t sccm4910-batch:1.0 .`) and smoke test, which runs `/data/normal.csv` inside the container and compares output with `diff -u``Run the tests` (`./scripts/check.sh`) runs first and gates the Docker build (`docker build -t sccm4910-batch:1.0 .`) and smoke test, which runs `/data/normal.csv` inside the container and compares output with `diff -u``Run the tests` (`./scripts/check.sh`) runs first and gates the Docker build (`docker build -t sccm4910-batch:1.0 .`) and smoke test, which runs `/data/normal.csv` inside the container and compares output with `diff -u``Run the tests` (`./scripts/check.sh`) runs first and gates the Docker build (`docker build -t sccm4910-batch:1.0 .`) and smoke test, which runs `/data/normal.csv` inside the container and compares output with `diff u`
- Smoke fixture and expected-output check: Uses `data/normal.csv` mounted read-only at `/data`, writes to `/out/normal-results.csv`, and asserts exact match against `evidence/normal-results.csv`
- Failure handling: Because the steps run sequentially in the `tests` job, any failing pytest check stops the workflow before the image builds, and any mismatch in `diff -u` returns a non-zero exit code that fails CI

## 6. Reproduction notes

- Checkout tested during development: `coursework` branch (tested after committing Sections 1–5)
- Documented setup and commands tried: Created virtual environment / used Python 3.12.3 (`pytest 9.1.1`), ran `./scripts/check.sh`, enabled hooks with `git config core.hooksPath hooks`, ran `batch_runner.py` natively and inside `sccm4910-batch:1.0` via Podman 4.9.3
- Outcome and any limitations: Native and containerised batch runs produced identical CSV outputs (`diff` returned empty). Limitations: local pre-commit hooks require manual `core.hooksPath` setup and can be bypassed with `--no-verify`, so GitHub Actions CI acts as the independent gate

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
