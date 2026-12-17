#!/usr/bin/env python3
"""Convert a percentage score into a letter grade."""

try:
    score = float(input("Enter a percentage: "))
except ValueError:
    raise SystemExit("Please enter a number.")

if not 0 <= score <= 100:
    raise SystemExit("Score must be between 0 and 100.")

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Grade: {grade}")
