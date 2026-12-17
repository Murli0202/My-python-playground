#!/usr/bin/env python3
"""Simple countdown timer.

Example:
    python3 countdown.py 10
"""
import sys
import time

if len(sys.argv) < 2:
    raise SystemExit("usage: python3 countdown.py <seconds>")

try:
    seconds = int(sys.argv[1])
except ValueError:
    raise SystemExit("seconds must be a whole number")

if seconds < 1:
    raise SystemExit("seconds must be at least 1")

while seconds:
    print(seconds)
    time.sleep(1)
    seconds -= 1
print("Time's up!")
