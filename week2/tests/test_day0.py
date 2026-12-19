from day0 import first_repeat, group_by_first_letter, second_largest


def test_second_largest():
    assert second_largest([4, 9, 9, 2]) == 4
    assert second_largest([-5, -2, -9]) == -5
    assert second_largest([5, 5]) is None
    assert second_largest([]) is None


def test_group_by_first_letter():
    assert group_by_first_letter(["Asha", "ravi", "", "amit"]) == {"a": ["Asha", "amit"], "r": ["ravi"]}
    assert group_by_first_letter([]) == {}


def test_first_repeat():
    assert first_repeat(["a", "b", "c", "b", "a"]) == "b"
    assert first_repeat([1, 2, 3]) is None
