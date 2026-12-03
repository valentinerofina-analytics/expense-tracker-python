import json
import os
from datetime import date

FILE_NAME = "expenses.json"


class Expense:
    def __init__(self, amount, category, description, expense_date=None):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = expense_date or str(date.today())

    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date,
        }


class ExpenseTracker:
    def __init__(self):
        self.expenses = []
        self.load()

    def load(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as f:
                self.expenses = json.load(f)

    def save(self):
        with open(FILE_NAME, "w") as f:
            json.dump(self.expenses, f, indent=4)

    def add_expense(self, expense):
        self.expenses.append(expense.to_dict())
        self.save()
        print("Expense added!")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses yet.")
            return
        print("\n--- All Expenses ---")
        for i, e in enumerate(self.expenses, start=1):
            print(f"{i}. {e['date']} | {e['category']} | {e['description']} | Rs.{e['amount']}")

    def total_expense(self):
        total = sum(e["amount"] for e in self.expenses)
        print(f"\nTotal Expense: Rs.{total}")


def main():
    tracker = ExpenseTracker()

    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("Please enter a valid number.")
                continue
            category = input("Category (Food/Travel/etc): ")
            description = input("Description: ")
            tracker.add_expense(Expense(amount, category, description))
        elif choice == "2":
            tracker.view_expenses()
        elif choice == "3":
            tracker.total_expense()
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()