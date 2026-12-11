
import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"


# Load saved expenses
def load_expenses():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


# Save expenses
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# Add expense
def add_expense(expenses):
    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        category = input("Enter category: ").strip()
        description = input("Enter description: ").strip()

        if not category or not description:
            print("Category and description cannot be empty!")
            return

        expense = {
            "amount": amount,
            "category": category,
            "description": description,
            "date": datetime.now().strftime("%Y-%m-%d")
        }

        expenses.append(expense)
        save_expenses(expenses)

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount!")


# View expenses

def view_expenses(expenses):
    if not expenses:
        print("No expenses found!")
        return

    print("\n--- ALL EXPENSES ---")

    for i, expense in enumerate(expenses, start=1):
        date = expense.get("date", "Date not available")

        print(
            f"{i}. Date: {date} | "
            f"Amount: Rs.{expense['amount']:.2f} | "
            f"Category: {expense['category']} | "
            f"Description: {expense['description']}"
        )



# Calculate total
def show_total(expenses):
    total = sum(item["amount"] for item in expenses)
    print(f"Total Expenses: Rs.{total:.2f}")


# Category-wise summary
def category_summary(expenses):
    if not expenses:
        print("No expenses found!")
        return

    summary = {}

    for expense in expenses:
        category = expense["category"]
        summary[category] = summary.get(category, 0) + expense["amount"]

    print("\n--- CATEGORY SUMMARY ---")
    for category, amount in summary.items():
        print(f"{category}: Rs.{amount:.2f}")


# Delete expense
def delete_expense(expenses):
    view_expenses(expenses)

    if not expenses:
        return

    try:
        number = int(input("Enter expense number to delete: "))

        if 1 <= number <= len(expenses):
            removed = expenses.pop(number - 1)
            save_expenses(expenses)
            print(f"Deleted: {removed['description']}")
        else:
            print("Invalid expense number!")

    except ValueError:
        print("Enter a valid number!")


# Main menu
def main():
    expenses = load_expenses()

    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Category-wise Summary")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            show_total(expenses)

        elif choice == "4":
            category_summary(expenses)

        elif choice == "5":
            delete_expense(expenses)

        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")


if __name__ == "__main__":
    main()
