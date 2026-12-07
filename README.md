# DevOps Internship – Task 01: Set up repository workflow

## Project summary
This repository demonstrates a simple Git branch and protected-release workflow, plus validation of the supplied fictional practice dataset. The dataset contains 24 records and five fields. No real customer, student, production, or account data is used.

## Repository structure
```text
.
├── .github/workflows/validate.yml
├── data/
│   ├── data-dictionary.csv
│   └── practice-data.csv
├── docs/workflow.mmd
├── src/validate_data.py
├── tests/test_validation.py
├── validation-template.csv
└── README.md
```

## Requirements
- Python 3.10 or newer
- Git

## Run locally (Windows PowerShell)
```powershell
py -m src.validate_data data/practice-data.csv
py -m unittest discover -s tests -v
```
If the first command does not work because `src` is not a Python package, use:
```powershell
py src/validate_data.py data/practice-data.csv
```

## Validation rules
- Required columns: `run_id`, `stage`, `status`, `duration_seconds`, `version`.
- Every field must have a non-empty value.
- `run_id` must match `RUN-` followed by four digits and must be unique.
- Allowed stages: `received`, `processing`, `shipped`, `complete`.
- Allowed statuses: `pending`, `open`, `closed`.
- `duration_seconds` must be a whole number greater than or equal to zero.
- Allowed versions: `Version 1` through `Version 5`.
- Original input is preserved; validation does not silently change missing or invalid values.

## Test cases
1. Normal input: all 24 supplied records should pass.
2. Missing input: a blank `duration_seconds` value should fail and be identified.
3. Constraint violation: an unsupported stage should fail and be identified.

Expected and observed outcomes are recorded in `validation-template.csv`. Run the tests locally before submission; do not claim a test passed unless you have run it and observed the output.

## Git branch and release workflow
1. Keep `main` as the stable branch.
2. Create a task branch, for example `feature/data-validation`.
3. Make changes and run validation/tests.
4. Commit and push the feature branch.
5. Open a Pull Request into `main` and review the changes.
6. Merge only after checks pass and review is complete.
7. Create a version tag such as `v1.0.0` for a release.

### Protect `main` on GitHub
In the repository, open **Settings → Branches → Add branch protection rule** (or the repository ruleset page if GitHub shows that instead). Target `main`, require a pull request before merging, require status checks to pass, and prevent force pushes/deletion where available. Save the rule. GitHub may require a qualifying plan or repository configuration for some protection options; if unavailable, document the limitation and still use pull requests.

## Workflow diagram
See [`docs/workflow.mmd`](docs/workflow.mmd). GitHub can render Mermaid in Markdown; paste the diagram into a Markdown preview if needed.

## CI
The GitHub Actions workflow in `.github/workflows/validate.yml` runs the CSV validator and unit tests on pushes to `main`/feature branches and on pull requests to `main`.

## Assumptions and limitations
- The stage, status, version, and ID rules are documented practice constraints defined for this demonstration because the brief does not specify detailed validation rules.
- The input records are fictional practice data only.
- The GitHub branch protection rule must be enabled manually in repository settings; a workflow file alone does not protect a branch.
- This repository does not connect to real accounts, deployment environments, or production systems.
## DevOps Repository Workflow

This project demonstrates a basic DevOps repository workflow.

### Tools Used
- Python
- Git
- GitHub
- GitHub Actions

### Project Features
- CSV data validation
- Input validation
- Automated test cases
- Git branch workflow
- Protected release path

### Validation
The project contains 24 synthetic records.
Three validation test cases are included:
1. Normal input
2. Missing input
3. Constraint violation

### Workflow
Feature Branch → Pull Request → Review → Main Branch