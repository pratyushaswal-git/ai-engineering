from gate import longest_run, merge_totals, safe_average


def test_merge_totals():
    assert merge_totals({"food": 5}, {"food": 2, "rent": 9}) == {"food": 7, "rent": 9}
    assert merge_totals({}, {}) == {}


def test_longest_run():
    assert longest_run(["a", "b", "b", "b", "a"]) == 3
    assert longest_run([]) == 0
    assert longest_run([None, None]) == 2


def test_safe_average():
    assert safe_average(["10", "x", "5"]) == 7.5
    assert safe_average(["x", ""]) is None
