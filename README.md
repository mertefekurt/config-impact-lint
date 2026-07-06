# Config Impact Lint

This repository turns a tiny plain text into reviewable signals for configuration review.

![Config Impact Lint cover](assets/readme-cover.svg)

## Checks in plain language

- `sharp-timeout-change` - timeout changed to a risky value (high); Run load and rollback checks before deploy..
- `cache-disabled` - cache appears disabled (medium); Estimate load impact and warmup behavior..
- `global-feature-enable` - feature appears globally enabled (low); Confirm staged rollout and monitoring..

## Inspection line

![Workflow diagram](assets/readme-diagram.svg)

## Try the fixture

```bash
git clone https://github.com/mertefekurt/config-impact-lint.git
cd config-impact-lint
python -m pip install -e ".[dev]"
config-impact-lint examples/sample.txt
```

## Maintenance rhythm

```bash
ruff check .
pytest
python -m config_impact_lint --help
```
