#!/usr/bin/env python3
"""Caesar cipher — shift the letters, leave everything else alone.

Examples:
    python3 caesar.py 7 "hello world"      # encrypt with shift 7
    python3 caesar.py 7 -d "olssv hvizw"  # decrypt (shift backwards)
    python3 caesar.py "meet me"            # no shift given -> default 3
"""
import sys

ALPHABET = 26


def shift_char(ch, amount):
    """Shift one letter by `amount`; non-letters pass through unchanged."""
    if not ch.isalpha():
        return ch
    base = ord("a") if ch.islower() else ord("A")
    return chr((ord(ch) - base + amount) % ALPHABET + base)


def main(argv):
    decrypt = False
    args = argv[1:]
    if "-d" in args:
        decrypt = True
        args.remove("-d")

    shift = 3
    try:
        shift = int(args[0])
        args = args[1:]
    except (IndexError, ValueError):
        pass  # no shift given (or it was text) -> default 3

    text = " ".join(args) if args else input("text: ")
    amount = -shift if decrypt else shift
    print("".join(shift_char(ch, amount) for ch in text))


if __name__ == "__main__":
    main(sys.argv)
