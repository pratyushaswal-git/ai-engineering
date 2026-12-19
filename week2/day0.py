"""Day 0: Week 1 check. 30 minutes, no AI, no notes, no old code.

Solve any 2 of the 3 to move on.
Check yourself with:  python -m pytest tests/test_day0.py
"""


def second_largest(nums):
    """Return the second largest different number, or None if there isn't one.

    second_largest([4, 9, 9, 2]) -> 4
    second_largest([5, 5])       -> None
    """
    # raise NotImplementedError
    if len(nums) == 0:
        return None

    maximum = max(nums)
    timesmax = nums.count(maximum)

    for i in range(timesmax):
        nums.remove(maximum)

    if len(nums) == 0:
        return None
    else:
        return max(nums)


def group_by_first_letter(words):
    """Group words by their first letter in lower case. Keep the original order
    and spelling. Skip empty words.

    group_by_first_letter(["Asha", "ravi", "amit"])
    -> {"a": ["Asha", "amit"], "r": ["ravi"]}
    """
    # raise NotImplementedError
    charset = set()

    for word in words:
        if word == "":
            continue
        charset.add(word[0].lower())

    finaldict = {}

    for char in charset:
        newlist = []
        for word in words:
            if word == "":
                continue
            if word[0].lower() == char:
                newlist.append(word)

        finaldict[char] = newlist

    return finaldict


def first_repeat(items):
    """Return the first item that has already appeared, or None.

    first_repeat(["a", "b", "c", "b", "a"]) -> "b"
    """
    # raise NotImplementedError
    appeared = []
    for char in items:
        if char in appeared:
            return char
        appeared.append(char)

    return None
