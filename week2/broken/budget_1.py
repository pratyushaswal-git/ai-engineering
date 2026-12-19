"""A broken version, used by check_my_tests.py. No peeking before Day 5 is done."""


def budget_status(spent, limit):
    """Compare spending with a limit.

    "ok"      : less than 80% of the limit
    "warning" : from 80% up to and including 100%
    "over"    : more than 100%
    Raise ValueError if limit is not above 0, or spent is negative.
    """
    if limit <= 0 or spent < 0:
        raise ValueError("limit must be above 0 and spent cannot be negative")
    if spent >= limit:
        return "over"
    if spent * 100 >= limit * 80:
        return "warning"
    return "ok"


def remaining(spent, limit):
    """Return how much is left to spend. Never below 0."""
    return max(limit - spent, 0)
