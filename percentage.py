#!/usr/bin/env python3
"""Find what percentage one number is of another."""

try:
    part = float(input("Part: "))
    whole = float(input("Whole: "))
except ValueError:
    raise SystemExit("Please enter numbers.")

if whole == 0:
    raise SystemExit("The whole cannot be zero.")
print(f"Percentage: {part / whole * 100:.2f}%")
