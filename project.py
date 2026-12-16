"""Day 6 project: turn a messy leads file into a weekly report.

Reuse your earlier work: clean_name, normalize_phone, is_valid_email...
Check yourself with:  python -m pytest tests/test_project.py
Then run it:          python project.py
"""
import csv

from day1 import clean_name
from day2 import is_valid_email, normalize_phone


def load_leads(path):
    """Read the CSV file and return a list of dictionaries, one per row."""
    raise NotImplementedError


def clean_leads(rows):
    """Return a new list of cleaned leads. Do not change `rows`.

    For each row:
    - name   : use clean_name
    - phone  : use normalize_phone (None if invalid)
    - email  : trimmed and lower case, or None if invalid
    - source : trimmed and lower case, or "unknown" if empty
    - status : trimmed and lower case
    Then:
    - Drop a lead that has neither a valid phone nor a valid email.
    - Drop repeats. A lead repeats an earlier kept lead if it has the same
      phone or the same email (None never matches). Keep the first one.
    """
    raise NotImplementedError


def summarize(leads):
    """Return a dictionary:

    {
      "total": 3,
      "by_source": {
          "google": {"leads": 2, "joined": 1, "rate": 50.0},
          ...
      },
      "best_source": "google",
    }
    "joined" counts leads whose status is "joined".
    "rate" is joined / leads as a percentage, to 1 decimal.
    "best_source" has the highest rate. Break ties by more leads, then A to Z.
    With no leads: total 0, by_source {}, best_source None.
    """
    raise NotImplementedError


def main():
    """Load leads.csv, clean and summarise it, then print a readable report
    and save the same text to report.txt. The layout is your choice."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
