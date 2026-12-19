"""Day 4: a class that looks after many expenses. Read Day 4 in GUIDE.md first.

Check yourself with:  python -m pytest tests/test_day4.py
"""
from day1 import InvalidExpense
from day2 import load_json, save_json
from expense import Expense


class Tracker:
    """Keeps expenses in a dictionary: {id: Expense}. The first id is 1."""

    def __init__(self):
        """Start with no expenses. Create self.expenses and self.next_id."""
        raise NotImplementedError

    def add(self, expense):
        """Store the expense and return its id. An id is never used twice,
        even after a delete."""
        raise NotImplementedError

    def delete(self, expense_id):
        """Remove the expense and return it.
        Raise InvalidExpense if there is no such id."""
        raise NotImplementedError

    def find(self, category=None, month=None):
        """Return a list of (id, expense) pairs, oldest day first, then lowest id.

        category: keep only this category (ignore case and outer spaces)
        month:    keep only this month, written "2026-12"
        None means "do not filter by this".
        """
        raise NotImplementedError

    def total(self, category=None, month=None):
        """Return the total paise of the expenses that find(...) gives."""
        raise NotImplementedError

    def by_category(self, month=None):
        """Return (category, paise) pairs, biggest first, ties A to Z."""
        raise NotImplementedError

    def save(self, path):
        """Save everything, including next_id, with save_json."""
        raise NotImplementedError

    @classmethod
    def load(cls, path):
        """Return a Tracker from a saved file, or an empty one if no file exists."""
        raise NotImplementedError
