#!/usr/bin/env python3
"""Save a bill's subtotal, tax, and tip as a summary."""

try:
    subtotal = float(input("Subtotal: "))
    tax = float(input("Tax percentage: "))
    tip = float(input("Tip percentage: "))
except ValueError:
    raise SystemExit("Please enter numbers.")

if subtotal < 0 or tax < 0 or tip < 0:
    raise SystemExit("Amounts and percentages cannot be negative.")

tax_amount = subtotal * tax / 100
tip_amount = subtotal * tip / 100
print(f"Subtotal: {subtotal:.2f}")
print(f"Tax: {tax_amount:.2f}")
print(f"Tip: {tip_amount:.2f}")
print(f"Total: {subtotal + tax_amount + tip_amount:.2f}")
