"""Day 3: loops, lists, dictionaries and sets.

A lead is a dictionary such as:
    {"name": "Asha", "email": "asha@example.com", "source": "google"}

Do not import anything today: write the loops yourself.
Check yourself with:  python -m pytest tests/test_day3.py
"""


def count_by_source(leads):
    """Return how many leads came from each source.

    -> {"google": 2, "instagram": 1}
    """
    # raise NotImplementedError
    sources = {}
    for lead in leads:
        if lead["source"] not in sources:
            sources[lead["source"]] = 1
        else:
            sources[lead["source"]] += 1

    return sources


def names_by_source(leads):
    """Return the names for each source, in their original order.

    -> {"google": ["Asha", "Ravi"], "instagram": ["Meera"]}
    """
    # raise NotImplementedError
    sources = {}
    for lead in leads:
        if lead["source"] not in sources:
            sources[lead["source"]] = []
        sources[lead["source"]].append(lead["name"])

    return sources


def unique_emails(leads):
    """Return emails without repeats, keeping first-seen order.
    Treat "A@x.com" and "a@x.com" as the same; return them in lower case.
    """
    # raise NotImplementedError
    emails = []
    for lead in leads:
        email = ""
        email = lead["email"].strip().lower()
        if email not in emails:
            emails.append(email)

    return emails


def top_sources(counts, n):
    """Return the n biggest (source, count) pairs, biggest first.
    Break ties alphabetically by source.

    top_sources({"google": 2, "instagram": 5}, 1) -> [("instagram", 5)]
    """
    # raise NotImplementedError

    def get_counts(item):
        return (-item[1], item[0])
    
    pairs = sorted(counts.items(), key=get_counts)
    pairs = pairs[:n]
    return pairs


def cost_per_lead(spend, counts):
    """Return spend divided by leads for each source in `spend`, to 2 decimals.
    Use None where a source has no leads.

    cost_per_lead({"google": 900, "print": 500}, {"google": 2})
    -> {"google": 450.0, "print": None}
    """
    # raise NotImplementedError
    dict1 = {}
    for source, value in spend.items():
        if source in counts:
            if counts[source] == 0:
                dict1[source] = None
            else:
                value1 = round(value/counts[source], 2)
                dict1[source] = value1
        else:
            dict1[source] = None

    return dict1
