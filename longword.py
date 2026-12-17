#!/usr/bin/env python3
"""Find the longest word in a sentence."""

text = input("Enter text: ")
words = "".join(char if char.isalnum() or char.isspace() else " " for char in text).split()

if not words:
    raise SystemExit("Please enter some text.")
print(max(words, key=len))
