import time
from dsa import group_anagrams, is_palindrome, max_profit, two_sum_sorted


def test_palindrome():
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("race a car") is False
    assert is_palindrome("0P") is False
    assert is_palindrome(" ,. ") is True


def test_two_sum_sorted():
    assert two_sum_sorted([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum_sorted([-3, 0, 3, 4], 0) == [0, 2]
    assert two_sum_sorted([3, 3], 6) == [0, 1]


def test_group_anagrams():
    assert group_anagrams(["eat", "tan", "tea", "nat", "bat"]) == [["eat", "tea"], ["tan", "nat"], ["bat"]]
    assert group_anagrams([]) == []


def test_max_profit():
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4]) == 0
    assert max_profit([]) == 0


def test_speed():
    nums = list(range(20_000))
    start = time.perf_counter()
    assert two_sum_sorted(nums, 39_997) == [19_998, 19_999]
    assert max_profit(nums) == 19_999
    assert time.perf_counter() - start < 0.5
