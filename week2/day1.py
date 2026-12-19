"""Day 1: errors. Read the Day 1 part of GUIDE.md first.

Money is stored as whole paise, so 125.50 rupees is 12550. Decimals such as
0.1 + 0.2 are not exact in Python, and whole numbers are.

Check yourself with:  python -m pytest tests/test_day1.py
"""
from datetime import date


class InvalidExpense(ValueError):
    """Raised when someone enters an expense we cannot accept."""


def parse_amount(text):
    """Turn text into whole paise.

    Ignore spaces at the ends and any commas.
    parse_amount("125.50")  -> 12550
    parse_amount("1,250")   -> 125000
    Raise InvalidExpense if it is not a number, or is zero or negative.
    """
    text = text.strip()
    text = text.replace(",", "")

    try:
        expense = float(text)
        expense = round(expense*100)
    except ValueError:
        raise InvalidExpense(f"{text!r} is not a number.")

    if expense <= 0:
        raise InvalidExpense(f"{text!r} cannot be 0 or negative")

    return expense
    # raise NotImplementedError


def parse_day(text):
    """Turn "2026-12-18" into date(2026, 12, 18). Ignore spaces at the ends.
    Raise InvalidExpense if it is not a real date.

    Use date.fromisoformat(...), which raises ValueError for a bad date.
    """
    # raise NotImplementedError
    dt = text.strip()

    try:
        return date.fromisoformat(dt)
    except ValueError:
        raise InvalidExpense(f"{text!r} is not a correct date")


def total_of(texts):
    """Add up the amounts that are valid and collect the ones that are not.
    Return (total in paise, list of bad texts). Use parse_amount.

    total_of(["10", "abc", "5.50"]) -> (1550, ["abc"])
    """
    # raise NotImplementedError
    
    total = 0
    bad = []
    for t in texts:
        try:
            total = total + parse_amount(t)
        except ValueError:
            bad.append(t)

    return (total, bad)
