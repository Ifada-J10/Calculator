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

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: python3 batch_runner.py data/normal.csv evidence/normal-results.csv > evidence/normal-stdout.txt 2> evidence/normal-stderr.txt 
			    python3 batch_runner.py data/mixed.csv evidence/mixed-results.csv > evidence/mixed-stdout.txt 2> evidence/mixed-stderr.txt
- Saved outputs: evidence/normal-results.csv, evidence/normal-stdout.txt, evidence/mixed-results.csv, evidence/mixed-stdout.txt, evidence/mixed-stderr.txt
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
