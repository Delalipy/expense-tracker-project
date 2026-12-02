# My Expense Tracker

This is my project for CSC-44102 at Keele. It's a small app for keeping track of what I spend money on.

I made two versions of it. One is a text version that runs in the terminal (cli.py) and the other is a window version with buttons and boxes (gui.py). They both do the same things because they use the same code underneath. The text and window files only ask for things and show things. The real work happens in tracker.py.

## What it can do

- Add an expense with the amount, the date, what type it is (Food, Transport, Rent, Bills, Shopping or Other) and a note if you want
- See all your expenses and the total
- Change or delete an expense
- Search by type, by month, or by a word in the note
- Sort by date or by amount. I wrote the sorting myself using bubble sort instead of Python's sort()
- Set a budget for a month and see if you are OK, getting close (WARNING at 80%) or OVER
- See how much you spent on each type in a month
- Everything is saved, so it is still there when you open the app again

It also checks what you type. For example it won't take a negative amount, a date like 31/02/2026, or a category that isn't on the list. It tells you what went wrong instead of crashing.

## The files

expense.py holds the Expense class. One Expense is one thing I spent money on.

tracker.py is the main part. It has the ExpenseTracker class with all the checks, the search, the bubble sort, the totals and the budget.

storage.py saves everything to CSV files and loads it back when the app starts.

cli.py is the text version with the menu.

gui.py is the window version made with Tkinter.

test_tracker.py has my 46 tests.

requirements.md is the list of what the app needed to do, and design.md is how I planned it.

## How to run it

You need Python 3. The window version also needs tkcalendar for the little calendar you use to pick a date, so install that first:

  pip install -r requirements.txt

Then for the text version:

    python cli.py

Or for the window version:

    python gui.py

## Tests

The tests check the main code: adding, the input checks, search, sort, budget, totals and saving. To run them:

    python -m unittest

You should see "Ran 46 tests" and "OK" at the end.

## Where the data goes

When you add something, the app makes expenses.csv and budgets.csv in the same folder. I didn't put these on GitHub because they're just my test data.