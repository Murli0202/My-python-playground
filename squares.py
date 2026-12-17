#!/usr/bin/env python3
"""Print square numbers up to a limit."""

try:
    limit = int(input("Print squares up to: "))
except ValueError:
    raise SystemExit("Please enter a whole number.")

if limit < 0:
    raise SystemExit("Limit must be zero or greater.")

number = 1
while number * number <= limit:
    print(number * number)
    number += 1
