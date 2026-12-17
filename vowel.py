#!/usr/bin/env python3
"""Count vowels and consonants in text."""

text = input("Enter text: ").lower()
vowels = sum(char in "aeiou" for char in text)
consonants = sum(char.isalpha() and char not in "aeiou" for char in text)

print(f"Vowels: {vowels}")
print(f"Consonants: {consonants}")
