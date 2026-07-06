<img src="assets/readme-cover.svg" alt="Config Impact Lint cover" width="100%" />

# Config Impact Lint

Score risky configuration diffs before deployment.

![stack](https://img.shields.io/badge/stack-Python-dc2626?style=flat-square) ![python](https://img.shields.io/badge/python-3.11-7c3aed?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-0891b2?style=flat-square) ![ci](https://img.shields.io/badge/ci-GitHub%20Actions-b45309?style=flat-square)

## Workflow

1. Collect the review notes or exported records.
2. Run `config-impact-lint` against the file.
3. Read the findings in Markdown, or switch to JSON for automation.
4. Fail CI only at the severity level you care about.

## Checks

| Rule | Severity | What it catches |
| --- | --- | --- |
| `sharp-timeout-change` | high | timeout changed to a risky value |
| `cache-disabled` | medium | cache appears disabled |
| `global-feature-enable` | low | feature appears globally enabled |

## Command line

```bash
python -m pip install -e ".[dev]"
config-impact-lint examples/sample.txt
config-impact-lint examples/sample.txt --json --fail-on medium
```

## Sample risky input

```text
examples/sample.txt
```

## Project shape

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
.gitignore      project file
pyproject.toml  package metadata
```
