"""Day 2: files. Read the Day 2 part of GUIDE.md first.

Check yourself with:  python -m pytest tests/test_day2.py
"""
import csv
import json


class BrokenFile(Exception):
    """Raised when a saved file exists but cannot be understood."""


def save_json(path, data):
    """Write data to path as JSON, replacing what was there."""
    # raise NotImplementedError
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        


def load_json(path, default):
    """Return the data saved at path.

    - If the file does not exist, return default.
    - If the file is not valid JSON, raise BrokenFile with the path in the message.
    """
    # raise NotImplementedError
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data
    except FileNotFoundError:
        return default
    except json.JSONDecodeError:
        raise BrokenFile(path)


def add_line(path, text):
    """Add text as a new line at the end of the file, keeping what is there."""
    # raise NotImplementedError
    with open(path, "a", encoding="utf-8") as f:
        f.write(text)
        f.write("\n")


def export_csv(path, rows, columns):
    """Write a list of dictionaries to a CSV file with a header row.
    Write only the given columns, in that order. Ignore any other keys.
    """
    # raise NotImplementedError
    try:
        with open(path, "w", encoding="utf-8") as f:
            writer = csv.DictWriter(f, columns, extrasaction="ignore")
            writer.writeheader()
            for row in rows:
                writer.writerow(row)
    except FileNotFoundError:
        raise FileNotFoundError("File not found")
    

