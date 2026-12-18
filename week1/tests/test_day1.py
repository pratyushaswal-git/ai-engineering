import pytest
from day1 import clean_name, discounted_price, greeting, initials


@pytest.mark.parametrize("raw, want", [
    ("  asha   RAWAT ", "Asha Rawat"), ("meera", "Meera"), ("", ""), ("\tom  prakash\n", "Om Prakash"),
])
def test_clean_name(raw, want):
    assert clean_name(raw) == want


@pytest.mark.parametrize("name, want", [("asha rawat", "AR"), ("  om  ", "O"), ("a b c", "ABC"), ("", "")])
def test_initials(name, want):
    assert initials(name) == want


def test_discounted_price():
    assert discounted_price(1999, 10) == 1799.1
    assert discounted_price(500) == 500
    assert discounted_price(100, 33.333) == 66.67
    assert discounted_price(100, 100) == 0


def test_greeting():
    assert greeting(" asha ") == "Good morning, Asha!"
    assert greeting("asha", "evening") == "Good evening, Asha!"
