#!/usr/bin/env python3
"""Flip a coin — once by default, or as many times as you like.

Examples:
    python3 coin.py       # one flip
    python3 coin.py -n 5  # five flips + a summary line
"""
import argparse
import random

ap = argparse.ArgumentParser(description="Flip a coin.")
ap.add_argument("-n", type=int, default=1, help="how many flips (default: 1)")
args = ap.parse_args()

if args.n < 1:
    ap.error("-n must be 1 or more")

results = [random.choice(["heads", "tails"]) for _ in range(args.n)]
for result in results:
    print(result)

if args.n > 1:
    print(f"heads: {results.count('heads')}, tails: {results.count('tails')}")
