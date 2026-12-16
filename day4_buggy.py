"""Day 4: debugging. This code runs, but every function has ONE bug.

Rules:
1. Do not rewrite a function. Each bug can be fixed by changing 1 or 2 lines.
2. Use the VS Code debugger: set a breakpoint, step through, watch the values.
3. Write each bug down in BUGS.md before you fix it.

Check yourself with:  python -m pytest tests/test_day4.py
"""


def add_lead(lead, leads=None):
    """Add a lead to the list and return it. With no list given, start a new one."""
    if leads is None:
        leads = []
    leads.append(lead)
    
    return leads


def last_n_days(daily_spend, n):
    """Return the last n values. n may be 0."""
    if n==0:
        l=[]
        return l
    else: 
        return daily_spend[-n:]


def conversion_rate(sales, clicks):
    """Return sales as a percentage of clicks, to 1 decimal. 0.0 if no clicks."""
    if clicks == 0:
        return 0.0
    return round(sales / clicks * 100, 1)


def remove_test_leads(leads):
    """Return the leads whose name is not "test"."""

    final = leads.copy()
    for lead in leads:
        if lead == "test":
            final.remove(lead)
    return final


def best_day(spend_by_day):
    """Return the day with the LOWEST cost per sale."""
    best = None
    best_cost = 0
    for day, cost in spend_by_day.items():
        if best_cost == 0:
            best_cost = cost
            best = day
        elif cost < best_cost:
            best = day
            best_cost = cost
    return best
