# Learning Milestones

[Roadmap](ROADMAP.md) · [Foundation notes](notes.md) · [CI runs](https://github.com/WorkOfMinh/software-engineering-notes/actions)

These milestones track completed exercises and supporting
evidence for mentor review.

AI assisted with the study materials, examples and tests.

## Milestone overview

| ID | Topic | Status | Evidence |
| --- | --- | --- | --- |
| M01 | Top-down Approach & XMind | Completed | [Theory and functional decomposition](docs/01-top-down-approach/README.md) |
| M02 | Requirements Engineering | Ready for review | [Hotel booking case study](docs/04-requirements-engineering/hotel-booking/README.md) · [Traceability matrix](docs/04-requirements-engineering/hotel-booking/traceability-matrix.md) |
| M03 | SOLID Principles | Completed | [Five principles and 16 unit tests](docs/03-solid-principles/README.md) |
| M04 | Design Patterns | Completed | [10 design patterns](README.md#design-patterns) |
| M05 | Unit Testing & CI | Completed | [Theory and exercises](docs/05-unit-testing/README.md) · [Workflow](.github/workflows/tests.yml) |
| M06 | Clean Code & Code Quality | Completed | [Refactoring](docs/02-clean-code/README.md) · [Quality metrics](docs/02-clean-code/metrics/README.md) · [Static analysis](docs/02-clean-code/static-analysis/README.md) · [Code review](docs/02-clean-code/code-review.md) |

## M01 — Top-down Approach & XMind

- Functional decomposition
- Hierarchical problem analysis
- Business rules and constraints
- Library borrowing example
- Mind map visualization

[View XMind source](docs/01-top-down-approach/examples/borrow.xmind)

[View visualization](docs/01-top-down-approach/examples/borrow.png)

## M02 — Requirements Engineering

[Case study](docs/04-requirements-engineering/hotel-booking/README.md) · [Open questions and coverage gaps](docs/04-requirements-engineering/hotel-booking/traceability-matrix.md)

- 8 stakeholders, 12 stakeholder needs and 10 functional groups.
- 20 functional requirements, 7 quality targets and 12 proposed rules.
- 13 use cases, 4 detailed specifications, 10 stories and 21 written scenarios.
- A sitemap and four guest flows.

The review found 9 direct examples, 4 partial matches, 6 gaps and 1 pending scope decision across 20 functional requirements. The scenarios have not been executed. Stakeholder validation remains open.

## M03 — SOLID Principles

- Single Responsibility Principle
- Open/Closed Principle
- Liskov Substitution Principle
- Interface Segregation Principle
- Dependency Inversion Principle

Includes before-and-after implementations and 16 unit tests.

## M04 — Design Patterns

| Category | Patterns | Tests |
| --- | ---: | ---: |
| [Creational](patterns/Creational-01-02/) | 2 | 10 |
| [Structural](patterns/Structural-03-05/) | 3 | 16 |
| [Behavioral](patterns/Behavioral-06-10/) | 5 | 29 |
| Total | 10 | 55 |

Each pattern includes three learning outputs.

1. Practical examples, diagrams and basic unit tests.
2. Framework references and illustrative examples.
3. Advanced exercises, implementations and unit tests.

## M05 — Unit Testing & CI

### Learning Materials

[Unit Testing Theory and Practical Exercises](docs/05-unit-testing/README.md)

### Local Verification

| Metric | Result |
| --- | ---: |
| Unit tests | 90 |
| Passed | 90 |
| Failed | 0 |
| Test suites | 6 |
| Statements | 381 |
| Branches | 56 |
| Statement coverage | 100% |
| Branch coverage | 100% |
| Total coverage | 100% |
| Selected mutants | 5 |
| Mutation score | 100% |
| Minimum CI coverage threshold | 95% |

### Topics Covered

- Unit Testing Fundamentals
- Testing Levels and Types
- Testing Pyramid
- Arrange, Act, Assert
- Test Fixtures
- Equivalence Partitioning
- Boundary Value Analysis
- Test Doubles
- Exception Testing
- State Transition Testing
- Code Coverage
- Test-Driven Development
- Regression Testing
- FIRST Principles
- Testing Best Practices and Anti-patterns
- Mutation Testing
- Continuous Integration

### Practical Exercise 01 — Code Coverage

Improved the existing test suite from 67 to 78 tests,
increasing measured coverage from 95% to 100%.

[Coverage analysis](docs/05-unit-testing/coverage/README.md)

### Practical Exercise 02 — Test-Driven Development

Implemented a password validator through incremental
Red-Green-Refactor cycles.

The initial implementation covered six functional
requirements with ten unit tests.

[TDD exercise](docs/05-unit-testing/tdd/README.md)

### Practical Exercise 03 — Mutation Testing

Introduced five controlled mutations to evaluate
the effectiveness of the existing tests.

The initial suite detected three mutants.

Two additional regression tests improved the mutation
score from 60% to 100% for the selected mutants.

[Mutation testing experiment](docs/05-unit-testing/mutation-testing/README.md)

### Continuous Integration

GitHub Actions runs six test suites and a separate
coverage quality gate.

The minimum combined coverage threshold is 95%.

[Workflow configuration](.github/workflows/tests.yml)

### Key Findings

- Test coverage and test effectiveness are distinct metrics.
- Full coverage does not guarantee complete fault detection.
- Boundary testing improves validation reliability.
- Test isolation improves reproducibility.
- Automated quality gates support continuous integration.

## M06 — Clean Code & Code Quality

### Topics Covered

- Meaningful naming
- Clean Code principles
- DRY, KISS and YAGNI
- Separation of Concerns
- Refactoring techniques
- Guard clauses
- Code quality metrics
- Cyclomatic Complexity
- Cognitive Complexity
- Maintainability Index
- Halstead metrics
- Regression testing

### Practical Exercise 01 — Refactoring

Refactored a pricing calculation while preserving
the original function entry point.

Seven regression tests verify the selected input scenarios.

[Refactoring exercise](docs/02-clean-code/README.md)

### Practical Exercise 02 — Code Quality Analysis

Compared the original and refactored implementations
using Radon 6.0.1.

| Metric | Before | After |
| --- | ---: | ---: |
| Maximum CC | 5 | 4 |
| Average CC | 5.00 | 2.50 |
| Estimated Cognitive Complexity | 7 | 3 |
| Maintainability Index | 63.35 | 64.07 |
| Halstead Effort | 345.23 | 193.59 |

[Full metrics report](docs/02-clean-code/metrics/README.md)

### Practical Exercise 03 — Static Code Analysis

Established a baseline using Ruff, Black and Mypy.

Applied automatic fixes, manual refactoring and explicit
type annotations across the existing Python examples.

| Metric | Before | After |
| --- | ---: | ---: |
| Reported lint violations | 18 | 0 |
| Intentional lint exceptions | 0 | 1 |
| Static type errors | 11 | 0 |
| Unformatted files | 9 | 0 |
| Formatting compliance | 68.97% | 100% |
| Validator complexity | 10 | 9 |
| Validator maintainability | 64.53 | 65.44 |

[Static analysis report](docs/02-clean-code/static-analysis/README.md)

### Practical Exercise 04 — Formatting and Type Safety

- Compared Ruff Formatter and Black.
- Selected Ruff as the primary formatter.
- Applied explicit type annotations.
- Distinguished class and instance variables.
- Applied structural typing through Protocol.
- Reviewed type inference and generic collections.

[Formatting comparison](docs/02-clean-code/static-analysis/formatting/README.md)

### Practical Exercise 05 — Automated Quality Gates

Centralized quality settings in pyproject.toml.

Extended GitHub Actions with automated checks for:

- Unit testing
- Statement and branch coverage
- Ruff linting
- Ruff formatting
- Mypy type checking
- Mutation testing

[Configuration](pyproject.toml)
· [Workflow](.github/workflows/tests.yml)

### Practical Exercise 06 — Code Review

Reviewed the CI workflow and documented five findings
covering consistency, maintainability, test discovery,
failure handling and workflow naming.

Recorded resolutions, deferred improvements and
implementation trade-offs.

[Code review report](docs/02-clean-code/code-review.md)

### Key Takeaways

- Code quality requires multiple complementary checks.
- Refactoring should preserve observable behavior.
- Static analysis can identify issues missed by unit tests.
- Quality metrics require contextual interpretation.
- Automated quality gates improve consistency.
- Review findings should include evidence and justification.

### CI Verification

The updated Python Code Quality workflow completed
successfully on GitHub Actions.

| Metric | Result |
| --- | --- |
| Workflow | Python Code Quality |
| Workflow run | #11 |
| Commit | c40c735 |
| Branch | main |
| Successful jobs | 11/11 |
| Failed jobs | 0 |
| Execution time | 32 seconds |
| Status | Passed |

The workflow verified six unit test suites, static analysis,
formatting, type checking, coverage and mutation testing.

[Verified commit](https://github.com/WorkOfMinh/software-engineering-notes/commit/c40c735)
· [CI history](https://github.com/WorkOfMinh/software-engineering-notes/actions)
