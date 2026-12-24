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
        # raise NotImplementedError
        self.expenses = {}
        self.next_id = 1

    def add(self, expense):
        """Store the expense and return its id. An id is never used twice,
        even after a delete."""
        # raise NotImplementedError
        expenseid = self.next_id
        self.expenses[expenseid] = expense
        self.next_id += 1
        return expenseid

    def delete(self, expense_id):
        """Remove the expense and return it.
        Raise InvalidExpense if there is no such id."""
        # raise NotImplementedError
        try:
            return self.expenses.pop(expense_id)
        except KeyError:
            raise InvalidExpense(f"expense ID {expense_id} not found ")


    def find(self, category=None, month=None):
        """Return a list of (id, expense) pairs, oldest day first, then lowest id.

        category: keep only this category (ignore case and outer spaces)
        month:    keep only this month, written "2026-12"
        None means "do not filter by this".
        """
        # raise NotImplementedError
        
        results = []
        if category is not None:
            category = category.strip().lower()

        for expenseid, expense in self.expenses.items():
            if category is not None and expense.category != category:
                continue
            if month is not None and expense.day.isoformat()[:7] != month:
                continue
            results.append((expenseid, expense))

        def sort_rule(pair):
            expenseid, expense = pair
            return (expense.day, expenseid)

        return sorted(results, key=sort_rule)

            



    def total(self, category=None, month=None):
        """Return the total paise of the expenses that find(...) gives."""
        # raise NotImplementedError
        foundlist = self.find(category, month)
        totalpaise = 0
        for xpense in foundlist:
            expense = xpense[1]
            totalpaise = totalpaise + expense.paise

        return totalpaise

    def by_category(self, month=None):
        """Return (category, paise) pairs, biggest first, ties A to Z."""
        # raise NotImplementedError
        foundlist = self.find(month=month)

        categorydict = {}
        for expenseid, expense in foundlist:
            categorydict[expense.category] = categorydict.get(expense.category, 0) + int(expense.paise)

        def sort_rule(pair):
            category, paise = pair
            return(-paise, category)

        return sorted(categorydict.items(), key=sort_rule)
        

    def save(self, path):
        """Save everything, including next_id, with save_json."""
        # raise NotImplementedError 

        outlist = []
        for key, value in self.expenses.items():
            data = value.to_dict()
            data["id"] = key
            outlist.append(data)
        

        save_json(path, {"next_id": self.next_id, "expenses": outlist})

    @classmethod
    def load(cls, path):
        """Return a Tracker from a saved file, or an empty one if no file exists."""
        # raise NotImplementedError
        
        data = load_json(path, None)
        tracker = cls()

        if data is None:
            return tracker

        tracker.next_id = data["next_id"]

        for item in data["expenses"]:
            expense = Expense.from_dict(item)
            tracker.expenses[item["id"]] = expense
        return tracker