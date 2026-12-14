# 19_mini_projects/07_file_based_expense_tracker.py

import json
from pathlib import Path
from datetime import date, datetime

DATA_FILE = Path(__file__).with_name("expenses.json")


def load_expenses():
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            expenses = json.load(file)

        if not isinstance(expenses, list):
            print("Invalid expense data. Starting with an empty list.")
            return []

        return expenses

    except (json.JSONDecodeError, OSError):
        print("Could not read expense data. Starting with an empty list.")
        return []


def save_expenses(expenses):
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4)

        return True

    except OSError as error:
        print(f"Could not save expenses: {error}")
        return False


def get_next_id(expenses):
    return max(
        (expense.get("id", 0) for expense in expenses),
        default=0
    ) + 1


def add_expense(expenses):
    print("\n--- Add Expense ---")

    category = input("Enter category: ").strip().title()
    description = input("Enter description: ").strip()

    if not category or not description:
        print("Category and description cannot be empty.")
        return

    try:
        amount = float(input("Enter amount (₹): "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Enter a valid amount.")
        return

    expense_date = input(
        f"Enter date (YYYY-MM-DD) [{date.today()}]: "
    ).strip()

    if not expense_date:
        expense_date = date.today().isoformat()
    else:
        try:
            datetime.strptime(expense_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")
            return

    expense = {
        "id": get_next_id(expenses),
        "category": category,
        "description": description,
        "amount": round(amount, 2),
        "date": expense_date
    }

    expenses.append(expense)

    if save_expenses(expenses):
        print("Expense added successfully!")
        print(f"Expense ID: {expense['id']}")


def view_expenses(expenses):
    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses recorded.")
        return

    print("-" * 90)
    print(
        f"{'ID':<6}"
        f"{'Date':<14}"
        f"{'Category':<18}"
        f"{'Description':<32}"
        f"{'Amount (₹)':>14}"
    )
    print("-" * 90)

    for expense in sorted(
        expenses,
        key=lambda item: (item.get("date", ""), item.get("id", 0))
    ):
        print(
            f"{expense.get('id', ''):<6}"
            f"{expense.get('date', ''):<14}"
            f"{expense.get('category', '')[:17]:<18}"
            f"{expense.get('description', '')[:31]:<32}"
            f"{expense.get('amount', 0):>14.2f}"
        )

    print("-" * 90)


def show_total(expenses):
    total = sum(expense.get("amount", 0) for expense in expenses)

    print(f"\nTotal expenses: ₹{total:.2f}")
    print(f"Number of expenses: {len(expenses)}")


def category_summary(expenses):
    if not expenses:
        print("No expenses to summarize.")
        return

    summary = {}

    for expense in expenses:
        category = expense.get("category", "Unknown")
        amount = expense.get("amount", 0)

        summary[category] = summary.get(category, 0) + amount

    print("\n--- Category Summary ---")
    print("-" * 40)

    for category, amount in sorted(summary.items()):
        print(f"{category:<25} ₹{amount:>12.2f}")

    print("-" * 40)
    print(f"{'TOTAL':<25} ₹{sum(summary.values()):>12.2f}")


def delete_expense(expenses):
    if not expenses:
        print("No expenses available to delete.")
        return

    try:
        expense_id = int(input("Enter expense ID to delete: "))
    except ValueError:
        print("Enter a valid integer ID.")
        return

    for index, expense in enumerate(expenses):
        if expense.get("id") == expense_id:
            removed = expenses.pop(index)

            if save_expenses(expenses):
                print(
                    f"Deleted expense: {removed['description']} "
                    f"(₹{removed['amount']:.2f})"
                )
            else:
                expenses.insert(index, removed)

            return

    print("Expense ID not found.")


def search_by_category(expenses):
    category = input("Enter category to search: ").strip().casefold()

    if not category:
        print("Category cannot be empty.")
        return

    matching_expenses = [
        expense
        for expense in expenses
        if expense.get("category", "").casefold() == category
    ]

    if not matching_expenses:
        print("No expenses found in this category.")
        return

    view_expenses(matching_expenses)

    total = sum(
        expense.get("amount", 0)
        for expense in matching_expenses
    )

    print(f"Total for {category.title()}: ₹{total:.2f}")


def display_menu():
    print("\n" + "=" * 40)
    print("       EXPENSE TRACKER")
    print("=" * 40)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Show Total Expenses")
    print("4. Category Summary")
    print("5. Search by Category")
    print("6. Delete Expense")
    print("7. Exit")
    print("=" * 40)


def main():
    expenses = load_expenses()

    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            show_total(expenses)

        elif choice == "4":
            category_summary(expenses)

        elif choice == "5":
            search_by_category(expenses)

        elif choice == "6":
            delete_expense(expenses)

        elif choice == "7":
            print("Your expenses are saved. Goodbye!")
            break

        else:
            print("Invalid choice! Enter a number from 1 to 7.")


if __name__ == "__main__":
    main()