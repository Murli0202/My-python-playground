#!/usr/bin/env python3
"""Add expenses and show their total."""

expenses = []
print("Enter expenses (type 'done' when finished)")

while True:
    entry = input("Amount: ").strip()
    if entry.lower() == "done":
        break
    try:
        amount = float(entry)
        if amount < 0:
            print("Amount cannot be negative.")
        else:
            expenses.append(amount)
    except ValueError:
        print("Please enter a number or 'done'.")

print(f"Number of expenses: {len(expenses)}")
print(f"Total: {sum(expenses):.2f}")
