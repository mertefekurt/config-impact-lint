# Config Impact Lint

Score risky configuration diffs before deployment. I keep it small because this kind of check is most useful when it can run beside the work, not after the work has already shipped.

<img src="assets/readme-cover.svg" alt="Config Impact Lint cover" width="100%" />

## Review checklist

- [ ] timeout changed to a risky value (`sharp-timeout-change`, high)
- [ ] cache appears disabled (`cache-disabled`, medium)
- [ ] feature appears globally enabled (`global-feature-enable`, low)

## Command path

```bash
git clone https://github.com/mertefekurt/config-impact-lint.git
cd config-impact-lint
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
config-impact-lint examples/sample.txt
config-impact-lint examples/sample.txt --json
```

## Fixture worth keeping

```text

```

## Files I look at first

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
.gitignore      project file
pyproject.toml  package metadata
```
