#!/usr/bin/env python3
"""Get initials from a person's name."""

name = input("Enter a name: ").strip()
if not name:
    raise SystemExit("Please enter a name.")

initials = "".join(part[0].upper() for part in name.split() if part)
print(initials)
