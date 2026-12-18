"""Day 1: functions and strings.

Replace each `raise NotImplementedError` with your own code.
Check yourself with:  python -m pytest tests/test_day1.py
"""


def clean_name(raw):
    """Trim the ends, collapse repeated spaces, and capitalise each word.

    clean_name("  asha   RAWAT ") -> "Asha Rawat"
    """
    # raise NotImplementedError
    clean = raw.strip()
    clean = " ".join(clean.split())
    clean = clean.title()
    return clean


def initials(full_name):
    """Return upper-case initials.

    initials("asha rawat") -> "AR"
    """
    initial =""
    for n in full_name.split():
        initial = initial + "".join(n[0].upper())
    return initial


def discounted_price(price, percent_off=0):
    """Return the price after a discount, rounded to 2 decimals.

    discounted_price(1999, 10) -> 1799.1
    discounted_price(500)      -> 500
    """
    # raise NotImplementedError
    final = round(price - price*percent_off*0.01, 2)
    return final


def greeting(name, part_of_day="morning"):
    """Return a greeting that uses clean_name().

    greeting(" asha ")            -> "Good morning, Asha!"
    greeting("asha", "evening")   -> "Good evening, Asha!"
    """
    # raise NotImplementedError
    name = clean_name(name)
    part_of_day = "Good " + part_of_day
    part_of_day = part_of_day.strip()
    part_of_day = " ".join(part_of_day.split())
    part_of_day = part_of_day.capitalize()

    greetingmsg = part_of_day + ", " + name + "!"

    return greetingmsg
