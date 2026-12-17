#!/usr/bin/env python3
"""List all positive divisors of a number."""

try:
    number = int(input("Enter a positive number: "))
except ValueError:
    raise SystemExit("Please enter a whole number.")

if number < 1:
    raise SystemExit("Number must be at least 1.")

print([divisor for divisor in range(1, number + 1) if number % divisor == 0])
