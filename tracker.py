
# Project: Expense Tracker - Installment 2
# Author: Tyshan Wayne F. Pulusan
# Description: Records two expenses and displays their total and average.

print("=" * 40)
print("EXPENSE TRACKER".center(40))
print("Track your money wisely!".center(40))
print("=" * 40)

name = input("Enter your name: ")
print(f"\nWelcome, {name}! Let's log two expenses.\n")

item1 = input("Enter the first expense item: ")
amount1 = float(input("Enter the amount: "))

item2 = input("Enter the second expense item: ")
amount2 = float(input("Enter the amount: "))

total = amount1 + amount2
average = total / 2

print("-" * 40)
print("SUMMARY".center(40))
print("-" * 40)
print(f"Item 1:       {item1}")
print(f"Amount 1:     {amount1:.2f}")
print(f"Item 2:       {item2}")
print(f"Amount 2:     {amount2:.2f}")
print(f"Total spent:  {total:.2f}")
print(f"Average:      {average:.2f}")
print("-" * 40)

print("Made by: Tyshan Wayne Pulusan | Installment 2")
print("=" * 40)
