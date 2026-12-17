#!/usr/bin/env python3
"""Calculate a discounted price."""

try:
    price = float(input("Original price: "))
    discount = float(input("Discount percentage: "))
except ValueError:
    raise SystemExit("Please enter numbers.")

if price < 0 or not 0 <= discount <= 100:
    raise SystemExit("Enter a valid price and discount from 0 to 100.")

saved = price * discount / 100
print(f"You save: {saved:.2f}")
print(f"New price: {price - saved:.2f}")
