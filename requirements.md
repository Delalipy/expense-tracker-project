# Requirements

This is what my expense tracker needs to do. I've numbered each one (R1, R2 and so on) so I can point back to them in my design, code and tests.

## What the app must do

R1. The user can add an expense with an amount, a date, a category and an optional note.

R2. The amount must be a number above £0 and no more than £100,000. You can type a £ sign or commas, and the amount is rounded to 2 decimal places.

R3. The date must be a real date written as DD/MM/YYYY and not before 01/01/2000. Future dates are allowed.

R4. The category must be one of Food, Transport, Rent, Bills, Shopping or Other. Capital letters don't matter.

R5. The user can see all their expenses and the total spent.

R6. The user can change an expense.

R7. The user can delete an expense.

R8. Expenses and budgets are saved to CSV files and loaded again when the app starts.

R9. If there is no saved file yet, the app just starts empty instead of crashing. Broken lines in the file are skipped.

R10. The user can filter expenses by category, by month, or both.

R11. The user can search for a word in the note or the category.

R12. The user can sort expenses by date or by amount. I use my own bubble sort for this.

R13. The user can set a budget for a month. Budgets are saved in budgets.csv.

R14. For a month with a budget, the app shows how much was spent, how much is left, and a status: OK (under 80%), WARNING (80% to 100%) or OVER (more than 100%).

R15. The app shows the total spent in each category, for all time or for one month.

R16. The text version (cli.py) can do everything in R1 to R15.

R17. The window version (gui.py) can do everything in R1 to R15.

## How the app should behave

Q1. It should be easy to use, with clear menus and labels, and a clear message when something is typed wrong.

Q2. It should not crash on bad input or a broken file.

Q3. The logic is kept in its own files (expense.py, tracker.py and storage.py) with no input() or print(), and each function has a short note (docstring) saying what it does.

Q4. It runs on any computer with Python 3. The window version also needs tkcalendar.

Q5. The logic can be tested on its own with unit tests.

Q6. Saved data comes back exactly the same when it is loaded again.