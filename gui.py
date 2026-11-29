"""gui.py - The Tkinter window version of the Expense Tracker (FR-17).

It only shows things and reads boxes. All the rules live in tracker.py.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from tkcalendar import DateEntry
from tracker import ExpenseTracker, CATEGORIES
import storage


class ExpenseApp:
    """The main window."""

    def __init__(self, root):
        """Load saved data, then build the form, the search bar, the table and the buttons."""
        self.tracker = ExpenseTracker()
        self.tracker.expenses = storage.load_expenses()
        self.tracker.budgets = storage.load_budgets()
        self.editing = None  # the number of the expense being edited, or None
        self.root = root
        self.root.title("Expense Tracker")

        # ---------- Form (top) ----------
        top = ttk.Frame(root)  # holds the form (left) and the budget (right)
        top.pack(padx=10, pady=10, fill="x")

        form = ttk.LabelFrame(top, text="Add or edit an expense", padding=10)
        form.pack(side="left", fill="y")

        ttk.Label(form, text="Amount (£)").grid(row=0, column=0, sticky="w")
        self.amount_box = ttk.Entry(form, width=15)
        self.amount_box.grid(row=0, column=1, pady=2)

        ttk.Label(form, text="Date").grid(row=1, column=0, sticky="w")
        self.date_box = DateEntry(form, width=13, date_pattern="dd/mm/yyyy")
        self.date_box.grid(row=1, column=1, pady=2)

        ttk.Label(form, text="Category").grid(row=2, column=0, sticky="w")
        self.category_box = ttk.Combobox(form, values=CATEGORIES, state="readonly", width=12)
        self.category_box.grid(row=2, column=1, pady=2)

        ttk.Label(form, text="Note (optional)").grid(row=3, column=0, sticky="w")
        self.note_box = ttk.Entry(form, width=15)
        self.note_box.grid(row=3, column=1, pady=2)

        self.add_button = ttk.Button(form, text="Add", command=self.submit_form)
        self.add_button.grid(row=4, column=1, pady=5)

        # ---------- Search, filter and sort (middle) ----------
        search_bar = ttk.LabelFrame(root, text="Search, filter and sort", padding=10)
        search_bar.pack(padx=10, pady=(0, 10), fill="x")

        ttk.Label(search_bar, text="Category").grid(row=0, column=0, sticky="w")
        self.filter_category = ttk.Combobox(search_bar, values=["All"] + CATEGORIES,
                                            state="readonly", width=10)
        self.filter_category.set("All")
        self.filter_category.grid(row=0, column=1, padx=(0, 10))

        ttk.Label(search_bar, text="Month (MM/YYYY)").grid(row=0, column=2, sticky="w")
        self.filter_month = ttk.Entry(search_bar, width=9)
        self.filter_month.grid(row=0, column=3, padx=(0, 10))

        ttk.Label(search_bar, text="Keyword").grid(row=0, column=4, sticky="w")
        self.filter_keyword = ttk.Entry(search_bar, width=12)
        self.filter_keyword.grid(row=0, column=5)

        ttk.Button(search_bar, text="Search", command=self.refresh_table).grid(row=1, column=1, pady=(8, 0))
        ttk.Button(search_bar, text="Show all", command=self.show_all).grid(row=1, column=3, pady=(8, 0))
        ttk.Button(search_bar, text="Sort by date", command=self.sort_by_date).grid(row=1, column=4, pady=(8, 0))
        ttk.Button(search_bar, text="Sort by amount", command=self.sort_by_amount).grid(row=1, column=5, pady=(8, 0))

        # ---------- Table ----------
        table_frame = ttk.LabelFrame(root, text="Your expenses", padding=10)
        table_frame.pack(padx=10, pady=(0, 10), fill="both", expand=True)

        columns = ("number", "date", "category", "amount", "note")
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings", height=8)
        for column, width in zip(columns, (60, 90, 90, 80, 160)):
            self.table.heading(column, text=column.capitalize())
            self.table.column(column, width=width)
        self.table.pack(fill="both", expand=True)

        buttons = ttk.Frame(table_frame)
        buttons.pack(pady=(5, 0))
        ttk.Button(buttons, text="Edit selected", command=self.start_edit).pack(side="left", padx=5)
        ttk.Button(buttons, text="Delete selected", command=self.delete_expense).pack(side="left", padx=5)

        # ---------- Budget and summary (top right) ----------
        budget_bar = ttk.LabelFrame(top, text="Monthly budget and summary", padding=10)
        budget_bar.pack(side="left", padx=(10, 0), fill="both", expand=True)

        ttk.Label(budget_bar, text="Month (MM/YYYY)").grid(row=0, column=0, sticky="w")
        self.budget_month = ttk.Entry(budget_bar, width=10)
        self.budget_month.insert(0, datetime.today().strftime("%m/%Y"))  # starts on this month
        self.budget_month.grid(row=0, column=1, pady=2)

        ttk.Label(budget_bar, text="Budget (£)").grid(row=1, column=0, sticky="w")
        self.budget_amount = ttk.Entry(budget_bar, width=10)
        self.budget_amount.grid(row=1, column=1, pady=2)

        ttk.Button(budget_bar, text="Set budget", command=self.set_budget).grid(row=2, column=0, pady=5)
        ttk.Button(budget_bar, text="Show summary", command=self.show_summary).grid(row=2, column=1, pady=5)

        self.summary = ttk.Label(budget_bar, text="", justify="left")
        self.summary.grid(row=3, column=0, columnspan=2, sticky="w")

        # ---------- Message line (bottom) ----------
        self.message = ttk.Label(root, text="")
        self.message.pack(pady=(0, 10))

        self.refresh_table()

    # ---------- Helpers ----------

    def refresh_table(self):
        """Fill the table with the expenses that match the search boxes."""
        for row in self.table.get_children():
            self.table.delete(row)
        category = self.filter_category.get()
        if category == "All":
            category = ""
        results = self.tracker.search(category, self.filter_month.get(), self.filter_keyword.get())
        for expense in results:
            number = self.tracker.expenses.index(expense) + 1  # its number in the full list
            self.table.insert("", tk.END, iid=str(number),
                              values=(number, expense.date, expense.category,
                                      f"£{expense.amount:.2f}", expense.note))
        self.message.config(text=f"Showing {len(results)} of {len(self.tracker.expenses)} expenses"
                                 f"   |   Total shown: £{self.tracker.total(results):.2f}")

    def save(self):
        """Write the expenses and budgets to their CSV files."""
        storage.save_expenses(self.tracker.expenses)
        storage.save_budgets(self.tracker.budgets)

    def clear_form(self):
        """Empty the form, set the date to today and put the button back to Add."""
        self.amount_box.delete(0, tk.END)
        self.date_box.set_date(datetime.today())
        self.category_box.set("")
        self.note_box.delete(0, tk.END)
        self.editing = None
        self.add_button.config(text="Add")

    def selected_number(self):
        """Return the number of the row clicked in the table, or None."""
        selected = self.table.selection()
        if not selected:
            messagebox.showinfo("No expense selected", "Click an expense in the table first.")
            return None
        return int(selected[0])

    # ---------- Button actions ----------

    def submit_form(self):
        """Add a new expense, or save changes to the one being edited."""
        try:
            if self.editing is None:
                self.tracker.add_expense(self.amount_box.get(), self.date_box.get(),
                                         self.category_box.get(), self.note_box.get())
            else:
                self.tracker.edit_expense(self.editing, self.amount_box.get(), self.date_box.get(),
                                          self.category_box.get(), self.note_box.get())
        except ValueError as error:
            messagebox.showerror("Cannot save expense", str(error))
            return
        self.save()
        self.clear_form()
        self.refresh_table()

    def start_edit(self):
        """Copy the selected expense into the form so it can be changed."""
        number = self.selected_number()
        if number is None:
            return
        expense = self.tracker.expenses[number - 1]
        self.clear_form()
        self.amount_box.insert(0, f"{expense.amount:.2f}")
        self.date_box.set_date(datetime.strptime(expense.date, "%d/%m/%Y"))
        self.category_box.set(expense.category)
        self.note_box.insert(0, expense.note)
        self.editing = number
        self.add_button.config(text="Save changes")

    def delete_expense(self):
        """Delete the selected expense after asking to confirm."""
        number = self.selected_number()
        if number is None:
            return
        if messagebox.askyesno("Delete expense", f"Delete expense number {number}?"):
            self.tracker.delete_expense(number)
            self.save()
            self.clear_form()
            self.refresh_table()

    def show_all(self):
        """Empty the search boxes and show every expense again."""
        self.filter_category.set("All")
        self.filter_month.delete(0, tk.END)
        self.filter_keyword.delete(0, tk.END)
        self.refresh_table()

    def sort_by_date(self):
        """Sort with the tracker's bubble sort, save the new order and redraw."""
        self.tracker.sort_by("date")
        self.save()
        self.refresh_table()

    def sort_by_amount(self):
        """Sort with the tracker's bubble sort, save the new order and redraw."""
        self.tracker.sort_by("amount")
        self.save()
        self.refresh_table()

    def set_budget(self):
        """Ask the tracker to save a budget for the month, then show the summary."""
        try:
            self.tracker.set_budget(self.budget_month.get(), self.budget_amount.get())
        except ValueError as error:
            messagebox.showerror("Cannot set budget", str(error))
            return
        self.save()
        self.budget_amount.delete(0, tk.END)
        self.show_summary()

    def show_summary(self):
        """Show the month's budget status and the total for each category."""
        try:
            month = self.tracker.check_month(self.budget_month.get())
        except ValueError as error:
            messagebox.showerror("Cannot show summary", str(error))
            return
        if month in self.tracker.budgets:
            status = self.tracker.budget_status(month)
            text = (f"Budget £{status['budget']:.2f}   Spent £{status['spent']:.2f}\n"
                    f"Left £{status['left']:.2f}   Status: {status['status']}")
        else:
            text = f"No budget set for {month}."
        totals = self.tracker.totals_by_category(month)
        for category in totals:
            text = text + f"\n{category}: £{totals[category]:.2f}"
        self.summary.config(text=text)


if __name__ == "__main__":
    root = tk.Tk()
    ExpenseApp(root)
    root.mainloop()