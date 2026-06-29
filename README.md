# config-impact-lint

`config-impact-lint` is a small local CLI that score risky configuration diffs before deployment.

## Why it is useful

Small config edits can cause large production changes. This CLI gives reviewers a quick risk pass over config diffs and release notes.

## Key features

- reads text, JSON, JSONL, or CSV inputs
- returns Markdown or JSON reports
- supports severity-based CI exit codes
- keeps all checks deterministic and offline
- includes focused rules for this project:
- `sharp-timeout-change`: timeout changed to a risky value
- `cache-disabled`: cache appears disabled
- `global-feature-enable`: feature appears globally enabled

## Installation

```bash
python -m pip install -e ".[dev]"
```

## Usage

```bash
config-impact-lint examples/sample.txt
config-impact-lint examples/sample.txt --json
config-impact-lint path/to/input.txt --fail-on medium --out report.md
python -m config_impact_lint --help
```

Example input:

```text
timeout changed from 30s to 1s cache disabled feature enabled for all
```

## CLI options

```text
config-impact-lint INPUT [--format auto|text|jsonl|csv|json] [--json]
             [--fail-on low|medium|high] [--out PATH]
```

`INPUT` is any configuration diff or deployment notes. The tool exits with code `2` when findings meet the selected
threshold, which makes it easy to use in GitHub Actions or release checks.

## Workflow

```mermaid
flowchart LR
    A[input file] --> B[format reader]
    B --> C[project-specific rules]
    C --> D[risk score]
    D --> E[Markdown or JSON report]
```

## Tests

```bash
ruff check .
pytest
python -m config_impact_lint --help
```

## License

MIT
