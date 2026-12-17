#!/usr/bin/env python3
"""Convert Celsius to Fahrenheit and Kelvin."""

try:
    celsius = float(input("Celsius: "))
except ValueError:
    raise SystemExit("Please enter a number.")

fahrenheit = celsius * 9 / 5 + 32
kelvin = celsius + 273.15
print(f"Fahrenheit: {fahrenheit:.2f}")
print(f"Kelvin: {kelvin:.2f}")
