# Week 2 reflection

Write 1 to 3 sentences for each, without looking anything up.

1. What is the difference between `raise` and `return`? - raise is used to call an error and return gives a value.
2. Why is a bare `except:` a bad idea? - it doesnt tell us which error we are catching so it makes debugging difficult, its basically similar to leaving it as we still dont know which errors we are facing.
3. What is `self`? - self refers to the object of the same class we are in. suppose we have a class 'Student' and we have a property called 'name', in order to set name in one of the methods of the class, we will write "self.name =..."
4. Why does `Tracker` use `Expense` instead of plain dictionaries? - A dictionary can be anything and we need to put all the check again, but we have already build a Expense class where we have defined functions like __str__, from_dict(), to_dict() which we can easily use without any debugging required.
5. Which broken copy of budget.py was hardest to catch, and which input caught it? - the negative limit and negative spend was hardest to catch, it was caught by with pytest.raises(ValueError).
6. Why do we store paise instead of rupees with decimals? - with paise, we dont have to deal with decimal point while we are handling text, we can process decimals in code but storing it is not optimal as it creates confision.
7. Which exercise took longest, and what got you unstuck? - Tracker.py took the longest especially the find method took a lot of time as it has many elements to take care of.

Hours spent this week: 12
Hints I asked Claude for: around 10 times
