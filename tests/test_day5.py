import time
from day5 import contains_duplicate, is_anagram, two_sum


def test_contains_duplicate():
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3]) is False
    assert contains_duplicate([]) is False


def test_is_anagram():
    assert is_anagram("listen", "silent") is True
    assert is_anagram("aab", "abb") is False
    assert is_anagram("ab", "abc") is False


def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]


def test_speed():
    """A nested-loop answer is too slow here. Remember what you have seen instead."""
    nums = list(range(20_000))
    start = time.perf_counter()
    assert contains_duplicate(nums) is False
    assert two_sum(nums, 39_997) == [19_998, 19_999]
    assert time.perf_counter() - start < 0.5
