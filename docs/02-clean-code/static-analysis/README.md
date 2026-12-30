# Static Analysis and Code Quality Improvement

[Clean Code](../README.md) · [Repository](../../../README.md) · [Quality Metrics](../metrics/README.md)

## 1. Objective

Evaluate and improve the quality of existing Python examples
through static analysis, formatting, type checking and
regression testing.

The exercise focuses on maintainability, readability,
type safety and preservation of existing behavior.

## 2. Scope and Environment

The analysis covers 29 Git-tracked Python files across
the design pattern examples and practical exercises.

| Tool | Version | Purpose |
|---|---|---|
| Python | 3.12.10 | Runtime |
| Ruff | 0.17.8 | Linting and formatting |
| Black | 26.12.0 | Formatter comparison |
| Mypy | 2.5.0 | Static type checking |
| Radon | 6.0.1 | Code metrics |
| Coverage.py | 7.18.1 | Statement and branch coverage |

[Environment details](before/versions.txt)

## 3. Before and After

| Metric | Before | After |
|---|---:|---:|
| Reported lint violations | 18 | 0 |
| Intentional lint exceptions | 0 | 1 |
| Mypy errors | 11 | 0 |
| Files with type errors | 4 | 0 |
| Unformatted Python files | 9 | 0 |
| Ruff formatting compliance | 68.97% | 100% |
| Validator cyclomatic complexity | 10 | 9 |
| Validator maintainability index | 64.53 | 65.44 |
| Measured statements | 376 | 381 |
| Measured branches | 58 | 56 |
| Statement coverage | 100% | 100% |
| Branch coverage | 100% | 100% |
| Mutation score | 100% | 100% |

The initial lint report contained 18 violations.
Seventeen were resolved through code changes.
One educational example received a documented exception.

## 4. Linting

### Initial findings

| Rule | Description | Count | Resolution |
|---|---|---:|---|
| I001 | Unsorted imports | 13 | Automatic fix |
| UP035 | Deprecated imports | 2 | Automatic fix |
| SIM102 | Nested conditions | 1 | Documented exception |
| SIM103 | Unnecessary Boolean return | 1 | Manual refactoring |
| SIM117 | Nested context managers | 1 | Manual refactoring |

### Automatic fixes

Import ordering and deprecated typing imports were corrected
using Ruff's safe fixes.

The resulting changes were reviewed before committing.

### Manual refactoring

The password validator was simplified by returning
the Boolean expression directly.

Before:

```python
if any(char.isspace() for char in password):
    return False

return True
```

After:

```python
return not any(char.isspace() for char in password)
```

The Factory Method validation test was also updated
to combine nested context managers.

### Intentional exception

The original Clean Code example contains nested conditions
to demonstrate the effects of refactoring.

The following exception preserves the original example
and its recorded metrics.

```toml
[tool.ruff.lint.per-file-ignores]
"docs/02-clean-code/before.py" = ["SIM102"]
```

All other selected lint rules remain active for this file.

### Evidence

- [Initial lint report](before/ruff.txt)
- [Initial lint statistics](before/ruff-statistics.txt)
- [Final lint report](after/ruff.txt)

## 5. Formatting

Ruff and Black were evaluated against the same
29 Python files.

| Formatter | Files requiring formatting |
|---|---:|
| Ruff | 9 |
| Black | 8 |

One observed difference involved a blank line after
a test class declaration.

Ruff was selected as the primary formatter to simplify
tool configuration and maintenance.

After formatting, both Ruff and Black accepted all 29 files.

[Formatter comparison](formatting/README.md)

## 6. Static Type Checking

Mypy initially reported 11 errors across four files.

| Problem | Resolution |
|---|---|
| Undeclared Singleton attributes | Explicit attribute annotations |
| Shared Singleton references | ClassVar and optional types |
| Unknown adapter interface | Protocol-based collection typing |
| Empty list inference | Explicit list[str] annotation |

### Example — Type inference

Before:

```python
messages = []
```

After:

```python
messages: list[str] = []
```

### Example — Structural typing

```python
class Source(Protocol):
    def read(self) -> Ticket: ...
```

```python
sources: list[Source] = [
    MailAdapter(inbox),
    FormAdapter(form),
]
```

The shared protocol makes the expected behavior explicit
and supports additional compatible implementations.

The reported errors were resolved without introducing
type-ignore directives.

Mypy passed under the configured checking level.
Strict mode was outside the scope of this exercise.

### Evidence

- [Initial Mypy report](before/mypy.txt)
- [Final Mypy report](after/mypy.txt)

## 7. Code Metrics

The password validator was measured before and after
manual refactoring.

| Metric | Before | After |
|---|---:|---:|
| Cyclomatic complexity | 10 | 9 |
| Complexity rank | B | B |
| Maintainability index | 64.53 | 65.44 |
| Lines of code | 20 | 17 |
| Logical lines | 13 | 11 |
| Source lines | 13 | 11 |
| Halstead volume | 25.27 | 33.00 |
| Halstead difficulty | 1.00 | 1.00 |
| Halstead effort | 25.27 | 33.00 |

Cyclomatic complexity decreased after removing
an unnecessary conditional branch.

Halstead volume increased because the expression changed
the operators and operands counted by Radon.

These results demonstrate why multiple metrics should be
considered when reviewing code quality.

[Final code metrics](after/complexity.txt)

## 8. Regression Testing

Regression testing was performed across six test suites.

| Test suite | Tests |
|---|---:|
| Creational Patterns | 10 |
| Structural Patterns | 16 |
| Behavioral Patterns | 29 |
| Clean Code | 7 |
| SOLID Principles | 16 |
| TDD Password Validator | 12 |
| Total | 90 |

The coverage report contains 15 measured implementation files,
381 statements and 56 branches.

All measured statements and branches were covered.

Mutation testing detected all five selected mutations
in the password validator.

These results apply to the selected test cases and
measurement scope. Additional defects may still exist.

### Evidence

- [Unit tests](after/unit-tests.txt)
- [Coverage report](after/coverage.txt)
- [Mutation testing](after/mutation.txt)

## 9. Lessons Learned

- Passing tests alone cannot establish overall code quality.
- Formatting, linting and type checking address different concerns.
- Automatic fixes should be reviewed before committing.
- Educational examples may require narrowly scoped exceptions.
- Type annotations can make existing design contracts explicit.
- Code quality metrics should be interpreted together.
- Regression testing helps detect unintended behavioral changes.
- String-based mutation generation can be sensitive to source changes.

## 10. Reproduction

Run the following commands from the repository root.

```powershell
$pyFiles = @(git ls-files -- 'patterns/*.py' 'docs/*.py')

python -m ruff check patterns docs

python -m ruff format --check @pyFiles

python -m mypy patterns docs

python -m radon cc patterns docs -s -a

python -m radon mi patterns docs -s

python docs/05-unit-testing/mutation-testing/run_mutations.py
```

Unit test and coverage instructions are available in the
[repository README](../../../README.md).

## 11. Configuration

The repository centralizes linting, formatting, type checking
and coverage settings in [pyproject.toml](../../../pyproject.toml).

## 12. References

- [Ruff](https://docs.astral.sh/ruff/)
- [Black](https://black.readthedocs.io/en/stable/)
- [Mypy](https://mypy.readthedocs.io/en/stable/)
- [Radon](https://radon.readthedocs.io/en/latest/)
- [Coverage.py](https://coverage.readthedocs.io/en/latest/)
- [Python unittest](https://docs.python.org/3.12/library/unittest.html)
