#!/usr/bin/env python3
"""Check if a number is prime, or list primes below a limit.

Examples:
    python3 prime.py 97          # -> 97 is prime
    python3 prime.py 100         # -> 100 is not prime (100 = 4 x 25)
    python3 prime.py --below 50  # all primes below 50
"""
import sys


def is_prime(n):
    """Trial division — good enough for everyday numbers."""
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def factor_pair(n):
    """Return (a, b) with a * b == n, or (n, 1) if n has no such pair."""
    d = 2
    while d * d <= n:
        if n % d == 0:
            return d, n // d
        d += 1
    return n, 1


def sieve(limit):
    """Sieve of Eratosthenes — all primes below `limit`."""
    flags = [True] * limit
    flags[0:2] = [False] * min(2, limit)
    for d in range(2, int(limit ** 0.5) + 1):
        if flags[d]:
            for m in range(d * d, limit, d):
                flags[m] = False
    return [i for i, keep in enumerate(flags) if keep]


def parse_int(value, what):
    try:
        return int(value)
    except ValueError:
        raise SystemExit(f"{what} must be a whole number")


def main(argv):
    args = argv[1:]
    if not args:
        raise SystemExit("usage: prime.py <n>   or   prime.py --below <n>")

    if args[0] == "--below":
        if len(args) < 2:
            raise SystemExit("how high should I go? e.g. prime.py --below 50")
        limit = parse_int(args[1], "--below")
        if limit < 2:
            raise SystemExit("there are no primes below 2")
        print(", ".join(str(p) for p in sieve(limit)))
        return

    n = parse_int(args[0], "n")
    if n < 2:
        raise SystemExit("primes are 2 and up")
    if is_prime(n):
        print(f"{n} is prime")
    else:
        a, b = factor_pair(n)
        print(f"{n} is not prime ({n} = {a} x {b})")


if __name__ == "__main__":
    main(sys.argv)
