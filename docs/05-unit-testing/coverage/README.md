# Code Coverage Analysis

[Learning milestones](../../../MILESTONES.md)

## Objective

Identify untested code and improve the existing unit
test suite through coverage analysis.

## Results

| Metric | Before | After |
| --- | ---: | ---: |
| Unit tests | 67 | 78 |
| Passing tests | 67 | 78 |
| Statement coverage | 96% | 100% |
| Branch coverage | 85% | 100% |
| Total coverage | 95% | 100% |
| Missing statements | 15 | 0 |
| Partial branches | 3 | 0 |

## Before

![Initial coverage](before.png)

## Improvements

| Topic | Additional tests |
| --- | ---: |
| SOLID Principles | 6 |
| Command | 1 |
| State | 2 |
| Strategy | 1 |
| Decorator | 1 |
| Total | 11 |

## After

![Final coverage](after.png)

## Techniques Applied

- Boundary Value Analysis
- Negative Testing
- Exception Testing
- State Transition Testing
- Mocking
- Parameterized testing with subTest

## Findings

All 363 measured statements and 48 branch destinations
were executed during the final local test run.

The original implementation remained unchanged.

Full statement and branch coverage does not guarantee
correctness for every possible input or execution path.

## Environment

- Python 3.12.10
- unittest
- coverage.py 7.18.1
- Windows 11

## Continuous Integration

The GitHub Actions workflow is configured to enforce
a minimum combined coverage threshold of 95%.

[View workflow](../../../.github/workflows/tests.yml)
