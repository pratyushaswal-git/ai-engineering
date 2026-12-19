"""Day 3: your first class. Read the Day 3 part of GUIDE.md first.

Check yourself with:  python -m pytest tests/test_day3.py
"""
from day1 import InvalidExpense, parse_day


class Expense:
    """One expense.

    Expense(12550, " Food ", date(2026, 12, 18), "lunch")
    """

    def __init__(self, paise, category, day, note=""):
        """Store paise, category, day and note on self.

        - category is trimmed and lower case
        - note is trimmed
        - Raise InvalidExpense if paise is not above 0, or category is empty
        """
        raise NotImplementedError

    def __str__(self):
        """Return, for example: "2026-12-18 | food | Rs 125.50 | lunch"
        Leave off the last " | " part when there is no note.
        """
        raise NotImplementedError

    def to_dict(self):
        """Return a dictionary that JSON can save. The day becomes text.

        {"paise": 12550, "category": "food", "day": "2026-12-18", "note": "lunch"}
        """
        raise NotImplementedError

    @classmethod
    def from_dict(cls, data):
        """The reverse of to_dict: build an Expense from a dictionary."""
        raise NotImplementedError
