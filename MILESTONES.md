# Learning milestones

[Roadmap](ROADMAP.md) · [Foundation notes](notes.md) · [CI runs](https://github.com/WorkOfMinh/software-engineering-notes/actions)

These checkpoints group work by topic. They describe the available evidence, not a claim of mastery. AI assisted with the study materials, examples and tests.

| ID | Topic | Evidence for review | Scope |
| --- | --- | --- | --- |
| M01 | Top-down Approach & XMind | [Theory, functional decomposition and mind map](docs/01-top-down-approach/README.md) | Documented with a library management example and practice exercise. |
| M02 | Requirements engineering | [User story, INVEST and acceptance criteria](notes.md#requirement-engineering) | Introductory notes. The persistence requirement is still open. |
| M03 | SOLID Principles | [Theory, before-and-after examples and unit tests](docs/03-solid-principles/README.md) | All five principles covered with 10 Python unit tests. |
| M04 | Design patterns | [Creational](patterns/Creational-01-02/README.md) · [Structural](patterns/Structural-03-05/README.md) · [Behavioral](patterns/Behavioral-06-10/README.md) | 10 patterns with diagrams, framework references, basic and advanced exercises. Framework snippets are illustrative. |
| M05 | Unit testing & CI | [Python test commands](README.md) · [Workflow](.github/workflows/tests.yml) | 50 pattern tests passed locally. All three CI jobs passed on the observed run. |
| M06 | Clean Code & Code Quality | [Refactoring walkthrough and tests](docs/02-clean-code/README.md) | Independent Python example. Run its tests separately from the three pattern suites. |

## Review questions

- M01–M02 · Which acceptance criterion would change if history had to survive a restart?
- M03–M04 · Where does a new export format fit without changing the export procedure?
- M05–M06 · Which behavior is preserved by the tests, and which rule still needs clarification?
