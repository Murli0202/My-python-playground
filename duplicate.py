#!/usr/bin/env python3
"""Find duplicate words in text."""

text = input("Enter text: ").lower()
words = "".join(char if char.isalnum() or char.isspace() else " " for char in text).split()
seen = set()
duplicates = set()

for word in words:
    if word in seen:
        duplicates.add(word)
    seen.add(word)

print("Duplicates:", ", ".join(sorted(duplicates)) if duplicates else "None")
