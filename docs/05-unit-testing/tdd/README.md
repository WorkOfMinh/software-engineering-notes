# Test-Driven Development — Password Validator

[Learning Milestones](../../../MILESTONES.md)

## Objective

Practice Test-Driven Development through incremental
implementation of a password validator.

The exercise uses an illustrative set of validation rules
for learning purposes.

## Functional Requirements

| ID | Requirement |
| --- | --- |
| FR01 | Minimum length of eight characters |
| FR02 | At least one uppercase letter |
| FR03 | At least one lowercase letter |
| FR04 | At least one digit |
| FR05 | No whitespace characters |
| FR06 | Return a Boolean result |

## Development Approach

Each development cycle follows Red, Green and Refactor.

- Red — Write a test describing the expected behavior.
- Green — Implement the required behavior.
- Refactor — Improve readability while preserving behavior.

Additional regression tests cover existing behavior
and boundary cases.

## Development History

| Cycle | Focus | Implementation |
| --- | --- | --- |
| 01 | Valid input | Initial implementation |
| 02 | Minimum length | Length validation |
| 03 | Boundary cases | Empty input and nine-character tests |
| 04 | Uppercase | isupper() |
| 05 | Lowercase | islower() |
| 06 | Digit | isdigit() |
| 07 | Whitespace | isspace() |
| 08 | Final validation | Additional valid input and test refactoring |

## Test Cases

| ID | Input | Expected |
| --- | --- | --- |
| TC01 | `Abcdef12` | True |
| TC02 | `Abcde12` | False |
| TC03 | `Abcdefg12` | True |
| TC04 | Empty string | False |
| TC05 | `abcdefg1` | False |
| TC06 | `ABCDEFG1` | False |
| TC07 | `Abcdefgh` | False |
| TC08 | `Abcd 123` | False |
| TC09 | `HelloWorld123` | True |
| TC10 | `Abcd\t123` | False |
| TC11 | `abcDefg12` | True |
| TC12 | `A1bcdefgh` | True |

## Design Decisions

- Use guard clauses to reject invalid inputs early.
- Replace the minimum length magic number with a constant.
- Use descriptive test names.
- Keep individual tests for each validation rule.
- Use Python's Unicode-aware character classification.
- Avoid unnecessary abstractions.

## Testing Techniques

- Test-Driven Development
- Boundary Value Analysis
- Equivalence Partitioning
- Negative Testing
- Regression Testing
- Branch Coverage

## Run Tests

From the repository root, run

    python -m unittest discover -s docs/05-unit-testing/tdd -v

## Source Code

- [Implementation](password_validator.py)
- [Unit Tests](test_password_validator.py)

## Key Findings

- A failing test can reveal a missing business rule.
- A new test can pass immediately when the existing
  implementation already satisfies its requirement.
- Full code coverage does not imply complete
  requirements coverage.
- Refactoring should preserve observable behavior.

## Limitations

This exercise validates string inputs using a simplified
rule set. Production authentication systems require
additional security considerations.

## Post-TDD Improvements

The initial TDD exercise produced ten unit tests.

A subsequent mutation testing experiment identified
two gaps in the original test data.

Two regression tests were added to verify that
uppercase letters and digits can appear at different
positions within a valid password.

The current suite contains twelve unit tests.

[Mutation Testing Results](../mutation-testing/README.md)
