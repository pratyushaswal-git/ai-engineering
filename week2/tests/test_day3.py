from datetime import date
import json
import pytest
from day1 import InvalidExpense
from expense import Expense

DAY = date(2026, 12, 18)


def test_stores_clean_values():
    e = Expense(12550, " Food ", DAY, " lunch ")
    assert (e.paise, e.category, e.day, e.note) == (12550, "food", DAY, "lunch")
    assert Expense(1, "food", DAY).note == ""


@pytest.mark.parametrize("paise, category", [(0, "food"), (-1, "food"), (100, "  ")])
def test_rejects_bad_values(paise, category):
    with pytest.raises(InvalidExpense):
        Expense(paise, category, DAY)


def test_str():
    assert str(Expense(12550, "food", DAY, "lunch")) == "2026-12-18 | food | Rs 125.50 | lunch"
    assert str(Expense(5, "food", DAY)) == "2026-12-18 | food | Rs 0.05"


def test_to_dict_can_be_saved():
    data = Expense(12550, "food", DAY, "lunch").to_dict()
    assert data == {"paise": 12550, "category": "food", "day": "2026-12-18", "note": "lunch"}
    json.dumps(data)


def test_from_dict():
    e = Expense.from_dict({"paise": 12550, "category": "food", "day": "2026-12-18", "note": "lunch"})
    assert isinstance(e, Expense)
    assert (e.paise, e.category, e.day, e.note) == (12550, "food", DAY, "lunch")
