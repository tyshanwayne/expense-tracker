
# Project: Expense Tracker - Installment 3
# Author: Tyshan Wayne F. Pulusan
# Description: Tracks two expenses and calculates tax and budget status.

print("=" * 40)
print("EXPENSE TRACKER".center(40))
print("Track your money wisely!".center(40))
print("=" * 40)

name = input("Enter your name: ")
print(f"\nWelcome, {name}! Let's log two expenses.\n")

subtotal = 0

item1 = input("First expense? ")
amount1 = float(input("Amount? "))
subtotal = subtotal + amount1

item2 = input("Second expense? ")
amount2 = float(input("Amount? "))
subtotal = subtotal + amount2

tax_percent = int(input("Tax rate %? "))
tax = subtotal * (tax_percent / 100)
average = subtotal / 2
total = subtotal + tax

budget = float(input("Your budget? "))
over_budget = total > budget
left = budget - total

print("-" * 40)
print("SUMMARY")
print(f"  - {item1}:\t${amount1}")
print(f"  - {item2}:\t${amount2}")
print(f"Subtotal:\t${subtotal}")
print(f"Average:\t${average}")
print(f"Tax ({tax_percent:.1f}%):\t${tax}")
print(f"Grand total:\t${total}")
print(f"Over budget?\t{over_budget}")
print(f"Left in budget:\t${left}")
print("-" * 40)

print(f"Made by: Tyshan Wayne Pulusan | Installment 3")
