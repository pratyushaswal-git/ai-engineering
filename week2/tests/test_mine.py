"""Day 5: at least 3 tests of your own for Tracker or Expense.

Pick things the given tests do not check.
"""
from datetime import date
from expense import Expense
from tracker import Tracker


def test_tracker_add():
    e = Expense(12550, " Food ", date(2026, 12, 18), " lunch ") 
    tracker = Tracker()

    assert tracker.add(e) == 1


def test_tracker_delete():
    e = Expense(10000, "books", date(2026, 12, 1))
    e2 = Expense(9000, "food", date(2026, 9, 21))
    tracker = Tracker()
    tracker.add(e)
    tracker.add(e2)

    assert tracker.delete(1).category == "books"


def test_tracker_find():
    t = Tracker()
    t.add(Expense(30000, "travel", date(2026, 12, 20)))   # id 1
    t.add(Expense(10000, "food", date(2026, 12, 1)))      # id 2
    t.add(Expense(5000, "food", date(2026, 11, 30)))      # id 3
    t.add(Expense(10000, "books", date(2026, 12, 1)))     # id 4

    listex = []
    for pair in t.find(category="food"):
        listex.append(pair[0])

    assert listex == [3, 2]


