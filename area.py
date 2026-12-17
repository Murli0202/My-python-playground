#!/usr/bin/env python3
"""Calculate the area of common 2D shapes."""

shape = input("Shape (rectangle, triangle, circle): ").strip().lower()

if shape == "rectangle":
    width = float(input("Width: "))
    height = float(input("Height: "))
    print(f"Area: {width * height}")
elif shape == "triangle":
    base = float(input("Base: "))
    height = float(input("Height: "))
    print(f"Area: {base * height / 2}")
elif shape == "circle":
    import math
    radius = float(input("Radius: "))
    print(f"Area: {math.pi * radius ** 2:.2f}")
else:
    print("Unknown shape.")
