import json
from day1 import InvalidExpense, parse_day
from day2 import BrokenFile


def parse_amount(text):
    """Turn text into whole paise.
    
        Ignore spaces at the ends and any commas.
        parse_amount("125.50")  -> 12550
        parse_amount("1,250")   -> 125000
        Raise InvalidExpense if it is not a number, or is zero or negative.
        """
    amount = text.strip()
    amount = amount.replace(",", "")

    try:
        amount = round(float(amount)*100)
    except ValueError:
        raise InvalidExpense(f"{text!r} is not a number.")

    if amount <= 0:
        raise InvalidExpense(f"amount {text!r} cannot be negative or 0.")

    return amount


def load_json(path, default):
    """Return the data saved at path.
    
        - If the file does not exist, return default.
        - If the file is not valid JSON, raise BrokenFile with the path in the message.
        """
    try:
        with open(path, "r", encoding="UTF-8") as f:
            data = json.load(f)
            return data
    except FileNotFoundError:
        return default
    except json.JSONDecodeError:
        raise BrokenFile(path)


class Expense:
    """One expense.
    
    Expense(12550, " Food ", date(2026, 12, 18), "lunch")
    """
    
    def __init__(self, paise, category, day, note=""):
        """Store paise, category, day and note on self.

        - category is trimmed and lower case
        - note is trimmed
        - Raise InvalidExpense if paise is not above 0, or category is empty
        """
        # raise NotImplementedError
        category = category.strip().lower()
        note = note.strip()

        if paise <= 0:
            raise InvalidExpense("expense cannot be 0 or negative")

        if not category:
            raise InvalidExpense("Category cannot be empty")
        
        self.paise = paise
        self.category = category
        self.day = day
        self.note = note
        

    def __str__(self):
        """Return, for example: "2026-12-18 | food | Rs 125.50 | lunch"
        Leave off the last " | " part when there is no note.
        """
        # raise NotImplementedError
        if not self.note or self.note == "":
            return f"{self.day} | {self.category} | Rs {self.paise/100:.2f}"
        else:
            return f"{self.day} | {self.category} | Rs {self.paise/100:.2f} | {self.note}"
        

    def to_dict(self):
        """Return a dictionary that JSON can save. The day becomes text.

        {"paise": 12550, "category": "food", "day": "2026-12-18", "note": "lunch"}
        """
        # raise NotImplementedError
        expensedict = {}
        expensedict["paise"] = self.paise
        expensedict["category"] = self.category
        expensedict["day"] = self.day.isoformat()
        if self.note:
            expensedict["note"] = self.note

        return expensedict
        
        

    @classmethod
    def from_dict(cls, data):
        """The reverse of to_dict: build an Expense from a dictionary."""
        # raise NotImplementedError
        paise = data["paise"]
        category = data["category"]
        day = parse_day(data["day"])
        note = data["note"]

        return cls(paise, category, day, note)
