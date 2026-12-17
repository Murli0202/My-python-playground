#!/usr/bin/env python3
"""Roll dice with optional sides and count.

Example:
    python3 dice.py
    python3 dice.py -n 3 -s 20
"""
import argparse
import random

parser = argparse.ArgumentParser(description="roll one or more dice")
parser.add_argument("-n", "--number", type=int, default=1)
parser.add_argument("-s", "--sides", type=int, default=6)
args = parser.parse_args()

if args.number < 1:
    raise SystemExit("number must be at least 1")
if args.sides < 2:
    raise SystemExit("dice must have at least 2 sides")

rolls = [random.randint(1, args.sides) for _ in range(args.number)]
print(" ".join(map(str, rolls)))
if args.number > 1:
    print(f"total: {sum(rolls)}")
