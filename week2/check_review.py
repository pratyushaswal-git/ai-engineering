import day1, day2, expense, review

day1.parse_amount = review.parse_amount
day2.load_json = review.load_json
expense.Expense = review.Expense

from tests.test_day1 import test_parse_amount, test_parse_amount_rejects
from tests.test_day2 import test_save_then_load, test_missing_file_gives_default, test_broken_file
from tests.test_day3 import *