from day3 import cost_per_lead, count_by_source, names_by_source, top_sources, unique_emails

LEADS = [
    {"name": "Asha", "email": "Asha@example.com", "source": "google"},
    {"name": "Meera", "email": "meera@example.com", "source": "instagram"},
    {"name": "Ravi", "email": "asha@example.com", "source": "google"},
]


def test_count_by_source():
    assert count_by_source(LEADS) == {"google": 2, "instagram": 1}
    assert count_by_source([]) == {}


def test_names_by_source():
    assert names_by_source(LEADS) == {"google": ["Asha", "Ravi"], "instagram": ["Meera"]}


def test_unique_emails():
    assert unique_emails(LEADS) == ["asha@example.com", "meera@example.com"]


def test_top_sources():
    counts = {"referral": 2, "google": 2, "instagram": 5}
    assert top_sources(counts, 2) == [("instagram", 5), ("google", 2)]
    assert top_sources(counts, 10) == [("instagram", 5), ("google", 2), ("referral", 2)]


def test_cost_per_lead():
    assert cost_per_lead({"google": 900, "print": 500}, {"google": 2}) == {"google": 450.0, "print": None}
    assert cost_per_lead({"google": 100}, {"google": 3}) == {"google": 33.33}
    assert cost_per_lead({"google": 100}, {"google": 0}) == {"google": None}
