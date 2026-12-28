# Software Engineering Notes

[![Python Unit Tests](https://github.com/WorkOfMinh/software-engineering-notes/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/WorkOfMinh/software-engineering-notes/actions/workflows/tests.yml)

[Learning Milestones](MILESTONES.md)

The repository includes 10 design patterns, clean code refactoring exercises, and 57 Python unit tests.

[Foundation notes](notes.md) · [Learning roadmap](ROADMAP.md)

## Start with one example

A coordinator assigns a ticket first to A, then to B, then to C. Who owns it after two undo operations?

1. Read the [user story and acceptance criteria](notes.md).
2. Follow the assignment history in [command.py](patterns/Behavioral-06-10/command.py).
3. Check how [test_lifo](patterns/Behavioral-06-10/test_command.py) verifies that the first undo restores B and the second restores A.

## Design patterns

Each group README links the examples to diagrams, framework references and advanced exercises. The framework snippets are illustrative. The test suite covers the Python examples only.

| Group | Patterns | Tests |
| --- | --- | ---: |
| [Creational](patterns/Creational-01-02/README.md) | Singleton, Factory Method | 10 |
| [Structural](patterns/Structural-03-05/README.md) | Adapter, Decorator, Facade | 15 |
| [Behavioral](patterns/Behavioral-06-10/README.md) | Strategy, State, Observer, Command, Chain of Responsibility | 25 |

## Run the tests

Use Python 3.12 from the repository root. All exercises use the standard library.

```powershell
python -m unittest discover -s patterns/Creational-01-02 -v
python -m unittest discover -s patterns/Structural-03-05 -v
python -m unittest discover -s patterns/Behavioral-06-10 -v
python -m unittest discover -s docs/02-clean-code -v
```

Each command should end with `OK`. All 50 tests passed locally on Windows with Python 3.12.10.

## References

- [Design pattern catalog](https://refactoring.guru/design-patterns/catalog)
- [Python unittest documentation](https://docs.python.org/3.12/library/unittest.html)

AI tools assisted with drafting the notes and examples.
All 57 tests passed locally on Windows with Python 3.12.10.
