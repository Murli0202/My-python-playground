#!/usr/bin/env python3
"""Convert an integer from 1 to 3999 to Roman numerals."""

try:
    number = int(input("Enter a number: "))
except ValueError:
    raise SystemExit("Please enter a whole number.")

if not 1 <= number <= 3999:
    raise SystemExit("Number must be between 1 and 3999.")

values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
numerals = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
result = ""

for value, numeral in zip(values, numerals):
    while number >= value:
        result += numeral
        number -= value

print(result)
