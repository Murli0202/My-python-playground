#!/usr/bin/env python3
"""Convert a decimal number to binary."""

try:
    number = int(input("Enter a whole number: "))
except ValueError:
    raise SystemExit("Please enter a whole number.")

if number < 0:
    raise SystemExit("Please enter a number of at least zero.")
print(f"Binary: {bin(number)[2:]}")
