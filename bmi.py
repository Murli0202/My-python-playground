#!/usr/bin/env python3
"""Calculate Body Mass Index (BMI) from metric or imperial units.

Example:
    python3 bmi.py
"""


def number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a number greater than zero.")
            else:
                return value
        except ValueError:
            print("Please enter a number.")


system = input("Units (m for metric, i for imperial): ").strip().lower()
if system == "i":
    weight = number("Weight in pounds: ")
    height = number("Height in inches: ")
    bmi = weight / (height * height) * 703
else:
    weight = number("Weight in kilograms: ")
    height = number("Height in meters: ")
    bmi = weight / (height * height)

print(f"BMI: {bmi:.1f}")
if bmi < 18.5:
    print("Category: Underweight")
elif bmi < 25:
    print("Category: Normal weight")
elif bmi < 30:
    print("Category: Overweight")
else:
    print("Category: Obesity")
