"""Day 5: your first DSA pattern, hashing (using a set or dict to remember).

For each problem:
1. Spend up to 25 minutes on it alone, starting with any version that works.
2. Write its time complexity in a comment, e.g. # O(n^2) time, O(1) space
3. Improve it until the speed test passes too.

Check yourself with:  python -m pytest tests/test_day5.py
"""


def contains_duplicate(nums):
    """Return True if any value appears at least twice."""
    # Time complexity O(n)
    a = set()
    for n in nums:
        a.add(n)

    return len(nums) != len(a)
       
    # raise NotImplementedError


def is_anagram(a, b):
    """Return True if b uses exactly the same letters as a. Do not use sorted()."""
    # raise NotImplementedError
    # time complexity O(n)
    countsa = {}
    countsb = {}

    for char in a:
        countsa[char] = countsa.get(char,0)+1

    for char in b:
        countsb[char] = countsb.get(char,0)+1

    return countsa == countsb



def two_sum(nums, target):
    """Return the positions [i, j], i < j, of the two numbers adding to target.
    There is always exactly one answer.

    two_sum([2, 7, 11, 15], 9) -> [0, 1]
    """
    # raise NotImplementedError
    # for i in range(len(nums)):
    #     for j in range(i+1, len(nums)):
    #         if nums[i]+nums[j] == target:
    #             return [i,j]

    positions = {}
    for i in range(len(nums)):
        need = target-nums[i]
        if need in positions:
            return [positions[need], i]
        positions[nums[i]] = i