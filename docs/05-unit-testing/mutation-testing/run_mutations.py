"""Educational mutation testing for the password validator."""

import subprocess
import sys
import tempfile
from pathlib import Path


TDD_DIR = Path(__file__).resolve().parent.parent / "tdd"

SOURCE_FILE = TDD_DIR / "password_validator.py"
TEST_FILE = TDD_DIR / "test_password_validator.py"


MUTATIONS = {
    "M1 - Length boundary": (
        "len(password) < MIN_PASSWORD_LENGTH",
        "len(password) <= MIN_PASSWORD_LENGTH",
    ),

    "M2 - Uppercase position": (
        "any(char.isupper() for char in password)",
        "password[0].isupper()",
    ),

    "M3 - Remove lowercase validation": (
        "not any(char.islower() for char in password)",
        "False",
    ),

    "M4 - Digit position": (
        "any(char.isdigit() for char in password)",
        "password[-1].isdigit()",
    ),

    "M5 - Whitespace validation": (
        "any(char.isspace() for char in password)",
        '" " in password',
    ),
}


def run_tests(source: str, tests: str):
    """Run tests against an isolated implementation."""

    with tempfile.TemporaryDirectory() as directory:
        workspace = Path(directory)

        (workspace / SOURCE_FILE.name).write_text(
            source,
            encoding="utf-8",
        )

        (workspace / TEST_FILE.name).write_text(
            tests,
            encoding="utf-8",
        )

        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "unittest",
                "-v",
                TEST_FILE.name,
            ],
            cwd=workspace,
            capture_output=True,
            text=True,
            timeout=15,
        )

        return result


def create_mutant(source: str, old: str, new: str):
    """Apply exactly one mutation."""

    if source.count(old) != 1:
        raise ValueError(
            f"Expected exactly one matching expression: {old}"
        )

    return source.replace(old, new, 1)


def main():
    source = SOURCE_FILE.read_text(encoding="utf-8-sig")
    tests = TEST_FILE.read_text(encoding="utf-8-sig")

    baseline = run_tests(source, tests)

    print("=== BASELINE ===")

    if baseline.returncode != 0 or "Ran 0 tests" in baseline.stderr:
        print(baseline.stderr)
        raise SystemExit("Baseline tests failed or no tests found.")

    print("Original implementation: PASSED")

    killed = 0
    survived = 0

    print("\n=== MUTATION RESULTS ===")

    for name, (old, new) in MUTATIONS.items():
        mutant = create_mutant(source, old, new)

        result = run_tests(mutant, tests)

        output = result.stdout + result.stderr

        if result.returncode == 0:
            status = "SURVIVED"
            survived += 1

        elif "FAIL:" in output and "ERROR:" not in output:
            status = "KILLED"
            killed += 1

        else:
            print(output)
            raise SystemExit(
                f"Unexpected test execution error: {name}"
            )

        print(f"{name:<38} {status}")

        for line in output.splitlines():
            if line.startswith("FAIL:"):
                print(f"  {line}")

    total = killed + survived
    score = killed / total * 100

    print("\n=== SUMMARY ===")
    print(f"Total mutants : {total}")
    print(f"Killed        : {killed}")
    print(f"Survived      : {survived}")
    print(f"Mutation score: {score:.2f}%")


if __name__ == "__main__":
    main()
