from datetime import date
import pytest
from day1 import InvalidExpense
from expense import Expense
from tracker import Tracker


@pytest.fixture
def tracker():
    """A tracker with four expenses. pytest gives each test a new one."""
    t = Tracker()
    t.add(Expense(30000, "travel", date(2026, 12, 20)))   # id 1
    t.add(Expense(10000, "food", date(2026, 12, 1)))      # id 2
    t.add(Expense(5000, "food", date(2026, 11, 30)))      # id 3
    t.add(Expense(10000, "books", date(2026, 12, 1)))     # id 4
    return t


def ids(pairs):
    return [pair[0] for pair in pairs]


def test_trackers_do_not_share():
    one, two = Tracker(), Tracker()
    assert one.add(Expense(100, "food", date(2026, 12, 1))) == 1
    assert two.find() == []


def test_delete(tracker):
    assert tracker.delete(4).category == "books"
    assert ids(tracker.find()) == [3, 2, 1]
    with pytest.raises(InvalidExpense):
        tracker.delete(4)
    assert tracker.add(Expense(100, "food", date(2026, 12, 1))) == 5, "never reuse an id"


def test_find(tracker):
    assert ids(tracker.find()) == [3, 2, 4, 1]
    assert ids(tracker.find(category=" FOOD ")) == [3, 2]
    assert ids(tracker.find(month="2026-12")) == [2, 4, 1]
    assert ids(tracker.find(category="food", month="2026-12")) == [2]
    assert tracker.find(category="rent") == []


def test_total(tracker):
    assert tracker.total() == 55000
    assert tracker.total(category="food") == 15000
    assert tracker.total(month="2025-01") == 0


def test_by_category(tracker):
    assert tracker.by_category() == [("travel", 30000), ("food", 15000), ("books", 10000)]
    assert tracker.by_category(month="2026-12") == [("travel", 30000), ("books", 10000), ("food", 10000)]


def test_save_and_load(tracker, tmp_path):
    path = tmp_path / "expenses.json"
    tracker.delete(4)
    tracker.save(path)
    loaded = Tracker.load(path)
    assert ids(loaded.find()) == [3, 2, 1]
    assert loaded.total() == 45000
    loaded.delete(1)
    assert loaded.add(Expense(100, "food", date(2026, 12, 1))) == 5
    assert Tracker.load(tmp_path / "missing.json").find() == []
