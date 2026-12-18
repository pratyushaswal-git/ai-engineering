import pytest
from day2 import batch_for_hour, is_valid_email, lead_temperature, normalize_phone


@pytest.mark.parametrize("raw, want", [
    ("+91 90000-00001", "9000000001"), ("09000000003", "9000000003"), ("9000000002", "9000000002"),
    ("9190000001", "9190000001"),  # 10 digits already: the 91 is part of the number
    ("12345", None), ("1000000011", None), ("", None), ("+91 1000000011", None), ("900000000123", None),
])
def test_normalize_phone(raw, want):
    assert normalize_phone(raw) == want


@pytest.mark.parametrize("text, want", [
    ("asha@example.com", True), (" asha@example.com ", True), ("a@b@c.com", False), ("@example.com", False),
    ("asha@example", False), ("asha@.com", False), ("asha@example.", False), ("as ha@example.com", False), ("", False),
])
def test_is_valid_email(text, want):
    assert is_valid_email(text) is want


@pytest.mark.parametrize("budget, days, want", [
    (5000, 3, "hot"), (4999, 3, "warm"), (5000, 4, "warm"), (9000, 14, "warm"), (9000, 15, "cold"), (0, 0, "warm"),
])
def test_lead_temperature(budget, days, want):
    assert lead_temperature(budget, days) == want


@pytest.mark.parametrize("budget, days", [(-1, 2), (100, -1)])
def test_lead_temperature_rejects_negative(budget, days):
    with pytest.raises(ValueError):
        lead_temperature(budget, days)


@pytest.mark.parametrize("hour, want", [
    (4, "closed"), (5, "morning"), (10, "morning"), (11, "closed"), (16, "evening"), (20, "evening"), (21, "closed"), (0, "closed"),
])
def test_batch_for_hour(hour, want):
    assert batch_for_hour(hour) == want


@pytest.mark.parametrize("hour", [-1, 24])
def test_batch_rejects_bad_hour(hour):
    with pytest.raises(ValueError):
        batch_for_hour(hour)
