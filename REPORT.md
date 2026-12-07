# Task 01 Report – Set up repository workflow

## Objective
Demonstrate a feature-branch workflow, a protected release path, and repeatable validation for the supplied fictional practice data.

## Input
- File: `data/practice-data.csv`
- Records: 24
- Fields: 5 (`run_id`, `stage`, `status`, `duration_seconds`, `version`)
- Dictionary: `data/data-dictionary.csv`

## Tools
Git, GitHub, Python standard library, GitHub Actions.

## Validation approach
The validator checks required values, ID format and uniqueness, allowed stage/status/version values, and non-negative integer duration. It reports errors without modifying the input.

## Test cases and expected outcomes
| ID | Test | Expected result |
|---|---|---|
| T01 | Normal input | 24 records pass |
| T02 | Missing duration | Validation fails with missing-field message |
| T03 | Unsupported stage | Validation fails with constraint message |

Observed results are recorded in `validation-template.csv`. Re-run `python -m unittest discover -s tests -v` and the validator before final submission, then capture your own terminal/GitHub screenshots as evidence.

## Branch and release path
Use `main` as the stable branch and `feature/data-validation` for work. Push the feature branch, open a pull request, wait for review and CI checks, merge to `main`, then create a version tag/release. Enable branch protection for `main` in GitHub Settings; a CI workflow by itself does not enforce branch protection.

## Limitations
The detailed allowed values are documented assumptions for this fictional exercise because the learning guide does not provide a full business rule list. No real client or production data is used.
