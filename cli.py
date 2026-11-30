"""cli.py - The text (menu) version of the Expense Tracker (FR-16).

It only asks questions and prints answers. All the rules live in tracker.py.
"""

from tracker import ExpenseTracker, CATEGORIES
import storage


def show_expenses(tracker, expenses):
    """Print a list of expenses with their numbers, then the total."""
    if not expenses:
        print("No expenses to show.")
        return
    for expense in expenses:
        number = tracker.expenses.index(expense) + 1  # its number in the full list
        print(f"{number}. {expense}")
    print(f"Total: £{tracker.total(expenses):.2f}")


def save(tracker):
    """Write the expenses and budgets to their CSV files."""
    storage.save_expenses(tracker.expenses)
    storage.save_budgets(tracker.budgets)


def add(tracker):
    """Ask for the details and add a new expense."""
    amount = input("Amount (£): ")
    date = input("Date (DD/MM/YYYY): ")
    category = input("Category (" + ", ".join(CATEGORIES) + "): ")
    note = input("Note (optional): ")
    try:
        expense = tracker.add_expense(amount, date, category, note)
    except ValueError as error:
        print("Error:", error)
        return
    save(tracker)
    print("Added:", expense)


def edit(tracker):
    """Ask which expense to change, then ask for its new details."""
    show_expenses(tracker, tracker.expenses)
    number = input("Number of the expense to edit: ")
    amount = input("New amount (£): ")
    date = input("New date (DD/MM/YYYY): ")
    category = input("New category: ")
    note = input("New note (optional): ")
    try:
        expense = tracker.edit_expense(number, amount, date, category, note)
    except ValueError as error:
        print("Error:", error)
        return
    save(tracker)
    print("Changed to:", expense)


def delete(tracker):
    """Ask which expense to delete, confirm, then delete it."""
    show_expenses(tracker, tracker.expenses)
    number = input("Number of the expense to delete: ")
    if input("Are you sure? (y/n): ").strip().lower() != "y":
        print("Nothing deleted.")
        return
    try:
        expense = tracker.delete_expense(number)
    except ValueError as error:
        print("Error:", error)
        return
    save(tracker)
    print("Deleted:", expense)


def search(tracker):
    """Ask for filters (Enter to skip any) and show the matching expenses."""
    print("Press Enter to skip any box.")
    category = input("Category: ")
    month = input("Month (MM/YYYY): ")
    keyword = input("Keyword: ")
    show_expenses(tracker, tracker.search(category, month, keyword))


def sort(tracker):
    """Sort the expenses by date or amount with bubble sort."""
    field = input("Sort by (date/amount): ").strip().lower()
    try:
        tracker.sort_by(field)
    except ValueError as error:
        print("Error:", error)
        return
    save(tracker)
    show_expenses(tracker, tracker.expenses)


def budget(tracker):
    """Set a monthly budget (optional) and show the month's summary."""
    month = input("Month (MM/YYYY): ")
    amount = input("New budget in £ (or press Enter to keep it): ")
    try:
        month = tracker.check_month(month)
        if amount.strip():
            tracker.set_budget(month, amount)
            save(tracker)
        if month in tracker.budgets:
            status = tracker.budget_status(month)
            print(f"Budget £{status['budget']:.2f} | Spent £{status['spent']:.2f} | "
                  f"Left £{status['left']:.2f} | {status['status']}")
        else:
            print(f"No budget set for {month}.")
    except ValueError as error:
        print("Error:", error)
        return
    totals = tracker.totals_by_category(month)
    for category in totals:
        print(f"  {category}: £{totals[category]:.2f}")


def main():
    """Load saved data, then show the menu until the user chooses 0."""
    tracker = ExpenseTracker()
    tracker.expenses = storage.load_expenses()
    tracker.budgets = storage.load_budgets()

    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add an expense")
        print("2. View all expenses")
        print("3. Edit an expense")
        print("4. Delete an expense")
        print("5. Search and filter")
        print("6. Sort")
        print("7. Monthly budget and summary")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add(tracker)
        elif choice == "2":
            show_expenses(tracker, tracker.expenses)
        elif choice == "3":
            edit(tracker)
        elif choice == "4":
            delete(tracker)
        elif choice == "5":
            search(tracker)
        elif choice == "6":
            sort(tracker)
        elif choice == "7":
            budget(tracker)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from the menu.")


if __name__ == "__main__":
    main()