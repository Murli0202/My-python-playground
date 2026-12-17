#!/usr/bin/env python3
"""Calculate a number raised to a power."""

try:
    base = float(input("Base: "))
    exponent = float(input("Exponent: "))
except ValueError:
    raise SystemExit("Please enter numbers.")

print(f"Result: {base ** exponent}")
