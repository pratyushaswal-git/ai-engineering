"""Day 2: conditionals.

Check yourself with:  python -m pytest tests/test_day2.py
"""


def normalize_phone(raw):
    """Return a 10-digit Indian mobile number as a string, or None if invalid.

    - Ignore every character that is not a digit.
    - Drop a leading "91" if that leaves 10 digits, or a leading "0" likewise.
    - A valid number has exactly 10 digits and starts with 6, 7, 8 or 9.

    normalize_phone("+91 90000-00001") -> "9000000001"
    normalize_phone("12345")           -> None
    """
    # raise NotImplementedError
    clean = ""
    for ch in raw:
        if ch.isdigit():
            clean = clean + ch

    if len(clean) == 12 and clean.startswith("91") and clean[2] in "6789":
        clean = clean[2:]
        return clean
    elif len(clean) == 11 and clean.startswith("0") and clean[1] in "6789":
        clean = clean[1:]
        return clean
    elif len(clean) == 10 and clean[0] in "6789":
        return clean
    else:
        return None
        

    



def is_valid_email(text):
    """Simple check, not a full one. Ignore spaces at the ends. Valid means:
    exactly one "@", something before it, a "." somewhere after it,
    the part after "@" does not start or end with ".", and no spaces inside.
    """
    # raise NotImplementedError
    email = text.strip()
    if len(email.split(" ")) > 1:
        return False

    counter = 0
    for ch in email:
        if ch == "@":
            counter +=1
    if counter > 1 or counter == 0:
        return False

    if "." not in email.split("@")[1]:
        return False

    if email[0] == "@" or email[-1] == "@" or email[0] == "." or email[-1] == ".":
        return False

    n=0
    for ch in email:
        n +=1
        if ch == "@" and email[n]==".":
            return False

    return True


def lead_temperature(budget, days_since_contact):
    """Classify a lead.

    "hot"  : budget is 5000 or more AND contacted within the last 3 days
    "cold" : contacted more than 14 days ago, whatever the budget
    "warm" : everything else
    Raise ValueError if either number is negative.
    """
    # raise NotImplementedError
    if budget < 0 or days_since_contact < 0:
        raise ValueError

    if budget >= 5000 and days_since_contact <4:
        return "hot"
    elif days_since_contact > 14:
        return "cold"
    else:
        return "warm"

def batch_for_hour(hour):
    """Return the class batch for a 24-hour clock hour.

    5 to 10 -> "morning", 16 to 20 -> "evening" (both ends included)
    any other hour from 0 to 23 -> "closed"
    outside 0 to 23 -> raise ValueError
    """
    # raise NotImplementedError
    if int(hour)>=5 and int(hour)<=10:
        return "morning"
    elif int(hour)>=16 and int(hour)<=20:
        return "evening"
    elif (int(hour)>=0 and int(hour)<=4) or (int(hour)>=21 and int(hour)<=23) or (int(hour)>=11 and int(hour)<=15):
        return "closed"
    else:
        raise ValueError