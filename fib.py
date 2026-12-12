#!/usr/bin/env python3
"""Print Fibonacci numbers, starting 1, 1, 2, 3, 5, ...

Examples:
    python3 fib.py      # first 10
    python3 fib.py 8    # first 8
    python3 fib.py -n 3 # last 3 of the default list of 10
"""
import sys


def fibs(n):
    """Return a list with the first `n` Fibonacci numbers (1, 1, 2, ...)."""
    out = []
    a, b = 1, 1
    for _ in range(n):
        out.append(a)
        a, b = b, a + b
    return out


def parse_int(value, what):
    try:
        return int(value)
    except ValueError:
        raise SystemExit(f"{what} must be a whole number")


def main(argv):
    args = argv[1:]

    if args and args[0] == "-n":
        if len(args) < 2:
            raise SystemExit("how many of the last ones? e.g. fib.py -n 3")
        k = parse_int(args[1], "-n")
        if k < 0:
            raise SystemExit("-n can't be negative")
        for x in fibs(10)[-k:]:
            print(x)
        return

    n = parse_int(args[0], "n") if args else 10
    if n < 0:
        raise SystemExit("n can't be negative — how many numbers do you want?")
    for x in fibs(n):
        print(x)


if __name__ == "__main__":
    main(sys.argv)
