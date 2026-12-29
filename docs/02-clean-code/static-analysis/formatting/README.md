# Code Formatting — Ruff vs Black

## Objective

Compare two Python formatters, evaluate their differences,
and establish a consistent formatting standard.

## Environment

| Tool | Version |
|---|---|
| Python | 3.12.10 |
| Ruff | 0.17.8 |
| Black | 26.12.0 |

## Scope

29 Git-tracked Python files under `patterns/` and `docs/`.

## Results

| Metric | Before | After |
|---|---:|---:|
| Python files | 29 | 29 |
| Ruff files requiring formatting | 9 | 0 |
| Black files requiring formatting | 8 | 0 |
| Ruff formatting compliance | 68.97% | 100% |
| Black formatting compliance | 72.41% | 100% |
| Ruff lint violations | 1 | 1 |

## Observed difference

Ruff removed an empty line immediately after the
`TestPassword` class declaration.

Black accepted the original layout and also accepted
the result produced by Ruff.

- [Ruff diff](ruff-diff.txt)
- [Black diff](black-diff.txt)

## Formatting decision

Ruff was selected as the primary formatter because the
repository already uses Ruff for linting and import sorting.

Using one formatter simplifies configuration and CI maintenance.

## Idempotency

A subsequent Ruff formatting check reported that all
29 files were already formatted.

## Validation

Formatting changes were reviewed separately from
behavioral refactoring.

The remaining SIM102 violation belongs to an intentional
before-refactoring example.

## Reproduction

```powershell
$pyFiles = @(git ls-files -- 'patterns/*.py' 'docs/*.py')

python -m ruff format --check --target-version py312 @pyFiles

python -m black --check --target-version py312 @pyFiles
```

## References

- [Ruff Formatter](https://docs.astral.sh/ruff/formatter/)
- [Black Documentation](https://black.readthedocs.io/en/stable/)
