# Mutation Testing

[Unit Testing](../README.md) · [TDD Exercise](../tdd/README.md)

## Objective

Evaluate the effectiveness of an existing unit test suite
that already achieves 100% statement and branch coverage.

The experiment introduces controlled changes to a password
validator and measures whether the existing tests detect them.

## Experimental Setup

- Python 3.12
- unittest
- Five manually designed mutants
- Isolated execution using temporary directories
- Independent Python subprocesses
- Original implementation preserved

## Mutation Operators

| ID | Mutation | Simulated defect |
| --- | --- | --- |
| M1 | Replace `<` with `<=` | Incorrect minimum length |
| M2 | Check only the first character for uppercase | Incorrect uppercase position |
| M3 | Disable lowercase validation | Missing validation rule |
| M4 | Check only the last character for digits | Incorrect digit position |
| M5 | Replace whitespace detection with a space check | Incomplete whitespace validation |

## Initial Results

The original suite contained ten unit tests.

| Mutant | Result |
| --- | --- |
| M1 | Killed |
| M2 | Survived |
| M3 | Killed |
| M4 | Survived |
| M5 | Killed |

Initial Mutation Score = 3 / 5 = 60%.

[View baseline results](before.txt)

## Root Cause Analysis

All valid passwords in the original test suite started
with an uppercase letter and ended with a digit.

These assumptions were not part of the functional
requirements.

Consequently, two incorrect implementations could
pass the entire test suite.

## Improvements

Two regression tests were introduced.

| Test | Purpose |
| --- | --- |
| test_accepts_uppercase_in_middle | Verify that uppercase letters can appear within a password |
| test_accepts_digit_in_middle | Verify that digits can appear within a password |

The original password validator remained unchanged.

## Results

| Metric | Before | After |
| --- | ---: | ---: |
| Unit tests | 10 | 12 |
| Statement coverage | 100% | 100% |
| Branch coverage | 100% | 100% |
| Total mutants | 5 | 5 |
| Killed mutants | 3 | 5 |
| Survived mutants | 2 | 0 |
| Mutation score | 60% | 100% |

[View final results](after.txt)

## Run the Experiment

From the repository root, run

```powershell
python docs/05-unit-testing/mutation-testing/run_mutations.py
```

The script generates temporary copies of the implementation
and executes the tests against each mutant independently.

## Limitations

- The experiment uses five manually selected mutants.
- The runner depends on specific source code expressions.
- Equivalent mutants are not detected automatically.
- The measured score applies only to the selected mutants.
- Extended testing would require additional mutation operators.

## Key Findings

- Full code coverage can coexist with weak test data.
- Mutation testing can reveal untested assumptions.
- Better test cases can improve fault detection without
  increasing code coverage.
- Test data should represent different valid input arrangements.

## References

- [PIT — Mutation Testing Concepts](https://pitest.org/quickstart/basic_concepts/)
- [Python unittest](https://docs.python.org/3.12/library/unittest.html)
