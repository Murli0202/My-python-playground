#!/usr/bin/env python3
"""Generate a playful random compatibility score."""
import random

first = input("First name: ").strip()
second = input("Second name: ").strip()
if not first or not second:
    raise SystemExit("Please enter both names.")

score = random.randint(1, 100)
print(f"{first} and {second}: {score}% compatible")
