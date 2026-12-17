#!/usr/bin/env python3
"""Check whether text is a palindrome, ignoring spaces and punctuation.

Example:
    python3 palindrome.py "Never odd or even"
"""
import sys

if len(sys.argv) < 2:
    text = input("Enter text: ")
else:
    text = " ".join(sys.argv[1:])

clean = "".join(char.lower() for char in text if char.isalnum())
if not clean:
    raise SystemExit("please enter some letters or numbers")

if clean == clean[::-1]:
    print("Yes — it is a palindrome.")
else:
    print("No — it is not a palindrome.")
