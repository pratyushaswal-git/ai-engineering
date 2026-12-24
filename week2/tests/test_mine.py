"""Day 5: at least 3 tests of your own for Tracker or Expense.

Pick things the given tests do not check.
"""
from datetime import date
from expense import Expense
from tracker import Tracker


def test_tracker_add():
    e = Expense(12550, " Food ", date(2026, 12, 18), " lunch ") 
    tracker = Tracker()

    assert tracker.add(e) == 12550
