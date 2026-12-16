# Week 1: Python core, debugging and Git

## Set up (once)

Open this folder in VS Code, then in its terminal:

Windows:

    py -3 -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt

Mac or Linux:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

Then run `python -m pytest`. Almost everything fails. Your job is to turn it green.

## Files

| Day | File | Tests |
|---|---|---|
| 1 | day1.py | python -m pytest tests/test_day1.py |
| 2 | day2.py | python -m pytest tests/test_day2.py |
| 3 | day3.py | python -m pytest tests/test_day3.py |
| 4 | day4_buggy.py, BUGS.md | python -m pytest tests/test_day4.py |
| 5 | day5.py | python -m pytest tests/test_day5.py |
| 6 | project.py, leads.csv | python -m pytest tests/test_project.py |
| 7 | REFLECTION.md | none |

## Rules

- No AI-written code this week. AI may explain an error or an idea.
- Stuck for 25 minutes? Ask for a hint, not the answer.
- Do not edit the tests.
- Commit after each function passes.

The people and numbers in leads.csv are invented.
