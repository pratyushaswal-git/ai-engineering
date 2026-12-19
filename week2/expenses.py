"""Day 6 project: the expense tracker you can run. Read Day 6 in GUIDE.md first.

    python expenses.py add 125.50 food --date 2026-12-18 --note lunch
    python expenses.py list --category food --month 2026-12
    python expenses.py delete 1
    python expenses.py summary --month 2026-12

Check yourself with:  python -m pytest tests/test_project.py
"""
import argparse
import sys
from datetime import date

from day1 import InvalidExpense, parse_amount, parse_day
from day2 import BrokenFile
from expense import Expense
from tracker import Tracker


def build_parser():
    """Describe the commands. `add` is done for you: copy its pattern."""
    parser = argparse.ArgumentParser(description="Track your expenses")
    parser.add_argument("--file", default="expenses.json", help="where to save")
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="add an expense")
    add.add_argument("amount")
    add.add_argument("category")
    add.add_argument("--date", default=date.today().isoformat())
    add.add_argument("--note", default="")

    # TODO: "list" with optional --category and --month
    # TODO: "delete" with an id (use type=int)
    # TODO: "summary" with optional --month

    return parser


def run(args):
    """Load the tracker, do what args.command says, and save if it changed.

    add     : print the new id and the expense
    list    : print one line per expense with its id, then the total.
              Print "No expenses found." if there are none.
    delete  : print what was deleted
    summary : print each category with its total, biggest first, then the total
    Show money in rupees, such as Rs 125.50.
    """
    raise NotImplementedError


def main(argv=None):
    """Run one command. Return 0 if it worked.

    On InvalidExpense or BrokenFile, print "Error: ..." and return 1.
    The user should never see a traceback for a typing mistake.
    """
    args = build_parser().parse_args(argv)
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main())
