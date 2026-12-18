from day4_buggy import add_lead, best_day, conversion_rate, last_n_days, remove_test_leads


def test_add_lead():
    add_lead("Asha")
    assert add_lead("Ravi") == ["Ravi"]
    assert add_lead("Ravi", ["Asha"]) == ["Asha", "Ravi"]


def test_last_n_days():
    assert last_n_days([10, 20, 30], 2) == [20, 30]
    assert last_n_days([10, 20, 30], 0) == []


def test_conversion_rate():
    assert conversion_rate(3, 40) == 7.5
    assert conversion_rate(3, 0) == 0.0


def test_remove_test_leads():
    assert remove_test_leads(["test", "test", "Asha", "test"]) == ["Asha"]


def test_best_day():
    assert best_day({"mon": 300, "tue": 120, "wed": 450}) == "tue"
    assert best_day({}) is None
