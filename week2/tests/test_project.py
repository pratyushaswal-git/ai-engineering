"""Your wording is free. These tests only look for the important parts."""
import pytest
from expenses import main


@pytest.fixture
def run(tmp_path, capsys):
    """Run one command on a temporary file. Gives (exit code, printed text)."""
    path = str(tmp_path / "expenses.json")

    def command(*words):
        code = main(["--file", path, *words])
        return code, capsys.readouterr().out
    return command


def test_add_then_list(run):
    code, out = run("add", "125.50", "Food", "--date", "2026-12-18", "--note", "lunch")
    assert code == 0 and "1" in out
    run("add", "1,000", "travel", "--date", "2026-11-02")
    code, out = run("list")
    assert code == 0
    assert "lunch" in out and "Rs 125.50" in out and "Rs 1125.50" in out
    assert out.index("travel") < out.index("food"), "oldest first"


def test_list_filters(run):
    run("add", "10", "food", "--date", "2026-12-01")
    run("add", "20", "travel", "--date", "2026-11-01")
    assert "travel" not in run("list", "--category", "food")[1]
    assert "food" not in run("list", "--month", "2026-11")[1]
    assert "No expenses found." in run("list", "--category", "rent")[1]


def test_delete(run):
    run("add", "10", "food")
    assert run("delete", "1")[0] == 0
    assert "No expenses found." in run("list")[1]


def test_summary(run):
    run("add", "10", "food", "--date", "2026-12-01")
    run("add", "20", "travel", "--date", "2026-12-01")
    code, out = run("summary", "--month", "2026-12")
    assert code == 0
    assert out.index("travel") < out.index("food") and "Rs 30.00" in out


@pytest.mark.parametrize("words", [("add", "abc", "food"), ("add", "10", "food", "--date", "soon"), ("delete", "99")])
def test_mistakes_give_a_clear_error(run, words):
    code, out = run(*words)
    assert code == 1 and "Error:" in out


def test_broken_file(tmp_path, capsys):
    path = tmp_path / "expenses.json"
    path.write_text("{oops")
    assert main(["--file", str(path), "list"]) == 1
    assert "Error:" in capsys.readouterr().out
    assert path.read_text() == "{oops", "never overwrite a file you could not read"
