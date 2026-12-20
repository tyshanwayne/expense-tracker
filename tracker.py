
# Project: Expense Tracker - Installment 7
# Author: Tyshan Wayne F. Pulusan
# Description: Manages expenses with functions, input validation, and file storage.


def print_banner():
    """Display the Expense Tracker banner."""
    print("=" * 40)
    print("EXPENSE TRACKER".center(40))
    print("Know where your money goes.".center(40))
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer():
    """Display the program footer."""
    print("-" * 40)
    print(f"Made by: Tyshan Pulusan | Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the appropriate expense size message."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    """Ask until the user enters a valid number and return it."""
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Load expense records from the CSV file."""
    expenses = []

    try:
        file = open("expenses.csv", "r")

        for line in file:
            line = line.strip()

            if line == "":
                continue

            parts = line.split(",")

            expense = {
                "item": parts[0],
                "amount": float(parts[1]),
                "category": parts[2]
            }

            expenses.append(expense)

        file.close()
        print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    """Save all expense records to the CSV file."""
    file = open("expenses.csv", "w")

    for expense in expenses:
        file.write(
            f"{expense['item']},"
            f"{expense['amount']},"
            f"{expense['category']}\n"
        )

    file.close()


def add_expense(expenses):
    """Ask for an expense, add it, and save the updated list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print(f"  {size_message(amount)}")

    save_expenses(expenses)


def show_expenses(expenses):
    """Display all expenses in the list."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1

        for expense in expenses:
            print(
                f"  {number}. {expense['item']} "
                f"({expense['category']}):\t"
                f"${expense['amount']:.2f}"
            )

            number = number + 1


def show_total(expenses, tax_percent, budget):
    """Calculate and display the expense summary."""
    subtotal = 0
    count = len(expenses)

    for expense in expenses:
        subtotal = subtotal + expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent:.1f}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")

    left = budget - total

    if total > budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.90:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the Expense Tracker program."""
    print_banner()

    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print(f"Goodbye, {name}!")

        else:
            print("  Please choose 1, 2, 3 or 4.")

    print_footer()


main()
