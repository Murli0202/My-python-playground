#!/usr/bin/env python3
"""Reverse words or a sentence."""

text = input("Enter text: ")
print("Reversed text:", text[::-1])
print("Reversed words:", " ".join(text.split()[::-1]))
