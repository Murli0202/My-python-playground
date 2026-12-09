#!/usr/bin/env python3
"""Simple, secure password generator.

Uses the `secrets` module (cryptographically secure) so the output is good
for real accounts. Guarantees at least one character from every enabled set.

Examples:
    python3 password_gen.py                 # 16-char password, all sets on
    python3 password_gen.py -l 24           # 24 chars
    python3 password_gen.py --no-special    # no special characters
    python3 password_gen.py -l 20 -n 3      # generate 3 at once
"""
import argparse
import secrets
import string

LOWERCASE = string.ascii_lowercase
UPPERCASE = string.ascii_uppercase
DIGITS = string.digits
SPECIALS = "!@#$%^&*()-_=+[]{};:,.?/"


def generate(length, use_lower, use_upper, use_digits, use_specials):
    """Build one password of `length` from the enabled character sets."""
    pools = []
    if use_lower:
        pools.append(LOWERCASE)
    if use_upper:
        pools.append(UPPERCASE)
    if use_digits:
        pools.append(DIGITS)
    if use_specials:
        pools.append(SPECIALS)

    if not pools:
        raise SystemExit("At least one character set must be enabled.")
    if length < len(pools):
        raise SystemExit(f"Length {length} too short to cover {len(pools)} sets.")

    # One guaranteed char from each set, then fill the rest from the combined pool.
    required = [secrets.choice(pool) for pool in pools]
    combined = "".join(pools)
    rest = [secrets.choice(combined) for _ in range(length - len(required))]
    chars = required + rest

    # Shuffle so the guaranteed chars aren't always at the front.
    pool = list(chars)
    for i in range(len(pool) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        pool[i], pool[j] = pool[j], pool[i]
    return "".join(pool)


def main():
    ap = argparse.ArgumentParser(description="Generate secure passwords.")
    ap.add_argument("-l", "--length", type=int, default=16, help="password length (default: 16)")
    ap.add_argument("-n", "--count", type=int, default=1, help="how many to generate (default: 1)")
    ap.add_argument("--no-lower", action="store_true", help="exclude lowercase letters")
    ap.add_argument("--no-upper", action="store_true", help="exclude uppercase letters")
    ap.add_argument("--no-digits", action="store_true", help="exclude digits")
    ap.add_argument("--no-special", action="store_true", help="exclude special characters")
    args = ap.parse_args()

    if args.count < 1:
        raise SystemExit("--count must be >= 1")

    for _ in range(args.count):
        print(generate(
            args.length,
            use_lower=not args.no_lower,
            use_upper=not args.no_upper,
            use_digits=not args.no_digits,
            use_specials=not args.no_special,
        ))


if __name__ == "__main__":
    main()
