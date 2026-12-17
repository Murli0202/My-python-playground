#!/usr/bin/env python3
"""Calculate a tip and split the final bill."""

try:
    bill = float(input("Bill amount: "))
    tip_percent = float(input("Tip percentage: "))
    people = int(input("Number of people: "))
except ValueError:
    raise SystemExit("Please enter valid numbers.")

if bill < 0 or tip_percent < 0 or people < 1:
    raise SystemExit("Values must be positive and people must be at least 1.")

total = bill * (1 + tip_percent / 100)
print(f"Tip: {bill * tip_percent / 100:.2f}")
print(f"Total: {total:.2f}")
print(f"Per person: {total / people:.2f}")
