#!/usr/bin/env python3
"""Calculate the factorial of a whole number."""

try:
    number = int(input("Enter a whole number: "))
except ValueError:
    raise SystemExit("Please enter a whole number.")

if number < 0:
    raise SystemExit("Factorial is only defined for zero and positive numbers.")

result = 1
for i in range(2, number + 1):
    result *= i
print(f"{number}! = {result}")
