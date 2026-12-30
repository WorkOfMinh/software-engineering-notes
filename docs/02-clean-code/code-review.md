# Code Review — CI and Code Quality

[Clean Code](README.md) · [Static Analysis](static-analysis/README.md) · [Workflow](../../.github/workflows/tests.yml)

## 1. Objective

Practice reviewing an existing CI workflow and identifying
issues related to correctness, maintainability, consistency
and automated verification.

## 2. Review Scope

- GitHub Actions workflow
- Unit test discovery
- Static analysis configuration
- Formatter consistency
- Mutation testing quality gates
- Dependency management

## 3. Review Method

The exercise combines manual self-review, automated
analysis and AI-assisted review.

Findings are classified by severity and include
a recommended action and a resolution status.

## 4. Severity Classification

| Severity | Description |
|---|---|
| Blocker | Prevents safe integration |
| Major | Significant correctness or reliability concern |
| Minor | Maintainability or consistency issue |
| Suggestion | Optional improvement |
| Nitpick | Small stylistic preference |

## 5. Review Checklist

- [x] Review workflow triggers
- [x] Review repository permissions
- [x] Review dependency versions
- [x] Review timeout settings
- [x] Review matrix execution
- [x] Review failure handling
- [x] Review formatting scope
- [x] Review coverage configuration
- [x] Review mutation testing conditions
- [x] Verify the updated workflow on GitHub Actions

## 6. Findings

| ID | Finding | Severity | Status |
|---|---|---|---|
| F01 | Inconsistent formatting scope | Minor | Resolved locally |
| F02 | Duplicated test directory definitions | Minor | Deferred |
| F03 | Text-dependent mutation validation | Minor | Deferred |
| F04 | Explicit test discovery validation | Suggestion | Implemented |
| F05 | Workflow naming | Suggestion | Implemented |

### F01 — Inconsistent Formatting Scope

**Observation**

One local formatting check included Markdown files,
while the CI formatter targets tracked Python files.

The local execution examined 47 files instead of
the intended 29 Python files.

**Impact**

Local and CI formatting results could differ.

**Resolution**

Rebuild the tracked Python file list before running
the formatter.

```powershell
$pyFiles = @(git ls-files -- 'patterns/*.py' 'docs/*.py')

if ($pyFiles.Count -eq 0) {
    throw "No tracked Python files found"
}

python -m ruff format --check @pyFiles
```

**Verification**

All 29 tracked Python files passed the formatting check.

### F02 — Duplicated Test Directory Definitions

**Observation**

The unit test matrix and coverage job maintain
separate lists of test directories.

**Impact**

A newly added test suite could be included in one
job and accidentally omitted from the other.

**Recommendation**

Consider maintaining a shared test suite definition
or reusable test execution script.

**Decision**

Deferred to preserve the readability of the current
educational workflow.

### F03 — Text-Dependent Mutation Validation

**Observation**

The mutation testing job checks the text output
of a custom Python script.

**Impact**

Changes to output formatting could cause a CI failure
even if the mutation results remain unchanged.

**Recommendation**

Return an explicit non-zero exit status when
the mutation threshold is not satisfied.

Consider structured output for future reporting.

**Decision**

Retain the current validation for the initial integration.
Revisit the script when additional mutants are introduced.

### F04 — Explicit Test Discovery Validation

**Observation**

The workflow originally relied on unittest exit codes.

Python 3.12 already provides an exit status for
test runs where no tests ran or were skipped.

**Resolution**

Additional validation checks that each suite reports
a positive number of executed tests.

**Trade-off**

This introduces a dependency on the unittest summary
format and should be reviewed when upgrading Python.

### F05 — Workflow Naming

**Observation**

The workflow name was "Python Unit Tests", although
its responsibilities had expanded.

**Resolution**

Renamed the workflow to "Python Code Quality".

The existing workflow filename was preserved.

## 7. Positive Findings

- Repository permissions are limited to read access.
- Matrix jobs use independent failure reporting.
- Jobs have explicit execution timeouts.
- Analysis tools use pinned package versions.
- Shared configuration is maintained in pyproject.toml.
- Coverage and mutation testing have explicit thresholds.

## 8. Quality Gates

| Check | Acceptance condition |
|---|---|
| Unit tests | All six suites pass |
| Ruff lint | No unapproved violations |
| Ruff format | All tracked Python files pass |
| Mypy | No errors under the configured rules |
| Coverage | At least 95% combined coverage |
| Mutation testing | All five selected mutants detected |

## 9. Lessons Learned

- Review both successful and unsuccessful execution paths.
- Keep local and CI checks consistent.
- Avoid unnecessary duplication of configuration.
- Distinguish required fixes from optional improvements.
- Verify review assumptions against official documentation.
- Document deferred improvements and their trade-offs.

### CI Verification Result

Workflow run #11 completed successfully on commit `c40c735`.

All 11 configured jobs passed in 32 seconds, including
the newly introduced static analysis and mutation testing jobs.

## 10. References

- [GitHub Actions](https://docs.github.com/en/actions)
- [Python unittest](https://docs.python.org/3.12/library/unittest.html)
- [Ruff Documentation](https://docs.astral.sh/ruff/)
- [Coverage.py](https://coverage.readthedocs.io/en/latest/)
