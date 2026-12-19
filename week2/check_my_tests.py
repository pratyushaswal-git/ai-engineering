"""Day 5: checks how good YOUR tests are.

It runs tests/test_budget.py on the correct budget.py, then on 5 broken copies.
Good tests pass on the correct code and fail on every broken copy.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent


def run_tests_on(code_file):
    """Return pytest's exit code: 0 = all passed, 1 = something failed."""
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        shutil.copy(code_file, folder / "budget.py")
        shutil.copy(HERE / "tests" / "test_budget.py", folder / "test_budget.py")
        (folder / "pytest.ini").write_text("[pytest]\npythonpath = .\n")
        result = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
            cwd=folder, capture_output=True, text=True,
        )
        return result.returncode


def main():
    code = run_tests_on(HERE / "budget.py")
    if code == 5:
        print("No tests found. Write some in tests/test_budget.py first.")
        return 1
    if code != 0:
        print("Your tests fail on the CORRECT code. Fix them first:")
        print("  python -m pytest tests/test_budget.py")
        return 1

    copies = sorted((HERE / "broken").glob("budget_*.py"))
    caught = 0
    for copy in copies:
        found = run_tests_on(copy) == 1
        caught += found
        print(f"{copy.stem}: {'caught' if found else 'MISSED'}")
    print(f"\nYour tests caught {caught} of {len(copies)} bugs.")
    return 0 if caught == len(copies) else 1


if __name__ == "__main__":
    sys.exit(main())
