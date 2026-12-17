#!/usr/bin/env python3
"""Convert between example EUR, USD, and GBP rates."""

rates = {"EUR": 1.0, "USD": 1.09, "GBP": 0.83}
print("Available currencies:", " ".join(rates))

try:
    amount = float(input("Amount: "))
except ValueError:
    raise SystemExit("Please enter a number.")

source = input("From: ").strip().upper()
target = input("To: ").strip().upper()

if source not in rates or target not in rates:
    raise SystemExit("Unknown currency.")

converted = amount / rates[source] * rates[target]
print(f"{amount:.2f} {source} = {converted:.2f} {target}")
