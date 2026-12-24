"""Day 5: write YOUR tests here. Read Day 5 in GUIDE.md first."""
import pytest
from budget import budget_status, remaining


def test_ok():
    assert budget_status(50, 100) == "ok"

def test_100():
    assert budget_status(100, 100) == "warning"

def test_warning_80():
    assert budget_status(80, 100) == "warning"


def test_negative_spent():
    with pytest.raises(ValueError):
        budget_status(-20, 100)

def test_zero_limit():
    with pytest.raises(ValueError):
        budget_status(20, 0)


def test_remaining_negative():
    assert remaining(100, 80) == 0