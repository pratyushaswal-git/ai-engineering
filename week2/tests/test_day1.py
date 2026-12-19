from datetime import date
import pytest
from day1 import InvalidExpense, parse_amount, parse_day, total_of


@pytest.mark.parametrize("text, want", [
    ("125.50", 12550), ("1,250", 125000), (" 10 ", 1000), ("0.01", 1), ("19.99", 1999), ("1.15", 115),
])
def test_parse_amount(text, want):
    result = parse_amount(text)
    assert result == want
    assert isinstance(result, int), "paise must be a whole number"


@pytest.mark.parametrize("text", ["abc", "", "0", "-5", "10 rupees"])
def test_parse_amount_rejects(text):
    with pytest.raises(InvalidExpense):
        parse_amount(text)


def test_parse_day():
    assert parse_day(" 2026-12-18 ") == date(2026, 12, 18)


@pytest.mark.parametrize("text", ["2026-02-30", "18/12/2026", ""])
def test_parse_day_rejects(text):
    with pytest.raises(InvalidExpense):
        parse_day(text)


def test_total_of():
    assert total_of(["10", "abc", "5.50", "-1"]) == (1550, ["abc", "-1"])
    assert total_of([]) == (0, [])
