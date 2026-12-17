#!/usr/bin/env python3
"""Create an acronym from a phrase."""

phrase = input("Enter a phrase: ").strip()
if not phrase:
    raise SystemExit("Please enter a phrase.")

acronym = "".join(word[0].upper() for word in phrase.split())
print(acronym)
