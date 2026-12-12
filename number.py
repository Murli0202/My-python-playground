#!/usr/bin/env python3
"""Number explorer — feed it one integer and it tells you things about it.

Example:
    python3 number.py
    enter an integer: 123
    -> 123 is odd / sum of digits: 6 / reversed: 321 / square: 15129
"""

text = input("enter an integer: ")
try:
    n = int(text)
except ValueError:
    raise SystemExit("please type a whole number, like 123 or -42")
except EOFError:
    raise SystemExit("bye!")

parity = "even" if n % 2 == 0 else "odd"
digit_sum = sum(int(d) for d in str(abs(n)))
reversed_num = int(str(abs(n))[::-1])

print(f"{n} is {parity}")
print(f"sum of digits: {digit_sum}")
print(f"reversed: {reversed_num}")
print(f"square: {n * n}")
