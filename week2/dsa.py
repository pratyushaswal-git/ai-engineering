"""DSA: one problem a day on Days 1 to 4, 30 minutes each.

Write the time complexity above each answer, e.g. # O(n) time
Check one with:  python -m pytest tests/test_dsa.py -k palindrome
"""


def is_palindrome(text):
    """Day 1, two pointers. LeetCode 125.
    True if the text reads the same both ways, ignoring case and anything
    that is not a letter or digit. Do not reverse the string.

    is_palindrome("A man, a plan, a canal: Panama") -> True
    """
    raise NotImplementedError


def two_sum_sorted(nums, target):
    """Day 2, two pointers. Like LeetCode 167, but positions start at 0.
    nums is sorted. Return positions [i, j] of the two numbers adding to target.
    There is exactly one answer. Do not use a dictionary or set.

    two_sum_sorted([2, 7, 11, 15], 9) -> [0, 1]
    """
    raise NotImplementedError


def group_anagrams(words):
    """Day 3, hashing. LeetCode 49.
    Group words made of the same letters. Keep first-seen order.

    group_anagrams(["eat", "tan", "tea", "nat"]) -> [["eat", "tea"], ["tan", "nat"]]
    """
    raise NotImplementedError


def max_profit(prices):
    """Day 4, sliding window. LeetCode 121.
    Buy on one day and sell on a later day. Return the best profit, or 0.

    max_profit([7, 1, 5, 3, 6, 4]) -> 5   (buy at 1, sell at 6)
    """
    raise NotImplementedError
