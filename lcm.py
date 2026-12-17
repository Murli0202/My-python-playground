#!/usr/bin/env python3
"""Calculate the least common multiple of two numbers."""
import math

try:
    a = int(input("First number: "))
    b = int(input("Second number: "))
except ValueError:
    raise SystemExit("Please enter whole numbers.")

if a == 0 or b == 0:
    print("LCM: 0")
else:
    print(f"LCM: {abs(a * b) // math.gcd(a, b)}")
