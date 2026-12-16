#!/usr/bin/env python3
"""Split a bill with tip, per person.

Example:
    python3 tip.py
    bill amount: $ 100
    tip %: 20
    number of people: 4
    -> tip: $20.00 / total: $120.00 / each: $30.00
"""


def ask_float(prompt, minimum, too_small_message):
    """Ask until a number >= `minimum` is entered."""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("please give me a number")
            continue
        except EOFError:
            raise SystemExit("bye!")
        if value < minimum:
            print(too_small_message)
            continue
        return value


def ask_people(prompt):
    """Ask until a whole number >= 1 is entered (people are not floats)."""
    while True:
        try:
            people = int(input(prompt))
        except ValueError:
            print("please give me a whole number")
            continue
        except EOFError:
            raise SystemExit("bye!")
        if people < 1:
            print("number of people must be at least 1")
            continue
        return people


bill = ask_float("bill amount: $", 0, "bill must be 0 or more")
tip_pct = ask_float("tip %: ", 0, "tip % must be 0 or more")
people = ask_people("number of people: ")

tip = bill * tip_pct / 100
total = bill + tip
share = total / people

print(f"tip:    ${tip:.2f}")
print(f"total:  ${total:.2f}")
print(f"each:   ${share:.2f}")
