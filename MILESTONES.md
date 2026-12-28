# Learning Milestones

[Roadmap](ROADMAP.md) · [Foundation notes](notes.md) · [CI runs](https://github.com/WorkOfMinh/software-engineering-notes/actions)

These milestones track completed exercises and supporting
evidence for mentor review.

AI assisted with the study materials, examples and tests.

## Milestone overview

| ID | Topic | Status | Evidence |
| --- | --- | --- | --- |
| M01 | Top-down Approach & XMind | Completed | [Theory and functional decomposition](docs/01-top-down-approach/README.md) |
| M02 | Requirements Engineering | In progress | [User stories, INVEST and acceptance criteria](notes.md#requirement-engineering) |
| M03 | SOLID Principles | Completed | [Five principles and 16 unit tests](docs/03-solid-principles/README.md) |
| M04 | Design Patterns | Completed | [10 design patterns](README.md#design-patterns) |
| M05 | Unit Testing & CI | In progress | [Coverage analysis](docs/05-unit-testing/coverage/README.md) · [TDD practical](docs/05-unit-testing/tdd/README.md) · [Workflow](.github/workflows/tests.yml) |
| M06 | Clean Code & Code Quality | In progress | [Refactoring examples and tests](docs/02-clean-code/README.md) |

## M01 — Top-down Approach & XMind

- Functional decomposition
- Hierarchical problem analysis
- Business rules and constraints
- Library borrowing example
- Mind map visualization

[View XMind source](docs/01-top-down-approach/examples/borrow.xmind)

[View visualization](docs/01-top-down-approach/examples/borrow.png)

## M02 — Requirements Engineering

- User stories
- Use cases
- INVEST principles
- Acceptance criteria

Further practice is planned for requirement specifications,
use case diagrams and information architecture.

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

### Local verification

| Metric | Result |
| --- | ---: |
| Unit tests | 88 |
| Passed | 88 |
| Failed | 0 |
| Test suites | 6 |
| Statements | 376 |
| Branches | 58 |
| Statement coverage | 100% |
| Branch coverage | 100% |
| Total coverage | 100% |
| Minimum CI coverage threshold | 95% |

### Testing techniques

- Arrange, Act, Assert
- Test fixtures
- Equivalence Partitioning
- Boundary Value Analysis
- Test Doubles
- Exception Testing
- State Transition Testing
- Code Coverage
- Test-Driven Development
- Regression Testing

### Practical exercises

#### Code Coverage

Improved the existing test suite from 67 to 78 tests,
increasing measured coverage from 95% to 100%.

[Coverage analysis and evidence](docs/05-unit-testing/coverage/README.md)

#### Test-Driven Development

Implemented a password validator through incremental
Red-Green-Refactor cycles.

The exercise includes six functional requirements,
ten unit tests, boundary cases and validation rules.

- [TDD documentation](docs/05-unit-testing/tdd/README.md)
- [Implementation](docs/05-unit-testing/tdd/password_validator.py)
- [Unit tests](docs/05-unit-testing/tdd/test_password_validator.py)

### Continuous Integration

The GitHub Actions workflow runs six test suites
and enforces a minimum combined coverage threshold of 95%.

[GitHub Actions workflow](.github/workflows/tests.yml)

### Remaining topics

- Testing best practices
- Testing anti-patterns

## M06 — Clean Code & Code Quality

- Meaningful naming
- Separation of responsibilities
- Refactoring
- Behavior preservation
- Seven regression tests

Further exercises will cover automated code quality checks.

## Review questions

- M01 — How can a complex requirement be decomposed?
- M02 — What makes a requirement testable?
- M03 — Which design changes improve maintainability?
- M04 — When should a design pattern be introduced?
- M05 — Why can fully covered code still contain defects?
- M06 — How can behavior be preserved during refactoring?