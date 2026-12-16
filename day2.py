"""Day 2: conditionals.

Check yourself with:  python -m pytest tests/test_day2.py
"""


def normalize_phone(raw):
    """Return a 10-digit Indian mobile number as a string, or None if invalid.

    - Ignore every character that is not a digit.
    - Drop a leading "91" if that leaves 10 digits, or a leading "0" likewise.
    - A valid number has exactly 10 digits and starts with 6, 7, 8 or 9.

    normalize_phone("+91 90000-00001") -> "9000000001"
    normalize_phone("12345")           -> None
    """
    raise NotImplementedError


def is_valid_email(text):
    """Simple check, not a full one. Ignore spaces at the ends. Valid means:
    exactly one "@", something before it, a "." somewhere after it,
    the part after "@" does not start or end with ".", and no spaces inside.
    """
    raise NotImplementedError


def lead_temperature(budget, days_since_contact):
    """Classify a lead.

    "hot"  : budget is 5000 or more AND contacted within the last 3 days
    "cold" : contacted more than 14 days ago, whatever the budget
    "warm" : everything else
    Raise ValueError if either number is negative.
    """
    raise NotImplementedError


def batch_for_hour(hour):
    """Return the class batch for a 24-hour clock hour.

    5 to 10 -> "morning", 16 to 20 -> "evening" (both ends included)
    any other hour from 0 to 23 -> "closed"
    outside 0 to 23 -> raise ValueError
    """
    raise NotImplementedError
