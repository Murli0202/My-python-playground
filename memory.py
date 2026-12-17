#!/usr/bin/env python3
"""Show a number for a moment, then ask the player to repeat it."""
import random
import time

number = "".join(str(random.randint(0, 9)) for _ in range(5))
print("Remember this number:")
print(number)
time.sleep(3)
print("\n" * 30)

answer = input("What was the number? ")
print("Correct!" if answer == number else f"Wrong — it was {number}.")
