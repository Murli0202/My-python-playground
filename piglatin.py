#!/usr/bin/env python3
"""Translate text into a simple Pig Latin version."""

text = input("Enter text: ").strip().lower()
words = text.split()
translated = []

for word in words:
    if word[0] in "aeiou":
        translated.append(word + "yay")
    else:
        translated.append(word[1:] + word[0] + "ay")

print(" ".join(translated))
