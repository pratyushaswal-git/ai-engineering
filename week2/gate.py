"""Week 2 gate. 30 minutes for 3 problems. No AI, no notes, no old code.

To pass, solve any 2 of the 3.
Check with:  python -m pytest tests/test_gate.py
Do not open this file until you are ready to start the timer.
"""

def merge_totals(a, b):
    """Add two dictionaries of totals together. Do not change a or b.

    merge_totals({"food": 5}, {"food": 2, "rent": 9}) -> {"food": 7, "rent": 9}
    """
    # raise NotImplementedError
    combined = a
    for each in b:
        if each in a:
            combined[each] = a[each] + b[each]
        else:
            combined[each] = b[each]

    return combined



def longest_run(items):
    """Return the length of the longest run of equal neighbours.

    longest_run(["a", "b", "b", "b", "a"]) -> 3
    """
    # raise NotImplementedError
    run = 1
    longest = 1

    if len(items) == 0:
        return 0
    
    for i in range(1, len(items)):
        if items[i] == items[i-1]:
            run += 1
            longest += 1
        else:
            longest = run
            run = 1

    return longest


def safe_average(texts):
    """Return the average of the texts that are numbers, to 2 decimals.
    Ignore the others. Return None if there are no numbers.

    safe_average(["10", "x", "5"]) -> 7.5
    """
    # raise NotImplementedError
    sum = 0
    length = 0

    for num in texts:
        if num.isdigit():
            sum = sum + int(num)
            length += 1

    if length == 0:
        return None
    
    average = round(sum/length, 2)
    return average
