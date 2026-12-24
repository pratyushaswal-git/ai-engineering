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
    listcmd = commands.add_parser("list", help="list expenses with optional --category and --month")
    listcmd.add_argument("--category")
    listcmd.add_argument("--month")

    # TODO: "delete" with an id (use type=int)
    delete = commands.add_parser("delete", help="delete an expense with id")
    delete.add_argument("id", type=int)

    # TODO: "summary" with optional --month
    summary = commands.add_parser("summary", help="get a summary of expenses")
    summary.add_argument("--month")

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
    # raise NotImplementedError
    t = Tracker.load(args.file)
    if args.command == "add":
        parsed_amount = parse_amount(args.amount)
        parsed_date = parse_day(args.date)
        expense = Expense(parsed_amount, args.category, parsed_date, args.note)
        newid = t.add(expense)
        t.save(args.file)
        print(f"{newid}, {expense}")

    elif args.command == "list":
        found = t.find(category=args.category, month=args.month)
        if not found:
            print("No expenses found.")
        else:
            for expenseid, expense in found:
                print(f"ID: {expenseid}, Expense: {expense}")
            totalamount = t.total(category=args.category, month=args.month)
            print(f"Total: Rs {totalamount/100:.2f}")

    elif args.command == "delete":
        deleted = t.delete(args.id)
        print(deleted)
        t.save(args.file)

    elif args.command == "summary":
        pairs = t.by_category(month=args.month)
        for category, paise in pairs:
            print(f"Category: {category}: Rs {paise/100:.2f}")

        total = t.total(month=args.month)
        print(f"Total: Rs {total/100:.2f}")

    else:
        raise ValueError("Command not found")

def main(argv=None):
    """Run one command. Return 0 if it worked.

    On InvalidExpense or BrokenFile, print "Error: ..." and return 1.
    The user should never see a traceback for a typing mistake.
    """
    args = build_parser().parse_args(argv)
    # raise NotImplementedError
    try:
        run(args)
        return 0
    except (InvalidExpense, BrokenFile) as error:
        print(f"Error: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
