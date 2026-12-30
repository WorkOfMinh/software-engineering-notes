# Software Engineering Notes

[![Python Code Quality](https://github.com/WorkOfMinh/software-engineering-notes/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/WorkOfMinh/software-engineering-notes/actions/workflows/tests.yml)

A collection of software engineering notes, practical
exercises, diagrams and automated tests developed
throughout a mentorship program.

[Learning Milestones](MILESTONES.md) · [Learning Roadmap](ROADMAP.md) · [Foundation Notes](notes.md)

## Repository Overview

| Metric | Result |
| --- | ---: |
| Design patterns | 10 |
| SOLID principles | 5 |
| Unit tests | 90 |
| Test suites | 6 |
| Statement coverage | 100% |
| Branch coverage | 100% |
| Total coverage | 100% |
| Selected mutations | 5 |
| Mutation score | 100% |
| Python files analyzed | 29 |
| Reported lint violations | 0 |
| Documented lint exceptions | 1 |
| Static type errors | 0 |
| Formatting compliance | 100% |
| Configured CI jobs | 11 |

Results reflect the latest recorded local analysis and
the configured measurement scope.

[Static analysis report](docs/02-clean-code/static-analysis/README.md)

## Learning Topics

| ID | Topic | Learning Materials |
| --- | --- | --- |
| M01 | Top-down Approach & XMind | [Theory and functional decomposition](docs/01-top-down-approach/README.md) |
| M02 | Requirements Engineering | [Hotel booking case study](docs/04-requirements-engineering/hotel-booking/README.md) · [Traceability matrix](docs/04-requirements-engineering/hotel-booking/traceability-matrix.md) |
| M03 | SOLID Principles | [Theory and Python examples](docs/03-solid-principles/README.md) |
| M04 | Design Patterns | [Pattern catalog](#design-patterns) |
| M05 | Unit Testing & CI | [Theory and practical exercises](docs/05-unit-testing/README.md) |
| M06 | Clean Code & Code Quality | [Refactoring](docs/02-clean-code/README.md) · [Metrics](docs/02-clean-code/metrics/README.md) · [Static Analysis](docs/02-clean-code/static-analysis/README.md) · [Code Review](docs/02-clean-code/code-review.md) |

## Start with One Example

A coordinator assigns a ticket first to A, then to B,
then to C. Who owns it after two undo operations?

1. Read the [user story and acceptance criteria](notes.md).
2. Follow the assignment history in [command.py](patterns/Behavioral-06-10/command.py).
3. Check how [test_lifo](patterns/Behavioral-06-10/test_command.py)
   verifies that the first undo restores B and the second restores A.

## Design Patterns

Each pattern includes three learning outputs.

1. Practical examples, diagrams, source code and basic unit tests.
2. Framework references and illustrative implementations.
3. Advanced exercises, solutions and unit tests.

| Group | Patterns | Tests |
| --- | --- | ---: |
| [Creational](patterns/Creational-01-02/README.md) | Singleton, Factory Method | 10 |
| [Structural](patterns/Structural-03-05/README.md) | Adapter, Decorator, Facade | 16 |
| [Behavioral](patterns/Behavioral-06-10/README.md) | Strategy, State, Observer, Command, Chain of Responsibility | 29 |
| Total | 10 patterns | 55 |

Framework snippets are illustrative.
Automated tests cover the Python implementations.

## Unit Testing

| Test Suite | Tests |
| --- | ---: |
| Creational Patterns | 10 |
| Structural Patterns | 16 |
| Behavioral Patterns | 29 |
| Clean Code | 7 |
| SOLID Principles | 16 |
| TDD Password Validator | 12 |
| Total | 90 |

### Run the Tests

Use Python 3.12 from the repository root.

The exercises and unit tests use the Python standard library.

```powershell
python -m unittest discover -s patterns/Creational-01-02 -v
python -m unittest discover -s patterns/Structural-03-05 -v
python -m unittest discover -s patterns/Behavioral-06-10 -v
python -m unittest discover -s docs/02-clean-code -v
python -m unittest discover -s docs/03-solid-principles -v
python -m unittest discover -s docs/05-unit-testing/tdd -v
```

All six commands should finish with `OK`.

### Code Coverage

Install the coverage measurement tool.

```powershell
python -m pip install coverage==7.18.1
```

Run all test suites with branch coverage enabled.

```powershell
$directories = @(
    "patterns/Creational-01-02",
    "patterns/Structural-03-05",
    "patterns/Behavioral-06-10",
    "docs/02-clean-code",
    "docs/03-solid-principles",
    "docs/05-unit-testing/tdd"
)

python -m coverage erase

foreach ($directory in $directories) {
    python -m coverage run `
        --branch `
        --append `
        "--source=patterns,docs" `
        "--omit=*/test_*.py" `
        -m unittest discover -s $directory -v

    if ($LASTEXITCODE -ne 0) {
        throw "Tests failed in $directory"
    }
}

python -m coverage report -m --fail-under=95
python -m coverage html
```

Open `htmlcov/index.html` to inspect the detailed report.

[View coverage analysis and improvements](docs/05-unit-testing/coverage/README.md)

### Mutation Testing

An educational mutation testing experiment evaluates
the effectiveness of the password validator test suite.

| Metric | Before | After |
| --- | ---: | ---: |
| Unit tests | 10 | 12 |
| Code coverage | 100% | 100% |
| Killed mutants | 3/5 | 5/5 |
| Mutation score | 60% | 100% |

Two additional regression tests detected previously
surviving mutants without changing the implementation.

Run the experiment from the repository root.

```powershell
python docs/05-unit-testing/mutation-testing/run_mutations.py
```

[Mutation testing analysis](docs/05-unit-testing/mutation-testing/README.md)

## Code Quality

The repository uses automated checks and practical exercises
to evaluate maintainability, readability and type safety.

| Tool | Purpose |
| --- | --- |
| Ruff | Linting, import sorting and formatting |
| Black | Formatter comparison |
| Mypy | Static type checking |
| Radon | Complexity and maintainability analysis |
| Coverage.py | Statement and branch coverage |
| unittest | Unit and regression testing |

### Configuration

Quality settings are centralized in
[pyproject.toml](pyproject.toml).

### Install development tools

```powershell
python -m pip install ruff==0.17.8 mypy==2.5.0 coverage==7.18.1 radon==6.0.1
```

Black is optional and was used for the formatter comparison.

### Run static analysis

```powershell
$pyFiles = @(git ls-files -- 'patterns/*.py' 'docs/*.py')

if ($pyFiles.Count -eq 0) {
    throw "No tracked Python files found"
}

python -m ruff check patterns docs

python -m ruff format --check @pyFiles

python -m mypy patterns docs

python -m radon cc patterns docs -s -a

python -m radon mi patterns docs -s
```

### Practical reports

- [Code quality metrics](docs/02-clean-code/metrics/README.md)
- [Static analysis and improvement report](docs/02-clean-code/static-analysis/README.md)
- [Ruff and Black comparison](docs/02-clean-code/static-analysis/formatting/README.md)
- [Code review findings](docs/02-clean-code/code-review.md)

## Continuous Integration

GitHub Actions runs automated quality checks on pushes
and pull requests targeting the main branch.

The workflow also supports manual execution.

| Job group | Jobs | Acceptance criteria |
| --- | ---: | --- |
| Unit testing | 6 | All test suites pass |
| Code coverage | 1 | Combined coverage of at least 95% |
| Ruff lint | 1 | No violations under configured rules |
| Ruff format | 1 | All tracked Python files formatted |
| Mypy | 1 | No reported type errors |
| Mutation testing | 1 | All five selected mutants detected |
| Total | 11 | All configured checks pass |

- [Workflow configuration](.github/workflows/tests.yml)
- [GitHub Actions history](https://github.com/WorkOfMinh/software-engineering-notes/actions)
- [Code quality configuration](pyproject.toml)

## References

- [Design Patterns — Refactoring Guru](https://refactoring.guru/design-patterns/catalog)
- [Python unittest documentation](https://docs.python.org/3.12/library/unittest.html)
- [Coverage.py documentation](https://coverage.readthedocs.io/en/latest/)
- [GitHub Actions documentation](https://docs.github.com/en/actions)

## Acknowledgements

AI tools assisted with drafting study notes, examples,
diagrams and test cases.

The repository tracks ongoing learning and practical exercises.
