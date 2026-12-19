# Week 2 guide

Read one day at a time. Type the examples into a practice file and change them.

## Day 1: errors

**When code cannot do its job, it raises an error. `try` / `except` catches it.**

```python
def to_number(text):
    try:
        return int(text)
    except ValueError:
        return None

print(to_number("5"))      # 5
print(to_number("five"))   # None
```

Python jumps to `except` as soon as a line inside `try` fails.

**You can raise errors yourself.** `raise` stops the function at once, like `return`,
but it signals a problem instead of giving an answer.

```python
class InvalidAge(ValueError):
    """Our own kind of error."""

def check_age(text):
    try:
        age = int(text)
    except ValueError:
        raise InvalidAge(f"{text!r} is not a number")
    if age < 0:
        raise InvalidAge("age cannot be negative")
    return age
```

**Catch it where you can do something about it.**

```python
good, bad = [], []
for text in ["20", "abc", "-1"]:
    try:
        good.append(check_age(text))
    except InvalidAge:
        bad.append(text)
# good is [20], bad is ["abc", "-1"]
```

Rules: put as little as possible inside `try`, and name the error you expect.
A bare `except:` hides real bugs, even typing mistakes in your own code.

**Hint for `parse_amount`:** `int(1.15 * 100)` gives 114, not 115. Try `round` instead.

## Day 2: files

**Open a file with `with`, so Python closes it for you.**

| Mode | Meaning |
|---|---|
| `"r"` | read (the default) |
| `"w"` | write, replacing everything |
| `"a"` | append, adding to the end |

```python
with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("hello\n")       # write does not add a new line for you
```

**JSON saves lists and dictionaries as text.**

```python
import json

with open("marks.json", "w", encoding="utf-8") as f:
    json.dump({"Asha": 90}, f, indent=2)

with open("marks.json", encoding="utf-8") as f:
    marks = json.load(f)     # {"Asha": 90}
```

Two errors to expect: `FileNotFoundError` from `open`, and `json.JSONDecodeError`
from `json.load`. You can catch each one separately:

```python
try:
    ...
except FileNotFoundError:
    ...
except json.JSONDecodeError:
    ...
```

**CSV with dictionaries:**

```python
import csv

with open("marks.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "marks"], extrasaction="ignore")
    writer.writeheader()
    writer.writerow({"name": "Asha", "marks": 90, "city": "Delhi"})   # city is ignored
```

## Day 3: classes

**A class keeps data and the functions that use it together.**

```python
class Student:
    def __init__(self, name, marks):
        if marks < 0:
            raise ValueError("marks cannot be negative")
        self.name = name.strip()
        self.marks = marks

    def has_passed(self):
        return self.marks >= 40

    def __str__(self):
        return f"{self.name}: {self.marks}"

asha = Student(" Asha ", 90)
print(asha.name)           # Asha
print(asha.has_passed())   # True
print(asha)                # Asha: 90   (print uses __str__)
```

- `Student(...)` makes one student and runs `__init__`.
- `self` is the student you are working with. `asha.has_passed()` means `self` is `asha`.
- `self.name = ...` saves a value on that student. Without `self.` it is lost.

**`@classmethod` gives a second way to build one.** `cls` is the class itself.

```python
    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["marks"])

ravi = Student.from_dict({"name": "Ravi", "marks": 70})
```

**Dates and JSON:** JSON cannot save a `date`. `day.isoformat()` gives text, and
your `parse_day` turns it back.

**Two decimals:** `f"{5 / 100:.2f}"` gives `0.05`.

## Day 4: a class that holds others

```python
class Classroom:
    def __init__(self):
        self.students = {}      # a new dictionary for every classroom
        self.next_id = 1

    def add(self, student):
        student_id = self.next_id
        self.students[student_id] = student
        self.next_id += 1
        return student_id

    def passed(self):
        result = []
        for student_id, student in self.students.items():
            if student.has_passed():
                result.append((student_id, student))
        return result

    def count_passed(self):
        return len(self.passed())     # one method can use another
```

**Tips for `Tracker`**

- `total` and `by_category` should use `find`, so the filter is written only once.
- For the month, `day.isoformat()` gives `"2026-12-18"`. What do its first 7 characters give?
- For the order, use a `sort_rule` that returns two things, as in Week 1.
- JSON turns dictionary keys into text, so `{1: ...}` comes back as `{"1": ...}`.
  Save a list instead, with the id inside each item.

## Day 5: writing your own tests

**A test has three parts: set up, act, check.**

```python
def test_add_gives_first_id():
    room = Classroom()                       # set up
    new_id = room.add(Student("Asha", 90))   # act
    assert new_id == 1                       # check
```

**Check that an error is raised:**

```python
def test_negative_marks():
    with pytest.raises(ValueError):
        Student("Asha", -1)
```

**Test the edges.** If the pass mark is 40, then 90 and 10 prove very little. A
wrong `>` instead of `>=` only shows up at exactly 40. So test 39, 40 and 41.

`check_my_tests.py` runs your tests on five broken copies of `budget.py`. If it
says MISSED, some rule in the docstring is not tested yet. Read the rules again
before you look in the `broken` folder.

## Day 6: a command-line program

`argparse` turns what you type into values:

```python
import argparse

parser = argparse.ArgumentParser()
commands = parser.add_subparsers(dest="command", required=True)

greet = commands.add_parser("greet")
greet.add_argument("name")                     # must be given
greet.add_argument("--times", type=int, default=1)   # optional

args = parser.parse_args(["greet", "Asha", "--times", "2"])
print(args.command, args.name, args.times)     # greet Asha 2
```

Then decide what to do:

```python
if args.command == "greet":
    ...
elif args.command == "bye":
    ...
```

**Build it in this order:** `add`, then `list`, `delete`, `summary`, and errors last.
After each one, run it yourself as well as running the tests.

`main` should be short: call `run(args)` inside `try`, return 0, and turn
`InvalidExpense` or `BrokenFile` into a printed message and `return 1`.
To print the message inside an error, use `except InvalidExpense as error:` and
then `print(f"Error: {error}")`.

## Two pointers, for the DSA problems

Start one finger at each end and move them towards each other:

```python
letters = "abcde"
left, right = 0, len(letters) - 1
while left < right:
    print(letters[left], letters[right])   # a e, then b d
    left += 1
    right -= 1
```

- **`is_palindrome`:** skip a character that is not a letter or digit (`isalnum()`).
- **`two_sum_sorted`:** if the sum is too small, which finger should move?
- **`group_anagrams`:** what do "eat" and "tea" have in common once you sort their letters?
- **`max_profit`:** walk through once, remembering the lowest price so far.
