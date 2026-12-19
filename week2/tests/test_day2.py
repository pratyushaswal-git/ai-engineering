import pytest
from day2 import BrokenFile, add_line, export_csv, load_json, save_json

# tmp_path is a fresh, empty folder that pytest makes for each test.


def test_save_then_load(tmp_path):
    path = tmp_path / "data.json"
    save_json(path, {"name": "Asha", "marks": [1, 2]})
    assert load_json(path, {}) == {"name": "Asha", "marks": [1, 2]}
    save_json(path, [])
    assert load_json(path, {}) == []


def test_missing_file_gives_default(tmp_path):
    assert load_json(tmp_path / "nothing.json", {"a": 1}) == {"a": 1}


def test_broken_file(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{oops")
    with pytest.raises(BrokenFile) as error:
        load_json(path, {})
    assert "bad.json" in str(error.value)


def test_add_line(tmp_path):
    path = tmp_path / "log.txt"
    add_line(path, "first")
    add_line(path, "second")
    assert path.read_text(encoding="utf-8").splitlines() == ["first", "second"]


def test_export_csv(tmp_path):
    path = tmp_path / "out.csv"
    export_csv(path, [{"a": 1, "b": "x, y", "c": 9}, {"a": 2, "b": "z", "c": 8}], ["b", "a"])
    assert path.read_text(encoding="utf-8").splitlines() == ["b,a", '"x, y",1', "z,2"]
