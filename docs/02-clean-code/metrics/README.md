# Code Quality Analysis — Before and After Refactoring

[Clean Code Exercise](../README.md) · [Learning Milestones](../../../MILESTONES.md)

## 1. Objective

Evaluate the impact of refactoring on code complexity,
readability and maintainability using measurable software
quality metrics.

The experiment compares two implementations of the same
pricing calculation and verifies their behavior against
an existing regression test suite.

## 2. Experimental Setup

| Component | Version |
| --- | --- |
| Operating system | Windows 11 |
| Python | 3.12.10 |
| Radon | 6.0.1 |
| Testing framework | unittest |
| Regression tests | 7 |

### Source Files

- [Original implementation](../before.py)
- [Refactored implementation](../after.py)
- [Regression tests](../test_refactoring.py)

## 3. Identified Code Smells

The original implementation contains several opportunities
for improvement.

- Unclear function and variable names.
- Nested conditional statements.
- Hardcoded discount rates.
- Repeated discount calculations.
- Business rules embedded in conditional branches.

## 4. Refactoring Techniques

| Technique | Application |
| --- | --- |
| Rename Function | Introduce calculate_total |
| Rename Variable | Replace ambiguous variable names |
| Guard Clauses | Handle invalid inputs early |
| Consolidate Conditional Expression | Combine input validation rules |
| Replace Magic Literal | Extract discount rates |
| Lookup Table | Replace customer-type conditional branches |
| Remove Duplication | Centralize discount calculation |
| Compatibility Wrapper | Preserve the original function entry point |

## 5. Code Size Metrics

| Metric | Before | After | Change |
| --- | ---: | ---: | ---: |
| LOC | 10 | 15 | +50% |
| LLOC | 10 | 11 | +10% |
| SLOC | 10 | 9 | -10% |
| Blank lines | 0 | 5 | +5 |
| Functions | 1 | 2 | +1 |

Physical line count increased due to formatting,
documentation and the compatibility wrapper.

The number of source lines decreased from ten to nine.

This illustrates why physical line count alone is
insufficient for evaluating code quality.

[Raw metrics report](raw-metrics.txt)

## 6. Cyclomatic Complexity

### Before Refactoring

| Function | Complexity | Rank |
| --- | ---: | --- |
| f | 5 | A |

### After Refactoring

| Function | Complexity | Rank |
| --- | ---: | --- |
| calculate_total | 4 | A |
| f | 1 | A |

### Comparison

| Metric | Before | After | Change |
| --- | ---: | ---: | ---: |
| Maximum CC | 5 | 4 | -20% |
| Average CC | 5.00 | 2.50 | -50% |
| Sum of function CC | 5 | 5 | 0% |
| Maximum conditional nesting depth | 3 | 1 | -66.67% |

The maximum function complexity decreased after replacing
customer-type branches with a discount lookup table.

The compatibility wrapper contributes a complexity score
of one, which also lowers the average complexity.

The sum of individual function complexity scores remains
unchanged.

[Complexity report](complexity.txt)

## 7. Cognitive Complexity

Cognitive Complexity was estimated manually using the
SonarSource model.

| Metric | Before | After |
| --- | ---: | ---: |
| Estimated Cognitive Complexity | 7 | 3 |
| Maximum conditional nesting depth | 3 | 1 |

The estimated Cognitive Complexity decreased by 57.14%.

Guard clauses reduced nesting and made the primary
calculation easier to follow.

These values are manual estimates and have not been
verified using a Sonar analyzer.

## 8. Maintainability Index

| Metric | Before | After |
| --- | ---: | ---: |
| Maintainability Index | 63.35 | 64.07 |
| Rank | A | A |

The Maintainability Index increased by 0.72 points.

Both implementations remain within Radon's A rating.

Maintainability Index is interpreted alongside complexity,
source size and qualitative code review.

[Maintainability report](maintainability.txt)

## 9. Halstead Metrics

| Metric | Before | After |
| --- | ---: | ---: |
| Distinct operators | 4 | 4 |
| Distinct operands | 11 | 8 |
| Total operators | 9 | 6 |
| Total operands | 18 | 12 |
| Vocabulary | 15 | 12 |
| Length | 27 | 18 |
| Volume | 105.49 | 64.53 |
| Difficulty | 3.27 | 3.00 |
| Effort | 345.23 | 193.59 |

### Observations

- Vocabulary decreased by 20%.
- Length decreased by 33.33%.
- Volume decreased by approximately 38.83%.
- Difficulty decreased by approximately 8.33%.
- Effort decreased by approximately 43.92%.

Halstead metrics provide mathematical estimates based
on operators and operands.

These results do not directly measure developer
productivity, execution time or actual defect counts.

[Halstead report](halstead.txt)

## 10. Behavioral Verification

Seven regression tests passed successfully.

| Test Case | Result |
| --- | --- |
| Negative price | Passed |
| Negative quantity | Passed |
| Customer type one | Passed |
| Customer type two | Passed |
| Unknown customer type | Passed |
| Zero price | Passed |
| Zero quantity | Passed |

The refactored implementation preserves the behavior
covered by the regression test suite.

### Input Assumptions and Limitations

The comparison assumes numeric prices and quantities
and integer customer-type identifiers.

Dictionary lookup requires hashable keys.

An unhashable customer type, such as a list, may produce
different behavior between the two implementations.

Passing regression tests provides evidence for the
tested scenarios. Other input domains require additional
verification.

## 11. Reproduce the Analysis

Run the following commands from the repository root.

### Install Radon

```powershell
python -m pip install radon==6.0.1
```

### Define source paths

```powershell
$before = "docs/02-clean-code/before.py"
$after = "docs/02-clean-code/after.py"
```

### Cyclomatic Complexity

```powershell
python -m radon cc $before -s -a
python -m radon cc $after -s -a
```

### Maintainability Index

```powershell
python -m radon mi $before $after -s
```

### Raw Metrics

```powershell
python -m radon raw $before $after
```

### Halstead Metrics

```powershell
python -m radon hal $before $after
```

### Regression Testing

```powershell
python -m unittest discover -s docs/02-clean-code -v
```

## 12. Key Findings

1. Physical line count increased while source line
   count decreased.
2. The maximum Cyclomatic Complexity decreased.
3. Guard clauses reduced conditional nesting.
4. Lookup tables simplified discount configuration.
5. Halstead Volume and Effort decreased.
6. The Maintainability Index improved slightly.
7. All seven regression tests passed.
8. Multiple metrics and behavioral tests are necessary
   for a more complete quality assessment.

## 13. References

- [Radon 6.0.1](https://pypi.org/project/radon/6.0.1/)
- [Introduction to Code Metrics](https://radon.readthedocs.io/en/latest/intro.html)
- [Radon Command Line](https://radon.readthedocs.io/en/latest/commandline.html)
- [Cognitive Complexity White Paper](https://www.sonarsource.com/docs/CognitiveComplexity.pdf)
- [Refactoring — Martin Fowler](https://refactoring.com/)
